#!/usr/bin/env python3
"""Move the map data between data/naaic-map.json and the copy embedded in site/index.html, and check the site.

The live page is one self-contained file. Its data lives on a single line that starts with `const D={`.
data/naaic-map.json is the readable copy of that same object.

Usage (from the repo root):
  python3 scripts/site_data.py extract   # site/index.html -> data/naaic-map.json
  python3 scripts/site_data.py growth    # recompute the yearly counts in data/naaic-map.json from growth_progs
  python3 scripts/site_data.py ipeds     # data/ipeds_cip110102_by_year.csv -> the ipeds rows in data/naaic-map.json
  python3 scripts/site_data.py embed     # data/naaic-map.json -> site/index.html
  python3 scripts/site_data.py check     # validate data and site; non-zero exit on any problem
  python3 scripts/site_data.py worklist [FILE]  # every map program and NEEDS-VERIFICATION.md row -> a CSV to check
  python3 scripts/site_data.py record FILE      # results filled in on that CSV -> data/verification-checks.csv
"""
import csv, datetime, json, pathlib, re, sys, xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX = ROOT / "site" / "index.html"
DATA = ROOT / "data" / "naaic-map.json"
IPEDS = ROOT / "data" / "ipeds_cip110102_by_year.csv"
NEEDS = ROOT / "NEEDS-VERIFICATION.md"
CHECKS = ROOT / "data" / "verification-checks.csv"
WORKLIST = ROOT / "data" / "candidates" / "verification-worklist.csv"
PREFIX = "const D="


def _split(html):
    lines = html.split("\n")
    hits = [i for i, s in enumerate(lines) if s.startswith(PREFIX + "{")]
    if len(hits) != 1:
        raise SystemExit(f"expected exactly one line starting with {PREFIX}{{ in {INDEX}, found {len(hits)}")
    i = hits[0]
    s = lines[i]
    if not s.endswith(";"):
        raise SystemExit("embedded data line does not end with ';'")
    return lines, i, s[len(PREFIX):-1]


def compact(obj):
    return json.dumps(obj, separators=(",", ":"), ensure_ascii=False)


def read_embedded():
    _, _, raw = _split(INDEX.read_text(encoding="utf-8"))
    obj = json.loads(raw)
    assert compact(obj) == raw, "embedded data is not in the canonical compact form"
    return obj


def extract():
    obj = read_embedded()
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {DATA.relative_to(ROOT)}")


def embed():
    obj = json.loads(DATA.read_text(encoding="utf-8"))
    html = INDEX.read_text(encoding="utf-8")
    lines, i, _ = _split(html)
    lines[i] = PREFIX + compact(obj) + ";"
    INDEX.write_text("\n".join(lines), encoding="utf-8")
    print(f"updated {INDEX.relative_to(ROOT)}")


def growth_counts(D):
    """Yearly cumulative program counts for the growth table (United States and Texas). A program counts from its
    first-offered year onward; programs that started before the first table year count from that year."""
    y0 = min(g["year"] for g in D["growth"])
    out = {}
    for g in D["growth"]:
        y = g["year"]
        rows = [p for p in D["growth_progs"] if max(p["fy"], y0) <= y]
        out[y] = (len(rows), sum(1 for p in rows if p["state"] == "TX"))
    return out


def unknown_count(D):
    """Program rows on the map with no sourced launch year, shown as a note under the growth table."""
    dated = {(p["unitid"], p["name"]) for p in D["growth_progs"]}
    return sum(1 for c in D["inst"] if c["kind"] == "prog" for p in c["programs"] if (c["id"], p["name"]) not in dated)


def growth():
    D = json.loads(DATA.read_text(encoding="utf-8"))
    for g in D["growth"]:
        g["us"], g["tx"] = growth_counts(D)[g["year"]]
        g["unknown"] = str(unknown_count(D))
    D["growth_unknown_us"] = str(unknown_count(D))
    DATA.write_text(json.dumps(D, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("growth counts:", {g["year"]: g["us"] for g in D["growth"]})


def need(rec, where):
    """Problems with the source link and date that every published item must have."""
    problems = []
    if not re.match(r"^https?://", str(rec.get("source_url") or "")):
        problems.append(f"{where}: missing or non-http source_url")
    if not rec.get("as_of"):
        problems.append(f"{where}: missing as_of")
    return problems


def launch_problems(p, where):
    """Problems with a program's status. The map lists launched programs only; announced, approved or upcoming
    ones wait in NEEDS-VERIFICATION.md."""
    if re.fullmatch(r"offered( \(.+\))?", str(p.get("status") or "")):
        return []
    return [f"{where}: status {p.get('status')!r} is not launched (move it to NEEDS-VERIFICATION.md)"]


def valid_date(d):
    """True for a date the page can show: YYYY-MM-DD or YYYY-MM."""
    fmt = {10: "%Y-%m-%d", 7: "%Y-%m"}.get(len(str(d)))
    try:
        return bool(fmt and datetime.datetime.strptime(str(d), fmt))
    except ValueError:
        return False


def featured_problems(entries):
    """Problems in the "As featured in" entries. The section shows whatever is here, so an entry must be complete."""
    problems = []
    for e in entries:
        where = f"featured {e.get('outlet')!r}"
        problems += need(e, where)
        if not valid_date(e.get("date")):
            problems.append(f"{where}: date must be YYYY-MM-DD or YYYY-MM")
        if not re.match(r"^data:image/[\w.+-]+[;,].", str(e.get("logo") or "")):
            problems.append(f"{where}: logo must be embedded as a data:image/ URI")
        for k in ("outlet", "excerpt"):
            if not e.get(k):
                problems.append(f"{where}: missing {k}")
    return problems


def ipeds_rows():
    """The growth table's IPEDS rows, as scripts/refresh_ipeds_cip.py rebuilt them."""
    with IPEDS.open(encoding="utf-8", newline="") as f:
        return [{"year": int(r["award_year_end"]), "award_year": r["award_year"], "release": r["release"],
                 "completers": int(r["total_completers"]), "source_url": r["source_url"], "as_of": r["as_of"]}
                for r in csv.DictReader(f)]


def ipeds():
    D = json.loads(DATA.read_text(encoding="utf-8"))
    D["ipeds"] = ipeds_rows()
    DATA.write_text(json.dumps(D, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("ipeds completers:", {r["year"]: r["completers"] for r in D["ipeds"]})


# The worklist's columns. The checker fills in RESULT; a hint in brackets after a heading is for the checker only.
ROW = ["unitid", "college", "state", "program", "type", "status", "launch_year", "source_url", "to_confirm"]
RESULT = ["outcome (confirmed, changed, not offered, no answer)", "method (website, catalog, email, phone, other)",
          "checked_on (YYYY-MM-DD)", "found_launch_year", "evidence_url",
          "note (no names, emails or phone numbers)"]
OUTCOMES = {"confirmed", "changed", "not offered", "no answer"}
METHODS = {"website", "catalog", "email", "phone", "other"}
CHECK_COLS = ["unitid", "college", "program", "outcome", "method", "checked_on", "found_launch_year", "evidence_url", "note"]


def needs_rows(md):
    """The program rows in the tables of NEEDS-VERIFICATION.md, with the section each sits under as its status."""
    rows, section, table = [], "", []
    for line in md.split("\n") + [""]:
        if line.startswith("## "):
            section = re.sub(r"\s*\(\d+( rows?)?\)$", "", line[3:].strip())
        if line.startswith("|"):
            table.append([c.strip() for c in line.strip().strip("|").split("|")])
            continue
        if len(table) > 2 and "College" in table[0] and "Program" in table[0]:
            head = table[0]
            why = next(i for i, h in enumerate(head) if h.startswith(("Why", "What the source")))
            src = next(i for i, h in enumerate(head) if h.endswith(("Source", "source")))
            for cells in table[2:]:
                college, state = cells[head.index("College")], ""
                if re.search(r", [A-Z]{2}$", college):
                    college, state = college.rsplit(", ", 2)[0], college[-2:]
                rows.append({"unitid": "", "college": college, "state": state, "program": cells[head.index("Program")],
                             "type": "", "status": section, "launch_year": "", "source_url": cells[src].split(" and ")[0],
                             "to_confirm": "Offered now, as a credit credential? Left off because: " + cells[why]})
        table = []
    return rows


def worklist_rows(D, md):
    """One row per program on the map, then one per row in NEEDS-VERIFICATION.md."""
    fy = {(p["unitid"], p["name"]): p["fy"] for p in D["growth_progs"]}
    rows = []
    for c in sorted((c for c in D["inst"] if c["kind"] == "prog"), key=lambda c: (c["state"], c["name"])):
        for p in c["programs"]:
            year = fy.get((c["id"], p["name"]), "")
            rows.append({"unitid": c["id"], "college": c["name"], "state": c["state"], "program": p["name"],
                         "type": p["award_detail"] or p["award"], "status": p["status"], "launch_year": year,
                         "source_url": p["source_url"],
                         "to_confirm": "Still offered" if year else "Launch year (first year offered); still offered"})
    return rows + needs_rows(md)


def worklist(path=WORKLIST):
    rows = worklist_rows(json.loads(DATA.read_text(encoding="utf-8")), NEEDS.read_text(encoding="utf-8"))
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:  # the BOM makes Excel read the file as UTF-8
        w = csv.writer(f)
        w.writerow(ROW + RESULT)
        w.writerows([r[k] for k in ROW] + [""] * len(RESULT) for r in rows)
    print(f"wrote {len(rows)} rows to {path}")


def check_problems(r, where):
    """Problems with one recorded check. Checks keep no personal contact details, so a note may not hold an email
    address or phone number."""
    problems = []
    if r["outcome"] not in OUTCOMES:
        problems.append(f"{where}: outcome {r['outcome']!r} is not one of {sorted(OUTCOMES)}")
    if r["method"] not in METHODS:
        problems.append(f"{where}: method {r['method']!r} is not one of {sorted(METHODS)}")
    if not (len(r["checked_on"]) == 10 and valid_date(r["checked_on"]) and r["checked_on"] <= datetime.date.today().isoformat()):
        problems.append(f"{where}: checked_on {r['checked_on']!r} must be a past date, YYYY-MM-DD")
    if r["found_launch_year"] and not re.fullmatch(r"(19|20)\d\d", r["found_launch_year"]):
        problems.append(f"{where}: found_launch_year {r['found_launch_year']!r} must be a year")
    if r["evidence_url"] and not re.match(r"^https?://", r["evidence_url"]):
        problems.append(f"{where}: evidence_url must be a web link")
    if re.search(r"[\w.+-]+@[\w-]+\.\w|\(?\b\d{3}\)?[-. ]?\d{3}[-. ]\d{4}\b", r["note"]):
        problems.append(f"{where}: note holds an email address or phone number")
    return problems


def read_checks(path):
    """The rows of a CSV, keyed by heading without its hint. Excel's plain "CSV" saves in Windows-1252."""
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("cp1252")
    rows = list(csv.reader(text.splitlines()))
    head = [h.split(" (")[0].strip() for h in rows[0]] if rows else []
    return [{k: (r[head.index(k)].strip() if k in head and head.index(k) < len(r) else "") for k in head} for r in rows[1:]]


def record(path):
    """Add the filled-in rows of a worklist to data/verification-checks.csv. Only the CHECK_COLS columns are kept,
    and nothing is written unless every filled-in row is valid."""
    D = json.loads(DATA.read_text(encoding="utf-8"))
    known = {(r["unitid"], r["college"], r["program"]) for r in worklist_rows(D, NEEDS.read_text(encoding="utf-8"))}
    old = read_checks(CHECKS) if CHECKS.exists() else []
    new, problems = [], []
    for n, r in enumerate(read_checks(path), 2):
        if not r.get("outcome"):
            continue
        r = {k: r.get(k, "") for k in CHECK_COLS}
        r["outcome"], r["method"] = r["outcome"].lower(), r["method"].lower()
        m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", r["checked_on"])  # Excel may rewrite dates as M/D/YYYY
        if m:
            r["checked_on"] = f"{m[3]}-{int(m[1]):02}-{int(m[2]):02}"
        where = f"{path.name} line {n}"
        if (r["unitid"], r["college"], r["program"]) not in known:
            problems.append(f"{where}: {r['college']!r} {r['program']!r} is not on the worklist (were the first columns edited?)")
        problems += check_problems(r, where)
        if r not in old and r not in new:
            new.append(r)
    if problems:
        raise SystemExit("\n".join(["nothing recorded:"] + problems))
    with CHECKS.open("a" if old else "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, CHECK_COLS)
        if not old:
            w.writeheader()
        w.writerows(new)
    print(f"recorded {len(new)} new check(s) in {CHECKS}")


def check():
    problems = []
    D = read_embedded()
    if DATA.exists() and json.loads(DATA.read_text(encoding="utf-8")) != D:
        problems.append("data/naaic-map.json differs from the data embedded in site/index.html (run extract or embed)")

    ids = set()
    for c in D["inst"]:
        ids.add(c["id"])
        if c["kind"] not in ("prog", "ep", "grant"):
            problems.append(f"inst {c['id']}: unknown kind {c['kind']!r}")
        if c["kind"] == "prog" and not c["programs"]:
            problems.append(f"inst {c['id']}: on the map (kind prog) but has no programs")
        if not c.get("xy"):
            problems.append(f"inst {c['id']}: no map position (xy)")
        for p in c["programs"]:
            where = f"program {c['id']} {p.get('name')!r}"
            problems += need(p, where) + launch_problems(p, where)
    for g in D["grants"]:
        problems += need(g, f"grant {g.get('id')}")
    for l in D["lines"]:
        if l["a"] not in ids or l["b"] not in ids:
            problems.append(f"line {l['a']}-{l['b']}: endpoint not in inst")
        for it in l["items"]:
            problems += need(it, f"line {l['a']}-{l['b']}")
    problems += featured_problems(D["featured"])
    for p in D["growth_progs"] + D["hcc"]:
        if p.get("conf") != "high":
            problems.append(f"growth row {p.get('unitid')} {p.get('name')!r}: confidence {p.get('conf')!r} (only 'high' rows are published)")

    gc = growth_counts(D)
    for g in D["growth"]:
        if (g["us"], g["tx"]) != gc[g["year"]]:
            problems.append(f"growth {g['year']}: stored {g['us']}/{g['tx']} but growth_progs gives {gc[g['year']][0]}/{gc[g['year']][1]} (run growth)")

    if D["growth_unknown_us"] != str(unknown_count(D)):
        problems.append(f"growth_unknown_us: stored {D['growth_unknown_us']} but the data gives {unknown_count(D)} (run growth)")

    for r in D["ipeds"]:
        problems += need(r, f"ipeds {r.get('year')}")
    if D["ipeds"] != ipeds_rows():
        problems.append(f"ipeds: the embedded rows differ from {IPEDS.relative_to(ROOT)} (run ipeds)")

    if CHECKS.exists():
        for n, r in enumerate(read_checks(CHECKS), 2):
            problems += check_problems({k: r.get(k, "") for k in CHECK_COLS}, f"{CHECKS.name} line {n}")

    html = INDEX.read_text(encoding="utf-8")
    if "Content-Security-Policy" not in html or "default-src 'none'" not in html:
        problems.append("index.html: strict Content-Security-Policy meta tag missing")
    for f in [INDEX, ROOT / "site" / "news" / "index.html"]:
        h = f.read_text(encoding="utf-8")
        if re.search(r"<script[^>]+\bsrc=[\"']https?://", h) or re.search(r"<link[^>]+rel=[\"']stylesheet[\"'][^>]+href=[\"']https?://", h):
            problems.append(f"{f.relative_to(ROOT)}: loads a third-party script or stylesheet")
    try:
        ET.parse(ROOT / "site" / "feed.xml")
    except ET.ParseError as e:
        problems.append(f"feed.xml: not well-formed XML ({e})")

    on_map = sum(1 for c in D["inst"] if c["kind"] == "prog")
    n_prog = sum(len(c["programs"]) for c in D["inst"] if c["kind"] == "prog")
    print(f"updated {D['updated']}: {on_map} colleges on the map, {n_prog} programs, "
          f"{len(D['inst'])} institutions in total, {len(D['grants'])} grants, {len(D['lines'])} partnership lines, {len(D['featured'])} featured")
    for p in problems:
        print("PROBLEM:", p)
    print("OK" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "extract": extract()
    elif cmd == "growth": growth()
    elif cmd == "ipeds": ipeds()
    elif cmd == "embed": embed()
    elif cmd == "check": sys.exit(check())
    elif cmd == "worklist": worklist(pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else WORKLIST)
    elif cmd == "record" and len(sys.argv) > 2: record(pathlib.Path(sys.argv[2]))
    else: raise SystemExit(__doc__)
