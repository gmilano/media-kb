/**
 * [link-in-app-agent-capability-shelf D1] 封面工作台嵌背景图（`gtrk cover embed`）的纯逻辑与编码。
 *
 * - 为什么要 base64 内嵌：工作台以 `file://` 打开，相对路径引用的背景图会污染画布、html2canvas 导不出 PNG；
 *   内置 AI 又读不出图片字节、写不了二进制，所以这一步收成 gtrk 零件（替掉 skill 里的临时脚本）。
 * - 压缩参数正本在这里（`skills/gtrk-cover/references/workbench-guide.md` §7 引用本文件）：
 *   长边上限与质量按尺寸分档；ffmpeg 内置 mjpeg 编码器用 qscale，与 libjpeg 的质量没有精确换算，取画质不低于指南的一档；
 *   不出渐进式（mjpeg 编码器不支持；base64 内嵌也没有渐进加载的好处）。
 * - 编码结果经管道直接回内存，不写任何中间文件。
 * - 背景图自带 AI 生成标识（XMP 里的 TC260 AIGC）的，整段 XMP 原样带进工作台的 AIGC 占位常量，导出 PNG 时写回
 *   （link-add-image-generate-cli 2.4，见文末一节）。
 */
import { spawnSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { inflateSync } from "node:zlib";

export interface CoverBgSlot {
	/** 尺寸名（`--bg-16x9` 等的后缀）。 */
	key: "16x9" | "4x3" | "3x4";
	placeholder: string;
	/** 长边上限（像素），只缩不放。 */
	maxEdge: number;
	/** 指南写的 JPEG 质量（0–100）。 */
	quality: number;
}

export const COVER_BG_SLOTS: readonly CoverBgSlot[] = [
	{ key: "16x9", placeholder: "__BG_16_9__", maxEdge: 1280, quality: 82 },
	{ key: "4x3", placeholder: "__BG_4_3__", maxEdge: 1600, quality: 78 },
	{ key: "3x4", placeholder: "__BG_3_4__", maxEdge: 1400, quality: 78 },
];

/** 整份工作台超过它要提示一句（浏览器打开开始变慢）。 */
export const HTML_HINT_BYTES = 600 * 1024;
/** 超过它必须回头降参（指南「体积红线」）。 */
export const HTML_LIMIT_BYTES = 1024 * 1024;

/** 指南质量 → ffmpeg mjpeg 的 qscale（越小越好）：82 → 4、78 → 5。 */
export function jpegQscale(quality: number): number {
	if (quality >= 90) return 2;
	if (quality >= 85) return 3;
	if (quality >= 80) return 4;
	if (quality >= 75) return 5;
	if (quality >= 70) return 6;
	return 7;
}

/** 长边不超过 `maxEdge`、只缩不放、宽高取偶数的 scale 滤镜。 */
export function scaleFilter(maxEdge: number): string {
	const m = Math.max(2, Math.floor(maxEdge));
	return `scale=w='if(gte(iw,ih),trunc(min(iw,${m})/2)*2,-2)':h='if(gte(iw,ih),-2,trunc(min(ih,${m})/2)*2)'`;
}

/** 按文件头认图片（png / jpeg / webp / gif / bmp）；认不出回 null。 */
export function sniffImageKind(bytes: Uint8Array): "png" | "jpeg" | "webp" | "gif" | "bmp" | null {
	const b = Buffer.from(bytes.buffer, bytes.byteOffset, Math.min(bytes.byteLength, 16));
	const head = b.toString("latin1");
	if (head.startsWith("\x89PNG\r\n\x1a\n")) return "png";
	if (b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff) return "jpeg";
	if (head.startsWith("GIF87a") || head.startsWith("GIF89a")) return "gif";
	if (head.startsWith("RIFF") && head.slice(8, 12) === "WEBP") return "webp";
	if (head.startsWith("BM")) return "bmp";
	return null;
}

export type JpegEncoder = (src: string, slot: CoverBgSlot) => Buffer;

/** 用 ffmpeg 把一张图缩到该尺寸的长边上限并编成 JPEG，字节经 stdout 回内存。 */
export function ffmpegJpegEncoder(ffmpeg: string): JpegEncoder {
	return (src, slot) => {
		const r = spawnSync(
			ffmpeg,
			["-v", "error", "-i", src, "-frames:v", "1", "-vf", scaleFilter(slot.maxEdge), "-q:v", String(jpegQscale(slot.quality)), "-f", "mjpeg", "pipe:1"],
			{ maxBuffer: 64 * 1024 * 1024 },
		);
		if (r.error) throw new Error(`拉起 ffmpeg 失败：${r.error.message}`);
		if (r.status !== 0 || !r.stdout?.length) {
			throw new Error(`压缩背景图失败：${src}（ffmpeg code=${r.status}）${String(r.stderr ?? "").trim().slice(-300)}`);
		}
		return r.stdout;
	};
}

/** 读一张背景图并确认是图片（不是就带路径报错）。 */
export function assertImageFile(src: string): void {
	let head: Buffer;
	try {
		head = readFileSync(src).subarray(0, 16);
	} catch (e) {
		throw new Error(`读不了背景图：${src}（${e instanceof Error ? e.message : String(e)}）`);
	}
	if (!sniffImageKind(head)) throw new Error(`不是图片（只认 png / jpg / webp / gif / bmp）：${src}`);
}

export interface EmbedResult {
	html: string;
	/** 这次替换掉的尺寸。 */
	embedded: CoverBgSlot["key"][];
	/** 工作台里还留着占位符、这次没给图的尺寸。 */
	pending: CoverBgSlot["key"][];
}

/**
 * 把给了图的尺寸的占位符换成 data URL。给了图、但工作台里没有对应占位符 ⇒ 抛错并列出缺哪些
 * （工作台已经嵌过图时占位符不在了：从模板重新实例化，或让用户在工作台左栏上传替换）。
 */
export function embedBackgrounds(html: string, given: Partial<Record<CoverBgSlot["key"], string>>): EmbedResult {
	const missing = COVER_BG_SLOTS.filter((s) => given[s.key] !== undefined && !html.includes(s.placeholder));
	if (missing.length) {
		throw new Error(
			`工作台里没有这些占位符：${missing.map((s) => `${s.placeholder}（--bg-${s.key}）`).join("、")}。` +
				"已经嵌过图的工作台占位符不在了：从模板重新实例化，或在工作台左栏「上传当前尺寸的背景图」替换",
		);
	}
	let out = html;
	const embedded: CoverBgSlot["key"][] = [];
	for (const s of COVER_BG_SLOTS) {
		const dataUrl = given[s.key];
		if (dataUrl === undefined) continue;
		out = out.split(s.placeholder).join(dataUrl);
		embedded.push(s.key);
	}
	const pending = COVER_BG_SLOTS.filter((s) => out.includes(s.placeholder)).map((s) => s.key);
	return { html: out, embedded, pending };
}

export const jpegDataUrl = (bytes: Buffer): string => `data:image/jpeg;base64,${bytes.toString("base64")}`;

// ---------------------------------------------------------------- AIGC 标识继承（link-add-image-generate-cli 2.4）
//
// 背景图自带 AI 生成标识（XMP 里 TC260 命名空间下的 AIGC，TC260-PG-20259A）的，`cover embed` 把整段 XMP 原样带进
// 工作台对应尺寸的占位常量，工作台导出 PNG 时再写回去（iTXt）。不论标识是谁写的，带了就带过去；不带的不替它补写。
// 只读元数据、不解码像素：压缩出的 JPEG 与引入前逐字节相同。

/** TC260-PG-20259A 的 XMP 命名空间（与 gitruck-infra `utils/algo/media/public/aigc_label.py` 同一口径）。 */
export const TC260_XMP_NS = "http://www.tc260.org.cn/ns/AIGC/1.0/";
const JPEG_XMP_HEADER = Buffer.from("http://ns.adobe.com/xap/1.0/\0", "latin1");
const PNG_XMP_KEYWORD = Buffer.from("XML:com.adobe.xmp\0", "latin1");

/** 工作台里各尺寸的 AIGC 占位常量；换进去的值是 XMP 的 UTF-8 字节的 base64，空串 = 该尺寸背景图不带标识。 */
export const COVER_AIGC_PLACEHOLDERS: Readonly<Record<CoverBgSlot["key"], string>> = {
	"16x9": "__AIGC_XMP_16_9__",
	"4x3": "__AIGC_XMP_4_3__",
	"3x4": "__AIGC_XMP_3_4__",
};

/** JPEG：SOS 之前第一个以 XMP 头开头的 APP1 段。 */
function jpegXmp(b: Buffer): string | null {
	let pos = 2;
	while (pos + 4 <= b.length) {
		if (b[pos] !== 0xff) return null;
		const marker = b[pos + 1]!;
		if (marker === 0xff) {
			pos += 1; // 填充字节
			continue;
		}
		if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd7)) {
			pos += 2; // 无长度的独立标记
			continue;
		}
		if (marker === 0xda || marker === 0xd9) return null; // SOS / EOI：元数据段到此为止
		const len = b.readUInt16BE(pos + 2);
		const end = pos + 2 + len;
		if (len < 2 || end > b.length) return null;
		const payload = b.subarray(pos + 4, end);
		if (marker === 0xe1 && payload.subarray(0, JPEG_XMP_HEADER.length).equals(JPEG_XMP_HEADER)) {
			return payload.subarray(JPEG_XMP_HEADER.length).toString("utf8");
		}
		pos = end;
	}
	return null;
}

/** PNG：IEND 之前第一个关键字为 `XML:com.adobe.xmp` 的 iTXt（压缩的也认）。 */
function pngXmp(b: Buffer): string | null {
	let pos = 8;
	while (pos + 12 <= b.length) {
		const len = b.readUInt32BE(pos);
		const type = b.toString("latin1", pos + 4, pos + 8);
		const end = pos + 12 + len;
		if (end > b.length || type === "IEND") return null;
		const body = b.subarray(pos + 8, pos + 8 + len);
		if (type === "iTXt" && body.subarray(0, PNG_XMP_KEYWORD.length).equals(PNG_XMP_KEYWORD)) {
			const compressed = body[PNG_XMP_KEYWORD.length] === 1;
			const lang = body.indexOf(0, PNG_XMP_KEYWORD.length + 2);
			const translated = lang < 0 ? -1 : body.indexOf(0, lang + 1);
			if (translated < 0) return null;
			const text = body.subarray(translated + 1);
			return (compressed ? inflateSync(text) : text).toString("utf8");
		}
		pos = end;
	}
	return null;
}

/** 读图片自带的 XMP 包：JPEG 读 APP1，PNG 读 iTXt `XML:com.adobe.xmp`；其余格式、没有、结构坏了都回 null。 */
export function readImageXmp(bytes: Buffer): string | null {
	try {
		const kind = sniffImageKind(bytes);
		if (kind === "jpeg") return jpegXmp(bytes);
		if (kind === "png") return pngXmp(bytes);
	} catch {
		// 元数据坏了当没有：不挡嵌图
	}
	return null;
}

const escapeRe = (s: string): string => s.replace(/[.*+?^${}()|[\]\\-]/g, "\\$&");

/** XMP 里有没有 TC260 命名空间下的 AIGC（属性、元素两种写法都认；前缀以命名空间声明为准，不写死 `TC260`）。 */
export function hasAigcLabel(xmp: string): boolean {
	for (const m of xmp.matchAll(/xmlns:([A-Za-z_][\w.-]*)\s*=\s*"([^"]*)"/g)) {
		if (m[2] !== TC260_XMP_NS) continue;
		const p = escapeRe(m[1]!);
		if (new RegExp(`\\s${p}:AIGC\\s*=\\s*"`).test(xmp) || new RegExp(`<${p}:AIGC>`).test(xmp)) return true;
	}
	return false;
}

/** 背景图带 AI 生成标识时回整段 XMP，不带回 null。 */
export function aigcXmpOf(bytes: Buffer): string | null {
	const xmp = readImageXmp(bytes);
	return xmp && hasAigcLabel(xmp) ? xmp : null;
}

export interface AigcEmbedResult {
	html: string;
	/** 写进了标识的尺寸。 */
	labeled: CoverBgSlot["key"][];
	/** 背景带标识、但源稿里没有该尺寸占位符（旧源稿）的尺寸：调用方只告警。 */
	missing: CoverBgSlot["key"][];
}

/**
 * 把给了图的尺寸的 AIGC 占位常量换掉：带标识的换成 XMP 的 base64，不带的换成空串。
 * 源稿里没有该占位符：背景带标识的记进 `missing`，不带的无事（与引入前一致）。
 */
export function embedAigcXmp(html: string, given: Partial<Record<CoverBgSlot["key"], string | null>>): AigcEmbedResult {
	let out = html;
	const labeled: CoverBgSlot["key"][] = [];
	const missing: CoverBgSlot["key"][] = [];
	for (const s of COVER_BG_SLOTS) {
		if (!(s.key in given)) continue;
		const xmp = given[s.key] ?? null;
		const ph = COVER_AIGC_PLACEHOLDERS[s.key];
		if (!out.includes(ph)) {
			if (xmp) missing.push(s.key);
			continue;
		}
		out = out.split(ph).join(xmp ? Buffer.from(xmp, "utf8").toString("base64") : "");
		if (xmp) labeled.push(s.key);
	}
	return { html: out, labeled, missing };
}
