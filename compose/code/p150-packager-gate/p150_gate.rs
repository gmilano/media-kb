// p150 — THE PACKAGER GATE, measured by SIGNING what each packager actually emits.
//
// Pass 149 proved a byte-identical CMAF init segment is `Trusted` named `.mp4` and
// `type is unsupported` named `.m4s`. Pass 150 asks whether `.m4s` is the INDUSTRY default.
// `filename_default.sh` answers the naming half by running the packagers. This answers the
// CONSEQUENCE half: it takes the init segment each packager really wrote and puts it through
// sign -> validate, so the verdict comes from a validator this pass did not write (`148-R2`).
//
// Build from the c2pa-rs checkout with this file at sdk/examples/p150_gate.rs:
//   cargo build --release --example p150_gate --features file_io
// Run:  p150_gate <lab_dir>
//
// The TSA is disabled: pass 149 recorded `http status: 403` for the default digicert TSA in
// this network. `Trusted` therefore means manifest + hard binding + Merkle path verify under a
// TEST trust list -- not that a production trust list would accept it (`148-R3` discipline).
use std::path::{Path, PathBuf};

use c2pa::{Builder, Reader, Settings};
use serde_json::json;

fn manifest_def() -> String {
    json!({
        "claim_generator_info": [{ "name": "globant media-kb p150 packager gate", "version": "1" }],
        "assertions": [{
            "label": "c2pa.actions",
            "data": { "actions": [{
                "action": "c2pa.created",
                "digitalSourceType": "http://cv.iptc.org/newscodes/digitalsourcetype/digitalCapture"
            }]}
        }]
    })
    .to_string()
}

/// Find the signed init segment anywhere beneath `dir`. `sign_fragmented_files` MIRRORS the input
/// path beneath the output directory, and pass 149 reported a SUCCESSFUL sign as a failure by
/// looking only at the top level (`149-P7` defect 2). Never look only at the top level.
fn find_init(dir: &Path, name: &str) -> Option<PathBuf> {
    let rd = std::fs::read_dir(dir).ok()?;
    for e in rd.flatten() {
        let p = e.path();
        if p.is_dir() {
            if let Some(f) = find_init(&p, name) {
                return Some(f);
            }
        } else if p.file_name().and_then(|s| s.to_str()) == Some(name) {
            return Some(p);
        }
    }
    None
}

/// Collect the signed media fragments that sit beside a signed init segment.
fn collect_frags(dir: &Path, out: &mut Vec<PathBuf>) {
    if let Ok(rd) = std::fs::read_dir(dir) {
        for e in rd.flatten() {
            let p = e.path();
            if p.is_dir() {
                collect_frags(&p, out);
            } else if p.extension().and_then(|s| s.to_str()) == Some("m4s") {
                out.push(p);
            }
        }
    }
}

fn main() -> anyhow::Result<()> {
    let args: Vec<String> = std::env::args().collect();
    let lab = PathBuf::from(args.get(1).expect("usage: p150_gate <lab_dir>"));

    // Disable the TSA by REMOVING the key, not by setting it empty. Setting
    // `signer.local.tsa_url = ""` does NOT disable timestamping: it yields
    // `internal error (empty string)` on sign and `could not generate a trusted time stamp`
    // on read. The key has to be absent. (p150 instrument defect 4.)
    let toml_src: String = include_str!("../tests/fixtures/test_settings.toml")
        .lines()
        .filter(|l| !l.trim_start().starts_with("tsa_url"))
        .collect::<Vec<_>>()
        .join("\n");
    let settings = Settings::new().with_toml(toml_src.as_str())?;
    let context = c2pa::Context::new().with_settings(settings)?.into_shared();

    // ---- What the built library actually accepts. Read from the LIBRARY, not from the source. ----
    let mimes = Reader::supported_mime_types();
    let m4s_mimes: Vec<&String> = mimes.iter().filter(|m| m.contains("m4s")).collect();
    println!("SUPPORTED_MIME_TYPES count={}", mimes.len());
    println!("SUPPORTED containing 'm4s': {:?}", m4s_mimes);
    println!();

    // ---- arms: (label, init segment as the packager named it, fragment glob) -------------------
    let arms: Vec<(&str, PathBuf, String)> = vec![
        (
            "FFMPEG   (init-stream0.m4s)",
            lab.join("ff/init-stream0.m4s"),
            "chunk-stream0-*.m4s".to_string(),
        ),
        (
            "GPAC     (src_dashinit.mp4)",
            lab.join("gpac/src_dashinit.mp4"),
            "src_dash*.m4s".to_string(),
        ),
        (
            "FFMPEG-FIXED (init-stream0.mp4, -init_seg_name)",
            lab.join("ff_fixed/init-stream0.mp4"),
            "chunk-stream0-*.m4s".to_string(),
        ),
        (
            "BENTO4   (video/avc1/init.mp4)",
            lab.join("bento/split/video/avc1/init.mp4"),
            "seg-*.m4s".to_string(),
        ),
    ];

    for (label, init, glob) in &arms {
        if !init.exists() {
            println!("{label} :: SOURCE_MISSING {} -- arm NOT RUN", init.display());
            continue;
        }
        let out = lab.join(format!("signed_{}", label.split_whitespace().next().unwrap()));
        let _ = std::fs::remove_dir_all(&out);
        std::fs::create_dir_all(&out)?;

        let mut builder = Builder::from_shared_context(&context).with_definition(manifest_def())?;
        let frag_glob = init.parent().unwrap().join(glob);
        let signed = builder.sign_fragmented_files(context.signer()?, init, &frag_glob, &out);
        match signed {
            Ok(_) => {
                let name = init.file_name().unwrap().to_str().unwrap();
                match find_init(&out, name) {
                    Some(p) => {
                        // Validate the init segment ALONE: expected Invalid, because the BMFF
                        // Merkle hash covers fragments that are not being presented. Reporting
                        // this number as the packager's verdict would be wrong.
                        let alone = match Reader::from_shared_context(&context).with_file(&p) {
                            Ok(rd) => format!("{:?}", rd.validation_state()),
                            Err(e) => format!("ERR {e}"),
                        };
                        // Validate the init segment WITH its signed fragments: this is the verdict.
                        let mut frags: Vec<PathBuf> = Vec::new();
                        collect_frags(p.parent().unwrap(), &mut frags);
                        // EXCLUDE the init segment itself. Once `.m4s` is accepted by the SDK, the
                        // init segment and the media segments are INDISTINGUISHABLE BY EXTENSION,
                        // so a `*.m4s` fragment glob silently swallows the init and validation
                        // returns Invalid. This is a hazard the patch CREATES, not a test artefact.
                        frags.retain(|f| f != &p);
                        frags.sort();
                        let withfrags =
                            match Reader::from_shared_context(&context).with_fragmented_files(&p, &frags) {
                                Ok(rd) => format!("{:?}", rd.validation_state()),
                                Err(e) => format!("ERR {e}"),
                            };
                        println!(
                            "{label} :: SIGN=ok  init_alone={alone}  WITH_{}_FRAGMENTS={withfrags}  signed_bytes={}",
                            frags.len(),
                            std::fs::metadata(&p)?.len()
                        );
                    }
                    None => println!("{label} :: SIGN=ok  but NO_SIGNED_OUTPUT_FOUND"),
                }
            }
            Err(e) => println!("{label} :: SIGN=ERR  {e}"),
        }
    }

    // ---- The rename control: pass 149's finding, re-run on a REAL packager's output ------------
    // Take GPAC's signed init (which the packager named `.mp4`) and present the SAME BYTES as
    // `.m4s`. If the verdict changes, the gate is the NAME and not the bytes.
    println!();
    if let Some(p) = find_init(&lab.join("signed_GPAC"), "src_dashinit.mp4") {
        let renamed = lab.join("gpac_renamed_init.m4s");
        std::fs::copy(&p, &renamed)?;
        let a = std::fs::read(&p)?;
        let b = std::fs::read(&renamed)?;
        println!("RENAME CONTROL bytes_identical={}", a == b);
        match Reader::from_shared_context(&context).with_file(&renamed) {
            Ok(rd) => println!("RENAME CONTROL .m4s :: READ=ok STATE={:?}", rd.validation_state()),
            Err(e) => println!("RENAME CONTROL .m4s :: READ=ERR {e}"),
        }
        // And back again, to prove the bytes were never the problem.
        let back = lab.join("gpac_renamed_back.mp4");
        std::fs::copy(&renamed, &back)?;
        match Reader::from_shared_context(&context).with_file(&back) {
            Ok(rd) => println!("RENAME CONTROL .mp4 :: READ=ok STATE={:?}", rd.validation_state()),
            Err(e) => println!("RENAME CONTROL .mp4 :: READ=ERR {e}"),
        }
    } else {
        println!("RENAME CONTROL :: skipped, no signed GPAC init");
    }
    Ok(())
}
