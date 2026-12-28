#!/usr/bin/env python3
"""Build the unified Vis4Und site from catalog.json.

  python3 tools/build.py                 # full site: index, 4 domain pages, fundamentals, papers, topics, README, link check
  python3 tools/build.py --page SLUG     # only pages/SLUG/index.html
  python3 tools/build.py --paper SLUG    # only papers/SLUG/index.html

Marker blocks filled automatically (never hand-edit their contents):
  Fundamentals (pages/<slug>/) & Engram-native papers (papers/<slug>/):
    <!-- v4u:head --> ... <!-- /v4u:head -->
    <!-- v4u:nav -->  ... <!-- /v4u:nav -->
    <!-- v4u:foot --> ... <!-- /v4u:foot -->
  Legacy migrated papers & topics (VisualizedAcademicPapers):
    <!-- vap:nav-style --> ... <!-- /vap:nav-style -->
    <!-- vap:nav --> ... <!-- /vap:nav -->
"""
import hashlib
import html
import json
import os
import re
import sys
from urllib.parse import quote, unquote, urlsplit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KATEX = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist"
FONTS = (
    "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600"
    "&family=Source+Serif+4:ital,wght@0,400;0,600;1,400"
    "&family=JetBrains+Mono:wght@400;500"
    "&family=Noto+Sans+SC:wght@400;500;600"
    "&family=Noto+Serif+SC:wght@400;600&display=swap"
)

BRAND_MARK = (
    '<svg class="v4u-mark" viewBox="0 0 20 20" fill="none" aria-hidden="true">'
    '<rect x="2.2" y="2.2" width="15.6" height="15.6" rx="3" stroke="currentColor" stroke-width="1.6"/>'
    '<path d="M6.2 7 10 13.5 13.8 7" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
    "</svg>"
)

LEGACY_NAV_STYLE = """<!-- vap:nav-style -->
<style>
.vapnav{box-sizing:border-box;width:100%;border-bottom:1px solid color-mix(in srgb,currentColor 13%,transparent);color:inherit}
.vapnav-in{box-sizing:border-box;max-width:960px;margin:0 auto;min-height:52px;padding:12px 20px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 20px;font:400 14px/1.4 "Inter","Noto Sans SC",system-ui,-apple-system,"PingFang SC",sans-serif;letter-spacing:0}
.vapnav a{color:inherit;text-decoration:none;opacity:.72}
.vapnav a:hover,.vapnav a:focus-visible{opacity:1}
.vapnav a.vapnav-brand{opacity:1;font-weight:500;display:inline-flex;align-items:center;gap:7px}
.vapnav a[aria-current="page"]{opacity:1;font-weight:500}
.vapnav-crumb,.vapnav-links{display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px}
.vapnav-sep{opacity:.35}
</style>
<!-- /vap:nav-style -->"""

NAV_STYLE_RE = re.compile(r"<!-- vap:nav-style -->.*?<!-- /vap:nav-style -->\n?", re.S)
NAV_RE = re.compile(r"<!-- vap:nav -->.*?<!-- /vap:nav -->\n?", re.S)
BODY_OPEN = re.compile(r"<body\b[^>]*>\n?", re.I)
HEAD_CLOSE = re.compile(r"</head\s*>", re.I)
ATTR_REF = re.compile(r"""\b(?:src|href|poster)\s*=\s*["']([^"']+)["']""", re.I)
JS_REF = re.compile(r"""["'`]((?:\./)?fig/[^"'`$\s]+)["'`]""")

problems = []
to_check = []
SINGLE_MODE = False


def esc(s):
    return html.escape(str(s), quote=True)


def ver(rel):
    with open(os.path.join(ROOT, rel), "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]


def load():
    with open(os.path.join(ROOT, "catalog.json"), encoding="utf-8") as f:
        cat = json.load(f)
    domains = {d["id"]: d for d in cat.get("paper_domains", [])}
    secs = {s["id"]: s for s in cat.get("sections", [])}
    topics = {t["id"]: t for t in cat.get("topics", [])}
    seen_pages = set()
    for p in cat.get("pages", []):
        if p["slug"] in seen_pages:
            problems.append(f"catalog: duplicate page slug {p['slug']}")
        seen_pages.add(p["slug"])
        if p["section"] not in secs:
            problems.append(f"catalog: page {p['slug']} has unknown section {p['section']}")
    seen_papers = set()
    for p in cat.get("papers", []):
        if p["slug"] in seen_papers:
            problems.append(f"catalog: duplicate paper slug {p['slug']}")
        seen_papers.add(p["slug"])
        if p["domain"] not in domains:
            problems.append(f"catalog: paper {p['slug']} has unknown domain {p['domain']}")
        else:
            valid = set(domains[p["domain"]]["labels"])
            for lbl in p.get("labels", []):
                if lbl not in valid:
                    problems.append(f"catalog: paper {p['slug']} uses unknown label '{lbl}' for domain {p['domain']}")
    return cat, domains, secs, topics


def head_block(rel):
    return (
        "<!-- v4u:head -->\n"
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        f'<link rel="icon" type="image/svg+xml" href="{rel}assets/favicon.svg">\n'
        f'<link rel="icon" type="image/png" sizes="32x32" href="{rel}assets/favicon-32.png">\n'
        f'<link rel="apple-touch-icon" sizes="180x180" href="{rel}assets/apple-touch-icon.png">\n'
        '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
        f'<link rel="stylesheet" href="{FONTS}">\n'
        f'<link rel="stylesheet" href="{KATEX}/katex.min.css">\n'
        f'<link rel="stylesheet" href="{rel}assets/v4u.css?v={ver("assets/v4u.css")}">\n'
        f'<script defer src="{KATEX}/katex.min.js"></script>\n'
        f'<script defer src="{KATEX}/contrib/auto-render.min.js"></script>\n'
        f'<script src="{rel}assets/v4u.js?v={ver("assets/v4u.js")}"></script>\n'
        "<!-- /v4u:head -->"
    )


def top_nav(rel, crumb_parts=None, active=None):
    crumb = [f'<a class="v4u-brand" href="{rel or "./"}">{BRAND_MARK}<span>Vis4Und</span></a>']
    for label_text, href in (crumb_parts or []):
        crumb.append('<span class="v4u-sep" aria-hidden="true">/</span>')
        if href:
            crumb.append(f'<a href="{esc(href)}">{esc(label_text)}</a>')
        else:
            crumb.append(f"<span>{esc(label_text)}</span>")
    p_cur = ' aria-current="page"' if active == "papers" else ""
    f_cur = ' aria-current="page"' if active == "fundamentals" else ""
    home_papers = f"{rel}#papers" if rel else "#papers"
    home_funds = f"{rel}#fundamentals" if rel else "#fundamentals"
    return (
        '<nav class="v4u-nav" aria-label="站点导航"><div class="v4u-nav-in">'
        f'<span class="v4u-crumb">{"".join(crumb)}</span>'
        f'<span class="v4u-links">'
        f'<a href="{home_papers}"{p_cur}>论文</a>'
        f'<a href="{home_funds}"{f_cur}>基础知识</a>'
        '<button type="button" class="v4u-theme" aria-label="切换深浅色">深色</button>'
        "</span></div></nav>"
    )


def nav_block_page(secs, p):
    s = secs[p["section"]]
    inner = top_nav("../../", [("基础知识", "../../#fundamentals"), (s["title"], f"../../fundamentals/{s['id']}/")], active="fundamentals")
    return f"<!-- v4u:nav -->\n{inner}\n<!-- /v4u:nav -->"


def nav_block_paper(domains, p):
    d = domains[p["domain"]]
    inner = top_nav("../../", [("论文", "../../#papers"), (d["title"], f"../../sections/{d['id']}/")], active="papers")
    return f"<!-- v4u:nav -->\n{inner}\n<!-- /v4u:nav -->"


def legacy_nav_paper(domains, p):
    d = domains[p["domain"]]
    return (
        "<!-- vap:nav -->\n"
        '<div class="vapnav" role="navigation" aria-label="站点导航"><div class="vapnav-in">'
        '<span class="vapnav-crumb">'
        f'<a class="vapnav-brand" href="../../">{BRAND_MARK}<span>Vis4Und</span></a>'
        '<span class="vapnav-sep" aria-hidden="true">/</span>'
        '<a href="../../#papers">论文</a>'
        '<span class="vapnav-sep" aria-hidden="true">/</span>'
        f'<a href="../../sections/{esc(d["id"])}/">{esc(d["title"])}</a>'
        "</span>"
        '<span class="vapnav-links">'
        f'<a href="../../sections/{esc(d["id"])}/">← 返回 {esc(d["title"])}</a>'
        '<a href="../../#fundamentals">基础知识</a>'
        "</span></div></div>\n<!-- /vap:nav -->\n"
    )


def legacy_nav_topic(t):
    return (
        "<!-- vap:nav -->\n"
        '<div class="vapnav" role="navigation" aria-label="站点导航"><div class="vapnav-in">'
        '<span class="vapnav-crumb">'
        f'<a class="vapnav-brand" href="../../">{BRAND_MARK}<span>Vis4Und</span></a>'
        '<span class="vapnav-sep" aria-hidden="true">/</span>'
        '<a href="../../sections/robotics/">Robotics</a>'
        '<span class="vapnav-sep" aria-hidden="true">/</span>'
        f'<a aria-current="page" href="./">{esc(t["title"])}</a>'
        "</span>"
        '<span class="vapnav-links">'
        '<a href="../../#papers">论文</a>'
        '<a href="../../#fundamentals">基础知识</a>'
        "</span></div></div>\n<!-- /vap:nav -->\n"
    )


def foot_block_page(cat, p):
    ps = cat["pages"]
    i = next(k for k, q in enumerate(ps) if q["slug"] == p["slug"])
    parts = []
    if i > 0:
        q = ps[i - 1]
        parts.append(f'<a class="pv" href="../{esc(q["slug"])}/"><span>上一篇</span>{esc(q["title"])}</a>')
    if i + 1 < len(ps):
        q = ps[i + 1]
        parts.append(f'<a class="nx" href="../{esc(q["slug"])}/"><span>下一篇</span>{esc(q["title"])}</a>')
    return f'<!-- v4u:foot -->\n<footer class="v4u-foot"><div class="v4u-foot-in">{"".join(parts)}</div></footer>\n<!-- /v4u:foot -->'


def papers_in_domain(cat, domain_id):
    ps = [p for p in cat["papers"] if p["domain"] == domain_id]
    return sorted(ps, key=lambda p: (p.get("date", ""), p["title"].lower()), reverse=True)


def foot_block_paper(cat, p):
    ps = papers_in_domain(cat, p["domain"])
    i = next(k for k, q in enumerate(ps) if q["slug"] == p["slug"])
    parts = []
    if i > 0:
        q = ps[i - 1]
        parts.append(f'<a class="pv" href="../{esc(q["slug"])}/"><span>较新</span>{esc(q["title"])}</a>')
    if i + 1 < len(ps):
        q = ps[i + 1]
        parts.append(f'<a class="nx" href="../{esc(q["slug"])}/"><span>较早</span>{esc(q["title"])}</a>')
    return f'<!-- v4u:foot -->\n<footer class="v4u-foot"><div class="v4u-foot-in">{"".join(parts)}</div></footer>\n<!-- /v4u:foot -->'


def put(text, name, block, path):
    rx = re.compile(rf"<!-- v4u:{name} -->.*?<!-- /v4u:{name} -->", re.S)
    if not rx.search(text):
        problems.append(f"{path}: missing <!-- v4u:{name} --> markers")
        return text
    return rx.sub(lambda m: block, text, count=1)


def set_legacy_nav(page, nav):
    page = NAV_STYLE_RE.sub("", page)
    page = NAV_RE.sub("", page)
    page = re.sub(r'<link\s+rel="icon"\s+href="data:,"[^>]*>\n?', "", page)
    icons = (
        '<link rel="icon" type="image/svg+xml" href="../../assets/favicon.svg">\n'
        '<link rel="icon" type="image/png" sizes="32x32" href="../../assets/favicon-32.png">\n'
        '<link rel="apple-touch-icon" sizes="180x180" href="../../assets/apple-touch-icon.png">\n'
    )
    if "../../assets/favicon.svg" not in page:
        page = HEAD_CLOSE.sub(lambda m: icons + LEGACY_NAV_STYLE + "\n" + m.group(0), page, count=1)
    else:
        page = HEAD_CLOSE.sub(lambda m: LEGACY_NAV_STYLE + "\n" + m.group(0), page, count=1)
    page = BODY_OPEN.sub(lambda m: m.group(0).rstrip("\n") + "\n" + nav, page, count=1)
    return page


def write_if_changed(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    old = None
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            old = f.read()
    if old != text:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return True
    return False


def check_refs(path, text):
    base = os.path.dirname(path)
    no_script = re.sub(r"<script\b[^>]*>.*?</script>", "", text, flags=re.S | re.I)
    refs = set(ATTR_REF.findall(no_script)) | set(JS_REF.findall(text))
    for ref in sorted(refs):
        if re.match(r"^(?:[a-z][a-z0-9+.-]*:|//|#)", ref, re.I) or "${" in ref:
            continue
        u = urlsplit(ref)
        p = unquote(u.path)
        if not p:
            continue
        tgt = os.path.normpath(os.path.join(base, p))
        if p.endswith("/") or os.path.isdir(tgt):
            tgt = os.path.join(tgt, "index.html")
        if not os.path.exists(tgt):
            if SINGLE_MODE and (ref.startswith("../") or ref.startswith("../../")):
                continue
            problems.append(f"{os.path.relpath(path, ROOT)}: broken link {ref}")


def build_fundamental_page(cat, secs, p):
    path = os.path.join(ROOT, "pages", p["slug"], "index.html")
    if not os.path.isfile(path):
        problems.append(f"missing page: pages/{p['slug']}/index.html")
        return False
    with open(path, encoding="utf-8") as f:
        text = f.read()
    text = put(text, "head", head_block("../../"), path)
    text = put(text, "nav", nav_block_page(secs, p), path)
    text = put(text, "foot", foot_block_page(cat, p), path)
    text = re.sub(r"<html\b[^>]*>", f'<html lang="zh-CN" data-sec="{p["section"]}">', text, count=1)
    changed = write_if_changed(path, text)
    to_check.append((path, text))
    return changed


def build_paper_page(cat, domains, p):
    path = os.path.join(ROOT, "papers", p["slug"], "index.html")
    if not os.path.isfile(path):
        problems.append(f"missing paper: papers/{p['slug']}/index.html")
        return False
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if "<!-- v4u:head -->" in text:
        text = put(text, "head", head_block("../../"), path)
        text = put(text, "nav", nav_block_paper(domains, p), path)
        text = put(text, "foot", foot_block_paper(cat, p), path)
    else:
        text = set_legacy_nav(text, legacy_nav_paper(domains, p))
    changed = write_if_changed(path, text)
    to_check.append((path, text))
    return changed


def build_topic_page(t):
    path = os.path.join(ROOT, t["page"], "index.html")
    if not os.path.isfile(path):
        problems.append(f"missing topic: {t['page']}index.html")
        return False
    with open(path, encoding="utf-8") as f:
        text = f.read()
    text = set_legacy_nav(text, legacy_nav_topic(t))
    changed = write_if_changed(path, text)
    to_check.append((path, text))
    return changed


def build_domains(cat, domains):
    with open(os.path.join(ROOT, "tools", "domain.template.html"), encoding="utf-8") as f:
        tpl = f.read()
    changed = []
    for d in cat["paper_domains"]:
        ps = papers_in_domain(cat, d["id"])
        counts = {lbl: sum(1 for p in ps if lbl in p.get("labels", [])) for lbl in d["labels"]}
        btns = [f'      <button type="button" class="filter-btn" data-label="" aria-pressed="true">全部<span class="fc">{len(ps)}</span></button>']
        for lbl in d["labels"]:
            btns.append(f'      <button type="button" class="filter-btn" data-label="{esc(lbl)}" aria-pressed="false">{esc(lbl)}<span class="fc">{counts[lbl]}</span></button>')
        rows = []
        for p in ps:
            labels = p.get("labels", [])
            hay = " ".join([
                d["id"], d["title"], p["title"], p.get("full_title", ""),
                p.get("arxiv", ""), p.get("org", ""), p.get("summary", ""),
                " ".join(labels), " ".join(p.get("keywords", [])),
            ]).lower()
            ax = (
                f'<small>arXiv:{esc(p["arxiv"])}</small>' if p.get("arxiv")
                else (f'<small>{esc(p["source"])}</small>' if p.get("source") else "")
            )
            tag_str = " · ".join(labels)
            rows.append(
                f'    <li class="entry-item" data-labels="{esc("|".join(labels))}" data-hay="{esc(hay)}">'
                f'<div class="entry-date">{esc(p.get("date", ""))}{ax}</div>'
                f'<div class="entry-body">'
                f'<div class="entry-head"><a class="entry-title" href="../../papers/{esc(p["slug"])}/">{esc(p["title"])}</a>'
                f'<span class="entry-tags">{esc(tag_str)}</span></div>'
                f'<p class="entry-sum">{esc(p.get("summary", ""))}</p>'
                f"</div></li>"
            )
        rel_topics = [t for t in cat.get("topics", []) if t.get("domain", "robotics") == d["id"]]
        topic_strip = ""
        if rel_topics:
            links = "".join(f'<a href="../../{esc(t["page"])}">{esc(t["title"])}</a>' for t in rel_topics)
            topic_strip = f'  <div class="topic-strip"><span class="topic-strip-h">专题对照</span>{links}</div>'
        nav_html = top_nav("../../", [("论文", "../../#papers"), (d["title"], None)], active="papers")
        out = (
            tpl.replace("{{HEAD}}", head_block("../../"))
            .replace("{{NAV}}", nav_html)
            .replace("{{DOMAIN_TITLE}}", esc(d["title"]))
            .replace("{{TOTAL_COUNT}}", f"{len(ps)} 篇")
            .replace("{{FILTER_BUTTONS}}", "\n".join(btns))
            .replace("{{PAPER_ROWS}}", "\n".join(rows))
            .replace("{{EMPTY_HIDDEN}}", "hidden" if ps else "")
            .replace("{{TOPIC_STRIP}}", topic_strip)
        )
        path = os.path.join(ROOT, "sections", d["id"], "index.html")
        if write_if_changed(path, out):
            changed.append(os.path.relpath(path, ROOT))
        to_check.append((path, out))
    return changed


def build_fundamentals(cat):
    with open(os.path.join(ROOT, "tools", "fundamentals.template.html"), encoding="utf-8") as f:
        tpl = f.read()
    changed = []
    for s in cat["sections"]:
        ps = [q for q in cat["pages"] if q["section"] == s["id"]]
        rows = []
        for q in ps:
            hay = " ".join([
                s["id"], s["title"], s.get("en", ""),
                q["title"], q.get("short", ""), q.get("en", ""), q.get("summary", ""),
            ]).lower()
            rows.append(
                f'    <li class="entry-item" data-hay="{esc(hay)}">'
                f'<div class="entry-date">({esc(q["no"])})</div>'
                f'<div class="entry-body">'
                f'<div class="entry-head"><a class="entry-title" href="../../pages/{esc(q["slug"])}/">{esc(q["title"])}</a>'
                f'<span class="entry-tags">{esc(q.get("en", ""))}</span></div>'
                f'<p class="entry-sum">{esc(q.get("summary", ""))}</p>'
                f"</div></li>"
            )
        nav_html = top_nav("../../", [("基础知识", "../../#fundamentals"), (s["title"], None)], active="fundamentals")
        out = (
            tpl.replace("{{HEAD}}", head_block("../../"))
            .replace("{{NAV}}", nav_html)
            .replace("{{SEC_TITLE}}", esc(s["title"]))
            .replace("{{TOTAL_COUNT}}", f"{len(ps)} 篇")
            .replace("{{FUND_ROWS}}", "\n".join(rows))
        )
        path = os.path.join(ROOT, "fundamentals", s["id"], "index.html")
        if write_if_changed(path, out):
            changed.append(os.path.relpath(path, ROOT))
        to_check.append((path, out))
    return changed


def build_home(cat, domains, secs):
    with open(os.path.join(ROOT, "tools", "home.template.html"), encoding="utf-8") as f:
        tpl = f.read()

    # 1. Paper domain cards (no papers listed directly on home — click into domain!)
    domain_cards = []
    for d in cat["paper_domains"]:
        ps = papers_in_domain(cat, d["id"])
        label_links = []
        for lbl in d["labels"]:
            href = f'sections/{d["id"]}/?label={quote(lbl)}'
            label_links.append(f'<a class="label-link" href="{esc(href)}">{esc(lbl)}</a>')
        domain_cards.append(
            '        <div class="domain-card">'
            '<div class="domain-head">'
            f'<a class="domain-title" href="sections/{esc(d["id"])}/">{esc(d["title"])}</a>'
            f'<span class="domain-count">{len(ps)}</span>'
            "</div>"
            f'<div class="domain-labels">{"".join(label_links)}</div>'
            "</div>"
        )

    # 2. Fundamentals 2x2 domain cards (click into section to see sub-topics)
    fund_groups = []
    for s in cat["sections"]:
        ps = [q for q in cat["pages"] if q["section"] == s["id"]]
        fund_groups.append(
            f'        <a class="domain-card domain-card-link" id="{esc(s["id"])}" href="fundamentals/{esc(s["id"])}/">'
            '<div class="domain-head">'
            f'<span class="domain-title">{esc(s["title"])}</span>'
            f'<span class="domain-count">{len(ps)}</span>'
            "</div>"
            "</a>"
        )

    # 3. Search index across ALL papers & fundamentals
    index = []
    for p in sorted(cat["papers"], key=lambda x: (x.get("date", ""), x["title"].lower()), reverse=True):
        d = domains[p["domain"]]
        labels = p.get("labels", [])
        hay = " ".join([
            "论文", "paper", d["id"], d["title"], p["title"], p.get("full_title", ""),
            p.get("arxiv", ""), p.get("org", ""), p.get("summary", ""),
            " ".join(labels), " ".join(p.get("keywords", [])),
        ]).lower()
        index.append({
            "kind": "paper",
            "title": p["title"],
            "href": f"papers/{p['slug']}/",
            "date": p.get("date", ""),
            "arxiv": f"arXiv:{p['arxiv']}" if p.get("arxiv") else p.get("source", ""),
            "domain": d["id"],
            "domainTitle": d["title"],
            "labels": labels,
            "summary": p.get("summary", ""),
            "hay": hay,
        })
    for q in cat["pages"]:
        s = secs[q["section"]]
        hay = " ".join([
            "基础知识", "fundamentals", s["id"], s["title"], s.get("en", ""),
            q["title"], q.get("short", ""), q.get("en", ""), q.get("summary", ""),
        ]).lower()
        index.append({
            "kind": "fundamental",
            "title": q["title"],
            "href": f"pages/{q['slug']}/",
            "group": s["title"],
            "summary": q.get("summary", ""),
            "hay": hay,
        })

    search_json = json.dumps(index, ensure_ascii=False).replace("</", "<\\/")
    out = (
        tpl.replace("{{HEAD}}", head_block(""))
        .replace("{{NAV}}", top_nav(""))
        .replace("{{PAPER_COUNT}}", f"{len(cat['papers'])} 篇")
        .replace("{{FUND_COUNT}}", f"{len(cat['pages'])} 篇")
        .replace("{{PAPER_DOMAINS}}", "\n".join(domain_cards))
        .replace("{{FUNDAMENTALS}}", "\n".join(fund_groups))
        .replace("{{SEARCH_INDEX}}", search_json)
    )
    path = os.path.join(ROOT, "index.html")
    changed = write_if_changed(path, out)
    to_check.append((path, out))
    return changed


README_RE = re.compile(r"(<!-- catalog:start -->\n).*?(<!-- catalog:end -->)", re.S)


def build_readme(cat, domains, secs):
    path = os.path.join(ROOT, "README.md")
    if not os.path.isfile(path):
        return False
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if not README_RE.search(text):
        problems.append("README.md: missing catalog markers")
        return False
    site = cat["site_url"].rstrip("/") + "/"
    lines = ["## 论文\n"]
    for d in cat["paper_domains"]:
        ps = papers_in_domain(cat, d["id"])
        lines.append(f"### {d['title']}（{len(ps)} 篇）\n")
        for p in ps:
            lbls = " / ".join(p.get("labels", []))
            ax = f" · arXiv:{p['arxiv']}" if p.get("arxiv") else (f" · {p['source']}" if p.get("source") else "")
            lines.append(f"- [{p['title']}]({site}papers/{p['slug']}/)（{lbls}{ax}）— {p.get('summary', '')}")
        lines.append("")
    lines.append("## 基础知识\n")
    for s in cat["sections"]:
        lines.append(f"### ({s['no']}) {s['title']}\n")
        for q in [x for x in cat["pages"] if x["section"] == s["id"]]:
            lines.append(f"- ({q['no']}) [{q['title']}]({site}pages/{q['slug']}/) — {q['summary']}")
        lines.append("")
    body = "\n".join(lines)
    return write_if_changed(path, README_RE.sub(lambda m: m.group(1) + body + m.group(2), text))


def main():
    global SINGLE_MODE
    cat, domains, secs, topics = load()
    args = sys.argv[1:]
    changed = []
    if args[:1] == ["--page"]:
        SINGLE_MODE = True
        slug = args[1]
        p = next((q for q in cat["pages"] if q["slug"] == slug), None)
        if not p:
            sys.exit(f"unknown page slug {slug}")
        if build_fundamental_page(cat, secs, p):
            changed.append(f"pages/{slug}/index.html")
    elif args[:1] == ["--paper"]:
        SINGLE_MODE = True
        slug = args[1]
        p = next((q for q in cat["papers"] if q["slug"] == slug), None)
        if not p:
            sys.exit(f"unknown paper slug {slug}")
        if build_paper_page(cat, domains, p):
            changed.append(f"papers/{slug}/index.html")
    else:
        if build_home(cat, domains, secs):
            changed.append("index.html")
        changed.extend(build_domains(cat, domains))
        changed.extend(build_fundamentals(cat))
        for p in cat["pages"]:
            if build_fundamental_page(cat, secs, p):
                changed.append(f"pages/{p['slug']}/index.html")
        for p in cat["papers"]:
            if build_paper_page(cat, domains, p):
                changed.append(f"papers/{p['slug']}/index.html")
        for t in cat.get("topics", []):
            if build_topic_page(t):
                changed.append(f"{t['page']}index.html")
        if build_readme(cat, domains, secs):
            changed.append("README.md")

    for path, text in to_check:
        check_refs(path, text)
    for c in changed:
        print("wrote", c)
    if problems:
        print("\n".join("PROBLEM: " + x for x in problems))
        sys.exit(1)
    print(f"ok: {len(cat['papers'])} papers, {len(cat['pages'])} fundamentals, {len(cat['paper_domains'])} domains")


if __name__ == "__main__":
    main()
