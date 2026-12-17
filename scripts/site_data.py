#!/usr/bin/env python3
"""Move the map data between data/naaic-map.json and the copy embedded in site/index.html, and check the site.

The live page is one self-contained file. Its data lives on a single line that starts with `const D={`.
data/naaic-map.json is the readable copy of that same object.

Usage (from the repo root):
  python3 scripts/site_data.py extract   # site/index.html -> data/naaic-map.json
  python3 scripts/site_data.py growth    # recompute the yearly counts in data/naaic-map.json from growth_progs
  python3 scripts/site_data.py ipeds     # data/ipeds_cip110102_by_year.csv -> the ipeds rows in data/naaic-map.json
  python3 scripts/site_data.py embed     # data/naaic-map.json -> site/index.html
  python3 scripts/site_data.py pages     # data -> site/college/<unitid>/ pages, sitemap.xml, robots.txt, canonical links
  python3 scripts/site_data.py check     # validate data and site; non-zero exit on any problem
  python3 scripts/site_data.py worklist [FILE]  # every map program and NEEDS-VERIFICATION.md row -> a CSV to check
  python3 scripts/site_data.py record FILE      # results filled in on that CSV -> data/verification-checks.csv
"""
import base64, csv, datetime, hashlib, html as H, json, pathlib, re, sys, urllib.parse, xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX = ROOT / "site" / "index.html"
DATA = ROOT / "data" / "naaic-map.json"
IPEDS = ROOT / "data" / "ipeds_cip110102_by_year.csv"
NEEDS = ROOT / "NEEDS-VERIFICATION.md"
CHECKS = ROOT / "data" / "verification-checks.csv"
WORKLIST = ROOT / "data" / "candidates" / "verification-worklist.csv"
PREFIX = "const D="
SITE = ROOT / "site"
COLLEGE_SRC = ROOT / "scripts" / "college"
# The map's public address. Canonical links, share links and the sitemap use it.
# Change it to https://map.naaic.ai when that address is live, then run `pages`.
BASE = "https://national-applied-ai-consortium.github.io/naaic-ai-map"
TITLE = "AI Programs at U.S. Community Colleges"
# Credentials from highest to lowest, as the map ranks them (CT in site/index.html).
CREDS = [("Bachelor", "bachelor's degree", "bachelor's degrees"), ("associate", "associate degree", "associate degrees"),
         ("certificate", "certificate", "certificates")]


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


# ---- One page per college (site/college/<unitid>/) ----

def rank(p):
    """0 for a bachelor's, 1 for an associate degree, 2 for a certificate (the map's fallback)."""
    return next((i for i, (k, _, _) in enumerate(CREDS) if re.search(k, p["award"], re.I)), 2)


def n_of(n, one, many):
    return f"{n} {one if n == 1 else many}"


def post_text(c, url):
    """The copy-ready LinkedIn post. LinkedIn's share link can't fill in text, so people paste this."""
    ranks = sorted(rank(p) for p in c["programs"])
    n = len(ranks)
    if n == 1:
        what = f"an AI {CREDS[ranks[0]][1]}"
    elif ranks[0] == ranks[-1]:
        what = f"{n} AI {CREDS[ranks[0]][2]}"
    else:
        what = f"{n} AI programs, from a {CREDS[ranks[-1]][1]} to a {CREDS[ranks[0]][1]}"
    what = what.replace("a associate", "an associate")
    return (f"{c['name']} ({c['city']}, {c['state']}) offers {what}. Every program on the map links to the college's own page."
            f"\n\nSee them on {TITLE}: {url}")


CODE = re.compile(r"\s*\((?:[A-Za-z]{2,5} )?(?=[\w.-]*\d)[A-Z0-9][\w.-]*\)")


def shown_name(p, c):
    """The program name without the college's own code in brackets, such as "(2150)", unless the code is all that
    tells two of the college's programs apart. Same rule as PN() in site/index.html."""
    n = CODE.sub("", p["name"])
    return p["name"] if sum(CODE.sub("", q["name"]) == n for q in c["programs"]) > 1 else n


def award_label(p):
    """The map's credential name, then the college's own name for it when that adds something: "Bachelor's degree · BS"."""
    kind, detail = CREDS[rank(p)][1].capitalize(), p.get("award_detail") or ""
    return kind if detail.lower() in ("", kind.lower()) else f"{kind} · {detail}"


def page_assets(html):
    """The font, logo and feedback-form address, taken from site/index.html so they have one source."""
    font = re.search(r'@font-face\{font-family:"Inter";src:url\(data:font/woff;base64,([A-Za-z0-9+/=]+)\)', html)
    logo = re.search(r'<img class="logo f" src="data:image/png;base64,([A-Za-z0-9+/=]+)"', html)
    form = re.search(r'const FORM="([^"]+)",fixURL=c=>`\$\{FORM\}&(r\w+)=\$\{encodeURIComponent\(\'"(.+?)"\'\)\}&(r\w+)=', html)
    if not (font and logo and form):
        raise SystemExit("site/index.html: can't find the Inter font, the header logo or the feedback form address")
    return base64.b64decode(font[1]), base64.b64decode(logo[1]), form


def hashed(name, data):
    stem, ext = name.rsplit(".", 1)
    return f"{stem}.{hashlib.sha256(data).hexdigest()[:8]}.{ext}"


def date_label(d):
    d = datetime.date.fromisoformat(d)
    return f"{d:%b} {d.day}, {d.year}"


def college_page(c, assets, n_colleges):
    """One college's page. Every link inside the site is relative, so the page works at any address."""
    e = lambda s: H.escape(str(s))
    form, url = assets["form"], f"{BASE}/college/{c['id']}/"
    answer = '"' + form[3].replace("\\", "") + '"'  # the page's JS string escapes its apostrophe
    fix = f"{form[1]}&{form[2]}={urllib.parse.quote(answer, safe='')}&{form[4]}={urllib.parse.quote(c['name'] + ', ' + c['state'], safe='')}"
    progs = sorted(c["programs"], key=rank)
    n = len(progs)
    counts = [n_of(sum(rank(p) == i for p in progs), one, many) for i, (_, one, many) in enumerate(CREDS) if any(rank(p) == i for p in progs)]
    desc = (f"{c['name']} in {c['city']}, {c['state']} offers {n_of(n, 'AI program', 'AI programs')} for college credit "
            f"({', '.join(counts)}). Each program links to an official college source.")
    title = f"{c['name']}: AI Programs | {TITLE}"
    items = "".join(
        f'<li><span class="pn">{e(shown_name(p, c))}</span><span class="pm">{e(award_label(p))} · '
        f'<a href="{e(p["source_url"])}" target="_blank" rel="noopener noreferrer">Source: {e(re.sub(r"^www[.]", "", urllib.parse.urlsplit(p["source_url"]).hostname or ""))}<span aria-hidden="true"> ↗</span></a>'
        f' · checked {date_label(p["as_of"])}</span></li>\n' for p in progs)
    share = "https://www.linkedin.com/sharing/share-offsite/?url=" + urllib.parse.quote(url, safe="")
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; script-src 'self'; img-src 'self'; font-src 'self'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="no-referrer"><meta name="color-scheme" content="light dark">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{TITLE}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{BASE}/college/{assets['card']}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{TITLE}, from the National Applied AI Consortium">
<meta name="twitter:card" content="summary_large_image">
<!-- JSON-LD schema goes here (for example CollegeOrUniversity and EducationalOccupationalProgram). -->
<link rel="stylesheet" href="../{assets['css']}">
<script src="../{assets['js']}"></script>
</head>
<body>
<header class="band"><div class="in">
<div class="brand"><img class="logo" src="../{assets['logo']}" alt="National Applied AI Consortium" width="{assets['logo_w']}" height="32"><span class="site">{TITLE}</span></div>
<a class="back" href="../../">← Back to the map</a>
</div></header>
<main>
<section>
<p class="eyebrow">College profile</p>
<h1>{e(c['name'])}</h1>
<p class="sub">{e(c['city'])}, {e(c['state'])} · {e(c['type'])}</p>
<ul class="counts"><li class="all">{n_of(n, 'AI program', 'AI programs')}</li>{''.join(f'<li>{x}</li>' for x in counts)}</ul>
</section>
<section>
<h2>Programs</h2>
<ul class="progs">
{items}</ul>
</section>
<section class="share" aria-labelledby="shareH">
<h2 id="shareH">Share this college</h2>
<p class="sub">LinkedIn can't fill in your post for you. Copy the text below, then paste it into your post.</p>
<div class="btns"><a class="btn pri" href="{e(share)}" target="_blank" rel="noopener noreferrer">Share on LinkedIn<span aria-hidden="true"> ↗</span></a><button class="btn" type="button" data-copy="link" hidden>Copy link</button></div>
<label for="post">Post text</label>
<textarea id="post" readonly rows="5">{e(post_text(c, url))}</textarea>
<div class="btns"><button class="btn" type="button" data-copy="post" hidden>Copy post text</button></div>
<p class="status" id="copied" role="status"></p>
</section>
<footer>
<a href="{e(fix)}" target="_blank" rel="noopener noreferrer">Info wrong? Tell us<span aria-hidden="true"> ↗</span></a>
<a href="../../">See all {n_colleges} colleges on the map</a>
</footer>
</main>
</body>
</html>
"""


def logo_width(png, height=32):
    w, h = int.from_bytes(png[16:20], "big"), int.from_bytes(png[20:24], "big")
    return round(w * height / h)


def build_pages(D, html):
    """Every file `pages` writes, as {path under site/: bytes}."""
    font, logo, form = page_assets(html)
    card = (COLLEGE_SRC / "card.png").read_bytes()
    out = {}
    assets = {"font": hashed("inter.woff", font), "logo": hashed("naaic-logo.png", logo), "card": hashed("card.png", card),
              "logo_w": logo_width(logo), "form": form}
    css = (COLLEGE_SRC / "college.css").read_text(encoding="utf-8").replace("__FONT__", assets["font"]).encode()
    js = (COLLEGE_SRC / "college.js").read_bytes()
    assets["css"], assets["js"] = hashed("college.css", css), hashed("college.js", js)
    for k, data in [("font", font), ("logo", logo), ("card", card), ("css", css), ("js", js)]:
        out[f"college/{assets[k]}"] = data
    cs = sorted((c for c in D["inst"] if c["kind"] == "prog"), key=lambda c: c["id"])
    for c in cs:
        out[f"college/{c['id']}/index.html"] = college_page(c, assets, len(cs)).encode()
    locs = [f"{BASE}/"] + [f"{BASE}/college/{c['id']}/" for c in cs]
    out["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                          + "".join(f"  <url><loc>{u}</loc></url>\n" for u in locs) + "</urlset>\n").encode()
    out["robots.txt"] = f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n".encode()
    return out


CANONICAL = re.compile(r'<link rel="canonical" href="[^"]*">')
HAND_PAGES = {"index.html": "/", "news/index.html": "/news/"}  # hand-written pages whose canonical link `pages` keeps on BASE


def pages():
    files = build_pages(read_embedded(), INDEX.read_text(encoding="utf-8"))
    for old in (SITE / "college").rglob("*"):
        if old.is_file() and old.relative_to(SITE).as_posix() not in files:
            old.unlink()
    for rel, data in files.items():
        (SITE / rel).parent.mkdir(parents=True, exist_ok=True)
        (SITE / rel).write_bytes(data)
    for rel, path in HAND_PAGES.items():
        f = SITE / rel
        f.write_text(CANONICAL.sub(f'<link rel="canonical" href="{BASE}{path}">', f.read_text(encoding="utf-8"), count=1), encoding="utf-8")
    print(f"wrote {sum(1 for r in files if r.endswith('/index.html'))} college pages, sitemap.xml and robots.txt for {BASE}")


def pages_problems(D, html):
    """Problems if the built pages on disk don't match the data, so a data edit without `pages` can't merge."""
    files = build_pages(D, html)
    problems = [f"site/{rel}: out of date (run pages)" for rel, data in files.items()
                if not (SITE / rel).is_file() or (SITE / rel).read_bytes() != data]
    problems += [f"{p.relative_to(ROOT)}: not built from the data (run pages)" for p in (SITE / "college").rglob("*")
                 if p.is_file() and p.relative_to(SITE).as_posix() not in files]
    for rel, path in HAND_PAGES.items():
        if f'<link rel="canonical" href="{BASE}{path}">' not in (SITE / rel).read_text(encoding="utf-8"):
            problems.append(f"site/{rel}: canonical link is not {BASE}{path} (run pages)")
    return problems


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
    problems += pages_problems(D, html)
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
    elif cmd == "pages": pages()
    elif cmd == "check": sys.exit(check())
    elif cmd == "worklist": worklist(pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else WORKLIST)
    elif cmd == "record" and len(sys.argv) > 2: record(pathlib.Path(sys.argv[2]))
    else: raise SystemExit(__doc__)
