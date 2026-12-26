#!/usr/bin/env python3
"""Build the static L.A.W.S. rules site.

Reads the Markdown rules (Obsidian vault layout) and writes plain HTML into
webroot/. Python 3 standard library only — nothing to install.

    python3 tools/build.py                      # build from ./content
    python3 tools/build.py --src "~/Documents/Neuromancer/Larp Laws"
                                                # copy the vault into ./content, then build

Folders whose names start with "_" (e.g. _design-notes) are never published.
"""
import argparse, html, json, os, re, shutil, sys
from urllib.parse import quote, unquote
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
WEBROOT = ROOT / "webroot"
TOOLS = ROOT / "tools"
SITE_NAME = "L.A.W.S."
IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif")
HERO = ('<div class="hero"><img src="/assets/logo.png" width="720" height="1005" '
        'alt="L.A.W.S.: a deer skull with antlers, a sword running down through it, and the letters L, A, W and S around it"></div>')

# ----------------------------------------------------------------- helpers

def slugify(text):
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[*_`]", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[^\w\s-]", "", text.strip().lower())
    return re.sub(r"\s+", "-", text)

def strip_prefix(name):
    return re.sub(r"^\d+-", "", name)

def read_page(path):
    raw = path.read_text(encoding="utf-8")
    meta = {}
    if raw.startswith("---\n"):
        end = raw.find("\n---", 4)
        if end != -1:
            for line in raw[4:end].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
            raw = raw[end + 4:].lstrip("\n")
    return meta, raw

# ------------------------------------------------------------ inline markup

ALLOWED_TAGS = re.compile(r"</?(em|strong|b|i|u|br|center|sup|sub|small|span|kbd)(\s[^<>]*)?/?>", re.I)

class Inline:
    def __init__(self, link_resolver, image_resolver=None):
        self.resolve = link_resolver
        self.resolve_image = image_resolver or (lambda u: (u, True))

    def image(self, target, alt, size):
        src, ok = self.resolve_image(target)
        if not ok:
            return f'<span class="deadlink" title="Image not found">[image: {html.escape(target)}]</span>'
        attrs = ""
        m = re.match(r"^(\d+)(?:x(\d+))?$", (size or "").strip())
        if m:
            attrs += f' width="{m.group(1)}"' + (f' height="{m.group(2)}"' if m.group(2) else "")
        return (f'<img src="{html.escape(src, quote=True)}" alt="{html.escape(alt, quote=True)}"'
                f'{attrs} loading="lazy">')

    def __call__(self, text):
        stash = []
        def keep(s):
            stash.append(s)
            return f"\x00{len(stash)-1}\x00"
        # code spans
        text = re.sub(r"`([^`]+)`", lambda m: keep(f"<code>{html.escape(m.group(1))}</code>"), text)
        # images: Obsidian ![[file.png|300]] and Markdown ![alt|300](file.png)
        def obs_img(m):
            name, opt = m.group(1).strip(), (m.group(2) or "").strip()
            size = opt if re.match(r"^\d+(x\d+)?$", opt) else ""
            alt = "" if size else opt
            return keep(self.image(name, alt or Path(name).stem.replace("-", " ").replace("_", " "), size))
        text = re.sub(r"!\[\[([^\]|]+?)(?:\|([^\]]*))?\]\]", obs_img, text)
        def md_img(m):
            alt, url = m.group(1), m.group(2).strip("<>")
            size = ""
            if "|" in alt:
                alt, _, size = alt.rpartition("|")
            return keep(self.image(url, alt.strip(), size))
        text = re.sub(r"!\[([^\]]*)\]\((<[^>]+>|[^)\s]+)(?:\s+\"[^\"]*\")?\)", md_img, text)
        # allowed raw html tags
        text = ALLOWED_TAGS.sub(lambda m: keep(m.group(0)), text)
        # links [text](url)
        def link(m):
            label, url = m.group(1), m.group(2).strip()
            href, ok = self.resolve(url)
            inner = self(label)
            if not ok:
                return keep(f'<span class="deadlink" title="Not published yet">{inner}</span>')
            ext = ' rel="noopener"' if href.startswith("http") else ""
            return keep(f'<a href="{html.escape(href, quote=True)}"{ext}>{inner}</a>')
        text = re.sub(r"\[((?:[^\[\]]|\[[^\[\]]*\])+)\]\(([^)\s]+)\)", link, text)
        text = html.escape(text, quote=False)
        text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
        text = re.sub(r"__(.+?)__", r"<strong>\1</strong>", text)
        text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
        text = re.sub(r"(?<![\w_])_(?!\s)(.+?)(?<!\s)_(?![\w_])", r"<em>\1</em>", text)
        text = re.sub(r"  $", "<br>", text)
        for _ in range(3):
            text = re.sub(r"\x00(\d+)\x00", lambda m: stash[int(m.group(1))], text)
        return text

# ------------------------------------------------------------- block markup

LIST_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")
CALLOUT_RE = re.compile(r"^\[!(\w+)\]\s*(.*)$")

def indent_of(s):
    return len(s.replace("\t", "    ")) - len(s.replace("\t", "    ").lstrip(" "))

class Markdown:
    def __init__(self, inline):
        self.inline = inline
        self.headings = []

    def convert(self, text):
        self.headings = []
        return self.blocks(text.replace("\r\n", "\n").split("\n"))

    def blocks(self, lines):
        out, i, n = [], 0, len(lines)
        while i < n:
            line = lines[i]
            s = line.strip()
            if not s:
                i += 1; continue
            # fenced code
            if s.startswith("```"):
                j = i + 1
                while j < n and not lines[j].strip().startswith("```"):
                    j += 1
                code = "\n".join(lines[i+1:j])
                out.append(f"<pre><code>{html.escape(code)}</code></pre>")
                i = j + 1; continue
            # heading
            m = re.match(r"^(#{1,6})\s+(.*?)\s*#*$", s)
            if m:
                lvl, txt = len(m.group(1)), m.group(2)
                hid = slugify(txt)
                self.headings.append((lvl, txt, hid))
                anchor = f'<a class="anchor" href="#{hid}" aria-label="Link to this section">#</a>' if lvl > 1 else ""
                out.append(f'<h{lvl} id="{hid}">{self.inline(txt)}{anchor}</h{lvl}>')
                i += 1; continue
            # horizontal rule
            if re.match(r"^(-{3,}|\*{3,}|_{3,})$", s):
                out.append("<hr>"); i += 1; continue
            # table
            if s.startswith("|") and i + 1 < n and re.match(r"^\|?\s*:?-{2,}", lines[i+1].strip()):
                j = i + 2
                while j < n and lines[j].strip().startswith("|"):
                    j += 1
                out.append(self.table(lines[i:j]))
                i = j; continue
            # blockquote / callout
            if s.startswith(">"):
                j = i
                quoted = []
                while j < n and lines[j].strip().startswith(">"):
                    quoted.append(re.sub(r"^\s*> ?", "", lines[j]))
                    j += 1
                out.append(self.quote(quoted))
                i = j; continue
            # bare "!note text" (Obsidian shorthand used once)
            m = re.match(r"^!(note|info|warning|question)\s+(.*)$", s)
            if m:
                out.append(self.callout(m.group(1), "", [m.group(2)]))
                i += 1; continue
            # list
            if LIST_RE.match(line):
                j = i + 1
                while j < n:
                    l = lines[j]
                    if not l.strip():
                        # blank: continue only if next non-blank is indented or a list item
                        k = j + 1
                        while k < n and not lines[k].strip():
                            k += 1
                        if k < n and (LIST_RE.match(lines[k]) or indent_of(lines[k]) > 0):
                            j = k; continue
                        break
                    if LIST_RE.match(l) or indent_of(l) > 0:
                        j += 1; continue
                    break
                out.append(self.listblock([l for l in lines[i:j] if l.strip()]))
                i = j; continue
            # raw html block
            if re.match(r"^<(div|center|table|details|p|section|aside)\b", s, re.I) or re.match(r"^</(div|center|details|section|aside)>", s, re.I):
                out.append(s); i += 1; continue
            # paragraph
            j = i
            para = []
            while j < n and lines[j].strip() and not (
                lines[j].strip().startswith(("#", ">", "```", "|")) or LIST_RE.match(lines[j])
                or re.match(r"^(-{3,}|\*{3,})$", lines[j].strip())):
                para.append(lines[j].rstrip("\n"))
                j += 1
            if not para:
                para = [lines[i]]; j = i + 1
            txt = "\n".join(p if p.endswith("  ") else p.strip() for p in para)
            out.append(f"<p>{self.inline(txt)}</p>")
            i = j
        return "\n".join(out)

    def table(self, rows):
        def cells(r):
            r = r.strip()
            if r.startswith("|"): r = r[1:]
            if r.endswith("|"): r = r[:-1]
            return [c.strip() for c in re.split(r"(?<!\\)\|", r)]
        head = cells(rows[0])
        aligns = []
        for c in cells(rows[1]):
            if c.startswith(":") and c.endswith(":"): aligns.append("center")
            elif c.endswith(":"): aligns.append("right")
            else: aligns.append("")
        def td(tag, c, k):
            a = aligns[k] if k < len(aligns) else ""
            st = f' style="text-align:{a}"' if a else ""
            return f"<{tag}{st}>{self.inline(c)}</{tag}>"
        h = "".join(td("th", c, k) for k, c in enumerate(head))
        body = []
        for r in rows[2:]:
            cs = cells(r)
            cs += [""] * (len(head) - len(cs))
            body.append("<tr>" + "".join(td("td", c, k) for k, c in enumerate(cs[:len(head)])) + "</tr>")
        return f'<div class="table-wrap"><table><thead><tr>{h}</tr></thead><tbody>{"".join(body)}</tbody></table></div>'

    def quote(self, lines):
        first = lines[0].strip() if lines else ""
        m = CALLOUT_RE.match(first)
        if m:
            return self.callout(m.group(1).lower(), m.group(2), lines[1:])
        return f"<blockquote>{self.blocks(lines)}</blockquote>"

    LABELS = {"note": "Note", "info": "Info", "question": "Open question", "important": "Important",
              "warning": "Warning", "tip": "Tip"}

    def callout(self, kind, title, body):
        title_html = self.inline(title) if title else self.LABELS.get(kind, kind.title())
        return (f'<aside class="callout callout-{html.escape(kind)}"><div class="callout-title">{title_html}</div>'
                f'{self.blocks(body)}</aside>')

    def listblock(self, lines):
        # parse into a tree of (ordered, items) where item = [text_lines, children_lines]
        base = indent_of(lines[0])
        m = LIST_RE.match(lines[0])
        ordered = not m.group(2) in "-*+"
        items = []
        for l in lines:
            mm = LIST_RE.match(l)
            if mm and indent_of(l) <= base:
                items.append([[mm.group(3)], []])
            elif items:
                if mm or indent_of(l) > base + 1 and items[-1][1]:
                    items[-1][1].append(l)
                elif mm is None and not items[-1][1]:
                    items[-1][0].append(l.strip())
                else:
                    items[-1][1].append(l)
        tag = "ol" if ordered else "ul"
        start = ""
        if ordered:
            num = int(re.match(r"\d+", m.group(2)).group(0))
            if num != 1: start = f' start="{num}"'
        parts = []
        for text, children in items:
            inner = self.inline(" ".join(text))
            if children:
                inner += self.listblock(children) if LIST_RE.match(children[0]) else self.blocks(children)
            parts.append(f"<li>{inner}</li>")
        return f"<{tag}{start}>{''.join(parts)}</{tag}>"

# ------------------------------------------------------------------ site

class Page:
    def __init__(self, src, rel, meta, body):
        self.src, self.rel, self.meta, self.body = src, rel, meta, body
        parts = list(rel.parts)
        self.section_dir = parts[0] if len(parts) > 1 else None
        stem = rel.stem
        if self.section_dir is None:
            self.url = "/" if stem == "index" else f"/{stem}/"
        else:
            sec = strip_prefix(self.section_dir)
            self.url = f"/{sec}/" if stem == "index" else f"/{sec}/{stem}/"
        m = re.search(r"^#\s+(.+)$", body, re.M)
        self.title = meta.get("title") or (m.group(1).strip() if m else stem)
        try:
            self.order = float(meta.get("order", 50))
        except ValueError:
            self.order = 50
        self.is_index = stem == "index"

    @property
    def out_path(self):
        return WEBROOT / self.url.strip("/") / "index.html" if self.url != "/" else WEBROOT / "index.html"


def collect(src):
    pages = {}
    for p in sorted(src.rglob("*.md")):
        rel = p.relative_to(src)
        if any(part.startswith("_") or part.startswith(".") for part in rel.parts):
            continue
        meta, body = read_page(p)
        pages[rel.as_posix()] = Page(p, rel, meta, body)
    return pages


def build_nav(pages):
    sections = {}
    top = []
    for key, pg in pages.items():
        if pg.section_dir is None:
            top.append(pg)
        else:
            sections.setdefault(pg.section_dir, []).append(pg)
    nav = []
    for d in sorted(sections):
        items = sections[d]
        index = next((p for p in items if p.is_index), None)
        children = sorted((p for p in items if not p.is_index), key=lambda p: (p.order, p.title.lower()))
        title = index.title if index else strip_prefix(d).replace("-", " ").title()
        nav.append({"dir": d, "title": title, "index": index, "children": children})
    return top, nav


def render_nav(top, nav, current):
    out = ['<nav class="toc" aria-label="Rules">', '<ul class="toc-top">']
    home = next((p for p in top if p.url == "/"), None)
    if home:
        cls = ' class="current"' if current is home else ""
        out.append(f'<li><a href="/"{cls}>Home</a></li>')
    out.append("</ul>")
    for sec in nav:
        is_open = current is not None and current.section_dir == sec["dir"]
        idx = sec["index"]
        label = html.escape(sec["title"])
        if idx:
            cls = ' class="current"' if current is idx else ""
            label = f'<a href="{idx.url}"{cls}>{label}</a>'
        out.append(f'<details class="toc-section"{" open" if is_open else ""}><summary>{label}</summary><ul>')
        for ch in sec["children"]:
            cls = ' class="current" aria-current="page"' if current is ch else ""
            out.append(f'<li><a href="{ch.url}"{cls}>{html.escape(ch.title)}</a></li>')
        out.append("</ul></details>")
    extras = [p for p in top if p.url != "/"]
    if extras:
        out.append('<ul class="toc-top toc-bottom">')
        for p in sorted(extras, key=lambda p: (p.order, p.title)):
            cls = ' class="current"' if current is p else ""
            out.append(f'<li><a href="{p.url}"{cls}>{html.escape(p.title)}</a></li>')
        out.append("</ul>")
    out.append("</nav>")
    return "\n".join(out)


def reading_order(top, nav):
    seq = [p for p in top if p.url == "/"]
    for sec in nav:
        if sec["index"]: seq.append(sec["index"])
        seq.extend(sec["children"])
    seq.extend(sorted((p for p in top if p.url != "/"), key=lambda p: (p.order, p.title)))
    return seq


def make_resolver(page, pages, src_root):
    def resolve(url):
        if re.match(r"^(https?:|mailto:|#)", url):
            return url, True
        path, _, frag = url.partition("#")
        if not path.endswith(".md"):
            return url, True
        target = os.path.normpath(os.path.join(os.path.dirname(page.rel.as_posix()), path)).replace("\\", "/")
        tp = pages.get(target)
        if tp is None:
            return url, False
        return tp.url + (f"#{frag}" if frag else ""), True
    return resolve


def make_image_resolver(page, images):
    by_rel, by_name = images
    def resolve(url):
        if re.match(r"^(https?:|data:|/)", url):
            return url, True
        u = unquote(url)
        here = os.path.normpath(os.path.join(os.path.dirname(page.rel.as_posix()), u)).replace("\\", "/")
        for cand in (here, os.path.normpath(u).replace("\\", "/")):
            if cand in by_rel:
                return by_rel[cand], True
        hit = by_name.get(Path(u).name.lower())
        return (hit, True) if hit else (url, False)
    return resolve


def collect_images(src):
    by_rel, by_name = {}, {}
    for p in sorted(src.rglob("*")):
        rel = p.relative_to(src)
        if not p.is_file() or p.suffix.lower() not in IMAGE_EXTS:
            continue
        if any(part.startswith(("_", ".")) for part in rel.parts):
            continue
        r = rel.as_posix()
        url = "/images/" + quote(r[len("images/"):] if r.startswith("images/") else r)
        by_rel[r] = url
        by_name.setdefault(p.name.lower(), url)
    return by_rel, by_name


def plain_text(body):
    t = re.sub(r"```.*?```", " ", body, flags=re.S)
    t = re.sub(r"!\[\[[^\]]*\]\]|!\[[^\]]*\]\([^)]*\)", " ", t)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"[#>*_`|\-]+", " ", t)
    t = re.sub(r"\[!\w+\]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def build(src):
    pages = collect(src)
    if not pages:
        sys.exit(f"No Markdown pages found in {src}")
    top, nav = build_nav(pages)
    order = reading_order(top, nav)
    template = (TOOLS / "template.html").read_text(encoding="utf-8")

    if WEBROOT.exists():
        for child in WEBROOT.iterdir():
            if child.name in ("index.html",) or child.is_dir():
                shutil.rmtree(child) if child.is_dir() else child.unlink()
    WEBROOT.mkdir(exist_ok=True)
    shutil.copytree(TOOLS / "static", WEBROOT / "assets", dirs_exist_ok=True)
    images = collect_images(src)
    for r in images[0]:
        dest = WEBROOT / "images" / (r[len("images/"):] if r.startswith("images/") else r)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src / r, dest)

    search = []
    dead = []
    for pg in pages.values():
        resolver = make_resolver(pg, pages, src)
        def tracking(url, _r=resolver, _pg=pg):
            href, ok = _r(url)
            if not ok: dead.append((_pg.rel.as_posix(), url))
            return href, ok
        img_resolver = make_image_resolver(pg, images)
        def img_tracking(url, _r=img_resolver, _pg=pg):
            src_url, ok = _r(url)
            if not ok: dead.append((_pg.rel.as_posix(), url))
            return src_url, ok
        md = Markdown(Inline(tracking, img_tracking))
        body_html = md.convert(pg.body)
        if not re.search(r"^#\s", pg.body, re.M):
            body_html = f"<h1>{html.escape(pg.title)}</h1>\n" + body_html
        i = order.index(pg) if pg in order else -1
        prev_pg = order[i-1] if i > 0 else None
        next_pg = order[i+1] if 0 <= i < len(order) - 1 else None
        pn = []
        if prev_pg: pn.append(f'<a class="prev" href="{prev_pg.url}"><span>Previous</span>{html.escape(prev_pg.title)}</a>')
        else: pn.append("<span></span>")
        if next_pg: pn.append(f'<a class="next" href="{next_pg.url}"><span>Next</span>{html.escape(next_pg.title)}</a>')
        section_title = ""
        if pg.section_dir:
            sec = next(s for s in nav if s["dir"] == pg.section_dir)
            if not pg.is_index:
                link = sec["index"].url if sec["index"] else "#"
                section_title = f'<p class="crumb"><a href="{link}">{html.escape(sec["title"])}</a></p>'
        title = SITE_NAME if pg.url == "/" else f"{pg.title} — {SITE_NAME}"
        draft = '<p class="draft-banner">Draft rules — subject to change.</p>' if pg.meta.get("status") == "draft" else ""
        out = (template
               .replace("{{title}}", html.escape(title))
               .replace("{{nav}}", render_nav(top, nav, pg))
               .replace("{{hero}}", HERO if pg.url == "/" else "")
               .replace("{{crumb}}", section_title)
               .replace("{{draft}}", draft)
               .replace("{{content}}", body_html)
               .replace("{{prevnext}}", "".join(pn)))
        pg.out_path.parent.mkdir(parents=True, exist_ok=True)
        pg.out_path.write_text(out, encoding="utf-8")
        search.append({"t": pg.title, "u": pg.url,
                       "s": (next(s for s in nav if s["dir"] == pg.section_dir)["title"] if pg.section_dir else ""),
                       "x": plain_text(pg.body)[:6000]})

    (WEBROOT / "assets" / "search.json").write_text(json.dumps(search, ensure_ascii=False), encoding="utf-8")
    print(f"Built {len(pages)} pages and {len(images[0])} images into {WEBROOT}")
    if dead:
        print(f"{len(dead)} links point at unpublished pages or missing images (shown as plain text):")
        for f, u in dead:
            print(f"  {f}: {u}")


def sync_from(vault):
    vault = Path(os.path.expanduser(vault)).resolve()
    if not vault.is_dir():
        sys.exit(f"Not a folder: {vault}")
    if CONTENT.exists():
        shutil.rmtree(CONTENT)
    def ignore(d, names):
        return [n for n in names if n.startswith(("_", ".")) or
                (not n.lower().endswith((".md",) + IMAGE_EXTS) and not (Path(d) / n).is_dir())]
    shutil.copytree(vault, CONTENT, ignore=ignore)
    print(f"Copied rules from {vault} into {CONTENT}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--src", help="Obsidian vault to copy into ./content before building")
    a = ap.parse_args()
    if a.src:
        sync_from(a.src)
    build(CONTENT)
