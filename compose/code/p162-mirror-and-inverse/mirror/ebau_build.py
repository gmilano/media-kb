"""Build data/*.csv from Eurostat's tables on businesses using AI (isoc_e_aits, isoc_e_aitn, isoc_e_aips).
    python3 scripts/build.py                 download from Eurostat and build
    python3 scripts/build.py --from DIR      build from saved copies, such as archive/
    python3 scripts/build.py --save-raw      also overwrite the copies in archive/ with the downloads
Standard library only.

business-ai-use.csv   share of businesses using AI, one row per country and year
by-size.csv           the same for small, medium and large firms
by-industry.csv       the same by industry
by-kind.csv           which kinds of AI they use
by-purpose.csv        what they use it for

Only EU, EFTA and EU candidate countries: Eurostat's terms do not allow commercial reuse of data for others.
Stops if columns, codes or flags change, a key repeats, a part is above its total, the three tables disagree,
or there are fewer figures than before.
"""
import csv, io, pathlib, sys, time, urllib.error, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/"
AGENT = "DataHub (+https://datahub.io)"
ALL = "C10-T951_X_L"  # every industry the survey covers
TABLES = {  # table: (filter, column that varies)
    "isoc_e_aits": (f"A.10-49+50-249+GE10+GE250.{ALL}..PC_ENT.", "ai_tech"),
    "isoc_e_aitn": ("A.GE10..ANY.PC_ENT.", "ai_tech"),
    "isoc_e_aips": (f"A.GE10.{ALL}..PC_ENT+PC_ENT_AI_TANY.", "purpose"),
}
FLAGS = {"b": "break in series", "e": "estimated", "n": "not significant", "u": "low reliability"}
EU = ("European Union", "", "EU total")
COUNTRIES = {  # Eurostat code: name, ISO 3166-1 alpha-3, group
    "EU27_2020": EU,
    "AT": ("Austria", "AUT", "EU"), "BE": ("Belgium", "BEL", "EU"), "BG": ("Bulgaria", "BGR", "EU"),
    "HR": ("Croatia", "HRV", "EU"), "CY": ("Cyprus", "CYP", "EU"), "CZ": ("Czechia", "CZE", "EU"),
    "DK": ("Denmark", "DNK", "EU"), "EE": ("Estonia", "EST", "EU"), "FI": ("Finland", "FIN", "EU"),
    "FR": ("France", "FRA", "EU"), "DE": ("Germany", "DEU", "EU"), "EL": ("Greece", "GRC", "EU"),
    "HU": ("Hungary", "HUN", "EU"), "IE": ("Ireland", "IRL", "EU"), "IT": ("Italy", "ITA", "EU"),
    "LV": ("Latvia", "LVA", "EU"), "LT": ("Lithuania", "LTU", "EU"), "LU": ("Luxembourg", "LUX", "EU"),
    "MT": ("Malta", "MLT", "EU"), "NL": ("Netherlands", "NLD", "EU"), "PL": ("Poland", "POL", "EU"),
    "PT": ("Portugal", "PRT", "EU"), "RO": ("Romania", "ROU", "EU"), "SK": ("Slovakia", "SVK", "EU"),
    "SI": ("Slovenia", "SVN", "EU"), "ES": ("Spain", "ESP", "EU"), "SE": ("Sweden", "SWE", "EU"),
    "NO": ("Norway", "NOR", "EFTA"),
    "AL": ("Albania", "ALB", "EU candidate"), "BA": ("Bosnia and Herzegovina", "BIH", "EU candidate"),
    "MD": ("Moldova", "MDA", "EU candidate"), "ME": ("Montenegro", "MNE", "EU candidate"),
    "MK": ("North Macedonia", "MKD", "EU candidate"), "RS": ("Serbia", "SRB", "EU candidate"),
    "TR": ("Türkiye", "TUR", "EU candidate"),
}
# Covered by the terms but without figures in December 2026; let in if they appear
LATER = {"IS": ("Iceland", "ISL", "EFTA"), "LI": ("Liechtenstein", "LIE", "EFTA"), "CH": ("Switzerland", "CHE", "EFTA"),
         "GE": ("Georgia", "GEO", "EU candidate"), "UA": ("Ukraine", "UKR", "EU candidate")}
SIZES = {"10-49": "small (10 to 49 staff)", "50-249": "medium (50 to 249 staff)", "GE250": "large (250 staff or more)"}
KINDS = {
    "TM": "analysing text", "PVSG": "generating pictures, video or sound", "NLG": "generating text, speech or code",
    "ASR": "turning speech into text", "RPA": "automating work or helping decisions", "ML": "machine learning on data",
    "IR": "recognising images", "AR": "robots, drones and self-driving vehicles",
    "GE2": "two or more kinds", "GE3": "three or more kinds",
}
PURPOSES = {
    "MKTG_SLS": "marketing or sales", "ORG_BAM": "administration or management", "FIN": "accounting or finance",
    "PRD": "production or service processes", "ICT_SECU": "computer security", "RND_INN_ACT": "research or innovation",
    "LOG": "logistics", "ANY": "any of these", "GE2": "two or more of these", "GE3": "three or more of these",
}
INDUSTRIES = {  # NACE Rev. 2.1 code: (name, level)
    ALL: ("All industries covered", "total"),
    "C-F": ("Industry and construction", "group"), "C-E": ("Manufacturing, energy and water", "group"),
    "D_E": ("Energy and water", "group"), "G46-T951_X_L": ("Services", "group"),
    "M_N": ("Real estate and professional services", "group"),
    "ICT": ("Information and communication technology, including makers and wholesalers", "group"),
    "C": ("Manufacturing", "section"), "D": ("Electricity, gas and heating", "section"),
    "E": ("Water, sewerage and waste", "section"), "F": ("Construction", "section"),
    "G": ("Wholesale and retail trade", "section"), "H": ("Transport and storage", "section"),
    "I": ("Hotels and restaurants", "section"), "J": ("Publishing (including software), film, TV and radio", "section"),
    "K": ("Telecoms and IT services", "section"), "M": ("Real estate", "section"),
    "N": ("Professional, scientific and technical services", "section"),
    "O": ("Administrative and support services", "section"),
    "C10-C18": ("Food, drink, textiles, wood, paper and printing", "part"), "C10-C12": ("Food, drink and tobacco", "part"),
    "C13-C15": ("Textiles, clothing and leather", "part"), "C16-C18": ("Wood, paper and printing", "part"),
    "C19-C23": ("Fuel, chemicals, medicines, plastics and glass", "part"), "C19": ("Oil refining and coke", "part"),
    "C20": ("Chemicals", "part"), "C21": ("Medicines", "part"),
    "C22_C23": ("Rubber, plastics, glass, cement and ceramics", "part"), "C24_C25": ("Metals and metal products", "part"),
    "C26-C33": ("Electronics, machinery, vehicles, furniture and other goods", "part"),
    "C26": ("Computers and electronics", "part"), "C27_C28": ("Electrical equipment and machinery", "part"),
    "C27": ("Electrical equipment", "part"), "C28": ("Machinery", "part"), "C29_C30": ("Cars and other vehicles", "part"),
    "C31-C33": ("Furniture, other goods and machinery repair", "part"),
    "G46": ("Wholesale", "part"), "G47": ("Retail", "part"), "I55": ("Hotels and other lodging", "part"),
    "K61": ("Telecoms", "part"), "K62_K63": ("Software, IT services and hosting", "part"),
    "N69-N71": ("Law, accounting, consulting, architecture and engineering", "part"),
    "N72": ("Scientific research", "part"), "N73-N75": ("Advertising, market research, vets and other professional services", "part"),
    "O77-O82_X_O79": ("Rental, staffing, security and office services", "part"),
    "O79": ("Travel agencies and tour operators", "part"), "T951": ("Computer and phone repair", "part"),
}
MIN_ROWS = {"business-ai-use": 170, "by-size": 510, "by-industry": 3740, "by-kind": 1580, "by-purpose": 1360}
SLACK = 0.11  # figures are rounded to one decimal


def stop(msg):
    raise SystemExit(f"build: {msg}")


def download(name):
    url = f"{BASE}{name}/{TABLES[name][0]}?format=SDMX-CSV"
    for attempt in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": AGENT})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code < 500:
                stop(f"Eurostat refused the request: {e}")
            err = e
        except OSError as e:
            err = e
        time.sleep(5 * (attempt + 1))
    stop(f"could not reach Eurostat: {err}")


def parse(name, raw):
    """{(size, industry, kind or purpose, unit, geo, year): (percent or None, status)}"""
    by = TABLES[name][1]
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig")))
    want = ["DATAFLOW", "LAST UPDATE", "freq", "sizeclas", "nace_r2_1", by, "unit", "geo", "TIME_PERIOD", "OBS_VALUE", "OBS_FLAG", "CONF_STATUS"]
    if reader.fieldnames != want:
        stop(f"{name}: columns changed: {reader.fieldnames}")
    out = {}
    for r in reader:
        key = (r["sizeclas"], r["nace_r2_1"], r[by], r["unit"], r["geo"], int(r["TIME_PERIOD"]))
        value = float(r["OBS_VALUE"]) if r["OBS_VALUE"] else None
        if set(r["OBS_FLAG"]) - set(FLAGS) or r["CONF_STATUS"] not in ("", "C"):
            stop(f"{name}: unknown flag in {r}")
        status = [FLAGS[f] for f in sorted(r["OBS_FLAG"])] + (["confidential"] if r["CONF_STATUS"] else [])
        if key in out or key[5] < 2021 or (value is not None and not 0 <= value <= 100) or (value is None and not status):
            stop(f"{name}: repeated or impossible row {r}")
        out[key] = (value, "; ".join(status))
    return out


def not_above(part, whole, what):
    if part is not None and whole is not None and part > whole + SLACK:
        stop(f"{what}: {part} is above {whole}")


def main():
    args = sys.argv[1:]
    folder = pathlib.Path(args[args.index("--from") + 1]) if "--from" in args else None
    raw = {t: (folder / f"{t}.csv").read_bytes() if folder else download(t) for t in TABLES}
    tech, industry, purpose = (parse(t, raw[t]) for t in TABLES)

    for what, codes, known in [("kind of AI", {k[2] for k in tech}, {"ANY", *KINDS}), ("purpose", {k[2] for k in purpose}, set(PURPOSES)),
                               ("industry", {k[1] for k in industry}, set(INDUSTRIES)), ("size", {k[0] for k in tech}, {"GE10", *SIZES})]:
        if codes != known:
            stop(f"{what} codes changed: {sorted(codes ^ known)}")
    found = {k[4] for k in tech}
    if set(COUNTRIES) - found:
        stop(f"missing: {sorted(set(COUNTRIES) - found)}")
    names = {**COUNTRIES, **LATER}
    left_out = {k[4] for d in (tech, industry, purpose) for k in d} - set(names) - {"EA"}
    if left_out:
        print(f"left out, not covered by the terms: {sorted(left_out)}")
    places = [c for c in names if c in found]

    total = {k[4:]: v for k, v in tech.items() if k[:3] == ("GE10", ALL, "ANY")}
    years = sorted({y for _, y in total})
    if years[:4] != [2021, 2023, 2024, 2025] or years[-1] < 2026:
        stop(f"years changed: {years}")
    for k, (v, _) in industry.items():
        if k[1] == ALL and v != total[k[4:]][0]:
            stop(f"the tables by size and by industry disagree for {k}")
    for (size, _, kind, _, geo, y), (v, _) in tech.items():
        whole = tech[size, ALL, "ANY", "PC_ENT", geo, y][0]
        not_above(v, whole, f"{kind} {size} {geo} {y}")
        if kind == "GE3":
            not_above(v, tech[size, ALL, "GE2", "PC_ENT", geo, y][0], f"three kinds {size} {geo} {y}")
    for (geo, y), (v, _) in total.items():
        sizes = [tech.get((s, ALL, "ANY", "PC_ENT", geo, y), (None,))[0] for s in SIZES]
        if v is not None and None not in sizes and not min(sizes) - SLACK <= v <= max(sizes) + SLACK:
            stop(f"total outside the range of its sizes for {geo} {y}")
        kinds = [tech.get(("GE10", ALL, k, "PC_ENT", geo, y), (None,))[0] for k in KINDS if k[:2] != "GE"]
        if v is not None and y >= 2025 and None not in kinds and sum(kinds) + 0.5 < v:
            stop(f"kinds of AI add up to less than the total for {geo} {y}")
    for (_, _, p, unit, geo, y), (v, _) in purpose.items():
        if unit == "PC_ENT":
            not_above(v, total[geo, y][0], f"purpose {p} {geo} {y}") if geo != "EU27_2020" else None  # EU: fewer countries answer

    def rows(data, keys):
        """keys: {output columns: (size, industry, kind or purpose)}, then one row per country and year"""
        for geo in places:
            for label, (size, nace, kind) in keys.items():
                for y in years:
                    if (size, nace, kind, "PC_ENT", geo, y) in data:
                        yield geo, label, y, data[size, nace, kind, "PC_ENT", geo, y], data.get((size, nace, kind, "PC_ENT_AI_TANY", geo, y))

    show = lambda v: "" if v is None else f"{v:.1f}"
    place = ["country", "iso3", "group"]
    tables = [
        ("business-ai-use", [*place, "year", "percent_using_ai", "status"],
         [[*names[g], y, show(v), s] for g, _, y, (v, s), _ in rows(tech, {"": ("GE10", ALL, "ANY")})]),
        ("by-size", [*place, "size", "year", "percent_using_ai", "status"],
         [[*names[g], n, y, show(v), s] for g, n, y, (v, s), _ in rows(tech, {n: (c, ALL, "ANY") for c, n in SIZES.items()})]),
        ("by-industry", [*place, "industry", "level", "nace_code", "year", "percent_using_ai", "status"],
         [[*names[g], *n, y, show(v), s] for g, n, y, (v, s), _ in rows(industry, {(*n, c): ("GE10", c, "ANY") for c, n in INDUSTRIES.items()})]),
        ("by-kind", [*place, "kind", "year", "percent_of_businesses", "status"],
         [[*names[g], n, y, show(v), s] for g, n, y, (v, s), _ in rows(tech, {n: ("GE10", ALL, c) for c, n in KINDS.items()})]),
        ("by-purpose", [*place, "purpose", "year", "percent_of_businesses", "percent_of_ai_users", "status"],
         [[*names[g], n, y, show(v), show(u[0]), "; ".join(dict.fromkeys(x for x in f"{s}; {u[1]}".split("; ") if x))]
          for g, n, y, (v, s), u in rows(purpose, {n: ("GE10", ALL, c) for c, n in PURPOSES.items()})]),
    ]
    (ROOT / "data").mkdir(exist_ok=True)
    for name, header, out in tables:
        if len(out) < MIN_ROWS[name]:
            stop(f"{name}: only {len(out)} rows, expected at least {MIN_ROWS[name]}")
        with open(ROOT / "data" / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(header)
            w.writerows(out)
        print(f"data/{name}.csv: {len(out)} rows, {sum(1 for r in out if r[-2] == '')} withheld")
    if "--save-raw" in args:
        for t in TABLES:
            (ROOT / "archive" / f"{t}.csv").write_bytes(raw[t])


if __name__ == "__main__":
    main()
