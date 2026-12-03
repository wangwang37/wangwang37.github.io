#!/usr/bin/env python3
"""构建脚本：把 _src 里的 Markdown 笔记转成静态网页，输出到上一级目录（agent/）。

只用 Python 标准库。用法：python3 _src/build.py

约定：
- _src/pages.json      笔记列表（顺序即目录顺序）：slug、标题、一句话介绍
- _src/index.md        栏目首页正文；<!--PAGE_LIST--> 处插入笔记卡片
- _src/<slug>.md       每篇笔记的正文，从 ## 开始写（页面大标题由 pages.json 生成）
- 样式沿用手撕代码栏目的 ../coding-interview/assets/style.css，
  本栏目只在 assets/notes.css 里补 Markdown 需要的几样；全站导航栏的样式在 ../assets/site.css

支持的 Markdown（够用就行，不是完整实现）：
- ## / ### / #### 标题，末尾可写 {#id} 指定锚点；每个 ## 自动成为一个 <section>，并进本页目录
- 段落、**粗体**、`行内代码`、[链接](地址)、==高亮==
- 无序列表 - / 有序列表 1.，用缩进表示嵌套（每一项写在一行里）
- 表格（| 分隔，第二行是 |---|，:---: 和 ---: 表示居中、右对齐）
- ``` 代码块：```python 标题；```text 画成示意图
- > 引用；> [!tip] 标题 是提示框（key / tip / warn / analogy / ok / bad，和手撕代码栏目一样）
- --- 分隔线；以 < 开头的整段原样输出（HTML）

构建时会检查：站内链接指向的文件和 #锚点 都存在、同一页里锚点不重复，有问题就报错退出。
"""
import hashlib
import html
import json
import pathlib
import re
import sys

SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
ROOT = OUT.parent
PAGES = json.loads((SRC / "pages.json").read_text("utf-8"))
SITE_TITLE = "AI Agent 学习笔记"
CDN = "https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0"
THEME_CSS = ROOT / "coding-interview" / "assets" / "style.css"
SITE_CSS = ROOT / "assets" / "site.css"
# 全站导航栏的栏目，和站点首页、coding-interview/_src/build.py 里的保持一致
SITE_SECTIONS = (("home", "首页", "index.html"),
                 ("coding", "手撕代码", "coding-interview/index.html"),
                 ("agent", "Agent 学习笔记", "agent/index.html"))
CALLOUT_TYPES = {"key", "tip", "warn", "analogy", "ok", "bad"}
LANG_NAMES = {"python": "Python", "json": "JSON", "bash": "Bash", "sql": "SQL", "java": "Java"}

HEADING_RE = re.compile(r"^(#{2,4})\s+(.*?)(?:\s*\{#([\w-]+)\})?\s*$")
LIST_RE = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")
FENCE_RE = re.compile(r"^```\s*([\w-]*)\s*(.*?)\s*$")
CALLOUT_RE = re.compile(r"^\[!(\w+)\]\s*(.*)$")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")
CJK_RE = re.compile(r"[　-鿿＀-￯]")


# ---------------------------------------------------------------- 行内格式

def inline(text):
    """行内格式：先把 `代码` 换成占位符保护起来，再转义，再处理链接、粗体、高亮。"""
    codes = []

    def keep_code(m):
        codes.append(f"<code>{html.escape(m.group(1), quote=False)}</code>")
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep_code, text)
    text = html.escape(text, quote=False)

    def link(m):
        label, href = m.group(1), m.group(2).replace('"', "%22")
        ext = ' target="_blank" rel="noopener"' if re.match(r"https?://", href) else ""
        return f'<a href="{href}"{ext}>{label}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"==(.+?)==", r"<mark>\1</mark>", text)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], text)


def join_lines(lines):
    """把一段里的几行拼起来：中文和中文之间不加空格，其他情况加一个空格。"""
    out = ""
    for ln in (l.strip() for l in lines):
        if out and not (CJK_RE.match(out[-1]) and CJK_RE.match(ln[0])):
            out += " "
        out += ln
    return out


def strip_tags(s):
    return re.sub(r"<.*?>", "", s)


# ---------------------------------------------------------------- 块级格式

class Doc:
    """一篇 Markdown 转成的 HTML，以及本页的 ## 目录。"""

    def __init__(self):
        self.toc = []        # [(id, 标题纯文本)]
        self.ids = []        # 本页所有标题的 id
        self.auto = 0


def indent_of(line):
    return len(line) - len(line.lstrip(" "))


def starts_block(line):
    s = line.strip()
    return (s.startswith("```") or HEADING_RE.match(line) or s.startswith(">")
            or s.startswith("|") or LIST_RE.match(line) or s in ("---", "***"))


def render_code(lang, title, body):
    code = html.escape("\n".join(body))
    if lang in ("text", "diagram", ""):
        return f'<pre class="diagram">{code}</pre>'
    label = title or LANG_NAMES.get(lang, lang)
    return (f'<div class="code-group">\n<div class="code-bar"><span class="lang">{html.escape(label)}</span>'
            f'<span class="spacer"></span><button type="button" class="copy">复制</button></div>\n'
            f'<div class="code-body"><pre class="code"><code class="language-{lang}">{code}</code></pre></div>\n</div>')


def split_row(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    cells = re.split(r"(?<!\\)\|", s)
    return [c.strip().replace("\\|", "|") for c in cells]


def render_table(rows):
    head, sep, body = split_row(rows[0]), split_row(rows[1]), [split_row(r) for r in rows[2:]]
    aligns = []
    for c in sep:
        c = c.strip()
        aligns.append(' class="c"' if c.startswith(":") and c.endswith(":") else
                      ' class="r"' if c.endswith(":") else "")
    out = ['<div class="table-wrap"><table>', "<thead><tr>"]
    out += [f"<th{aligns[i] if i < len(aligns) else ''}>{inline(c)}</th>" for i, c in enumerate(head)]
    out.append("</tr></thead><tbody>")
    for r in body:
        out.append("<tr>" + "".join(
            f"<td{aligns[i] if i < len(aligns) else ''}>{inline(c)}</td>" for i, c in enumerate(r)) + "</tr>")
    out.append("</tbody></table></div>")
    return "\n".join(out)


def render_list(lines):
    """lines：一个列表的所有行（中间没有空行）。按缩进递归处理嵌套。"""
    base = indent_of(lines[0])
    first = LIST_RE.match(lines[0])
    ordered = first.group(2)[0].isdigit()
    items = []
    for ln in lines:
        m = LIST_RE.match(ln)
        if m and indent_of(ln) <= base:
            items.append([m.group(3), []])
        elif items:
            items[-1][1].append(ln)
    parts = []
    for text, children in items:
        text_lines = [text]
        nested = []
        for c in children:
            if nested or (LIST_RE.match(c) and indent_of(c) > base):
                nested.append(c)
            else:
                text_lines.append(c)     # 同一项的续行
        inner = inline(join_lines(text_lines))
        if nested:
            inner += "\n" + render_list(nested)
        parts.append(f"<li>{inner}</li>")
    tag = "ol" if ordered else "ul"
    start = ""
    if ordered and first.group(2) != "1.":
        start = f' start="{first.group(2)[:-1]}"'
    return f"<{tag}{start}>\n" + "\n".join(parts) + f"\n</{tag}>"


def render_blocks(lines, doc, top=False):
    out = []
    in_section = False
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1
            continue
        # 代码块
        m = FENCE_RE.match(s)
        if m:
            lang, title = m.group(1).lower(), m.group(2)
            body = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                body.append(lines[i])
                i += 1
            i += 1
            out.append(render_code(lang, title, body))
            continue
        # 标题
        m = HEADING_RE.match(line)
        if m:
            level = len(m.group(1))
            title_html = inline(m.group(2))
            hid = m.group(3)
            if not hid:
                doc.auto += 1
                hid = f"s{doc.auto}"
            doc.ids.append(hid)
            if level == 2 and top:
                if in_section:
                    out.append("</section>")
                out.append("<section>")
                in_section = True
                doc.toc.append((hid, strip_tags(title_html)))
            out.append(f'<h{level} id="{hid}">{title_html}</h{level}>')
            i += 1
            continue
        # 分隔线
        if s in ("---", "***"):
            out.append("<hr>")
            i += 1
            continue
        # 引用 / 提示框
        if s.startswith(">"):
            body = []
            while i < n and lines[i].strip().startswith(">"):
                body.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            cm = CALLOUT_RE.match(body[0].strip()) if body else None
            if cm and cm.group(1).lower() in CALLOUT_TYPES:
                kind, title = cm.group(1).lower(), cm.group(2)
                inner = render_blocks(body[1:], doc)
                head = f'<div class="callout-title">{inline(title)}</div>\n' if title else ""
                out.append(f'<div class="callout {kind}">\n{head}{inner}\n</div>')
            else:
                out.append(f"<blockquote>\n{render_blocks(body, doc)}\n</blockquote>")
            continue
        # 表格
        if s.startswith("|") and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1]):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i])
                i += 1
            out.append(render_table(rows))
            continue
        # 列表
        if LIST_RE.match(line):
            block = []
            while i < n and lines[i].strip() and (LIST_RE.match(lines[i]) or indent_of(lines[i]) > indent_of(line)):
                block.append(lines[i])
                i += 1
            out.append(render_list(block))
            continue
        # 原样输出的 HTML
        if s.startswith("<"):
            block = []
            while i < n and lines[i].strip():
                block.append(lines[i])
                i += 1
            out.append("\n".join(block))
            continue
        # 段落
        para = []
        while i < n and lines[i].strip() and not (para and starts_block(lines[i])):
            para.append(lines[i])
            i += 1
        out.append(f"<p>{inline(join_lines(para))}</p>")
    if in_section:
        out.append("</section>")
    return "\n".join(out)


def markdown(text):
    doc = Doc()
    body = render_blocks(text.splitlines(), doc, top=True)
    return body, doc


# ---------------------------------------------------------------- 页面框架

def asset_version():
    h = hashlib.sha1()
    for f in (THEME_CSS, SITE_CSS, OUT / "assets" / "notes.css", OUT / "assets" / "notes.js"):
        h.update(f.read_bytes())
    return h.hexdigest()[:8]


def site_nav():
    """全站导航栏（首页 / 手撕代码 / Agent 学习笔记），本栏目高亮。"""
    active = ' class="active" aria-current="true"'
    links = "".join(
        f'<a href="../{href}"{active if key == "agent" else ""}>{label}</a>'
        for key, label, href in SITE_SECTIONS
    )
    return f'<nav class="sitenav" aria-label="全站导航">\n  {links}\n</nav>'


def sidebar(active, toc):
    home_cls = ' class="active"' if active == "index" else ""
    parts = ['<div class="nav-top">',
             f'<a href="index.html"{home_cls}>栏目首页</a>',
             '<a href="index.html#interview">面经题索引</a>',
             "</div>",
             '<div class="nav-group"><div class="nav-group-title">笔记</div>']
    for no, p in enumerate(PAGES, 1):
        cls = ' class="active"' if p["slug"] == active else ""
        parts.append(f'<a href="{p["slug"]}.html"{cls}><span class="num">{no:02d}</span>'
                     f'<span class="t">{p["title"]}</span></a>')
        if p["slug"] == active and toc:
            parts.append('<div class="sub-toc">' + "".join(
                f'<a href="#{hid}">{html.escape(t, quote=False)}</a>' for hid, t in toc) + "</div>")
    parts.append("</div>")
    return "\n".join(parts)


def page(title, desc, active, body, toc, ver):
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="stylesheet" href="{CDN}/styles/github.min.css" media="not all and (prefers-color-scheme: dark)">
<link rel="stylesheet" href="{CDN}/styles/github-dark.min.css" media="(prefers-color-scheme: dark)">
<link rel="stylesheet" href="../coding-interview/assets/style.css?v={ver}">
<link rel="stylesheet" href="../assets/site.css?v={ver}">
<link rel="stylesheet" href="assets/notes.css?v={ver}">
</head>
<body>
{site_nav()}
<header class="topbar">
  <button class="nav-toggle" type="button" aria-label="打开目录">☰</button>
  <a class="brand" href="index.html"><span class="full">{SITE_TITLE}</span><span class="short">Agent 笔记</span></a>
</header>
<div class="layout">
  <nav class="sidebar" aria-label="笔记目录">
{sidebar(active, toc)}
  </nav>
  <main id="main">
{body}
  </main>
</div>
<div class="scrim"></div>
<script src="{CDN}/highlight.min.js"></script>
<script src="assets/notes.js?v={ver}"></script>
</body>
</html>
"""


def page_list():
    cards = []
    for no, p in enumerate(PAGES, 1):
        cards.append(f'<div class="card"><h4><a href="{p["slug"]}.html">{no:02d} · {html.escape(p["full"])}</a></h4>'
                     f'<p>{inline(p["summary"])}</p></div>')
    return '<div class="cards">\n' + "\n".join(cards) + "\n</div>"


def render_note(no, p, ver):
    body, doc = markdown((SRC / f'{p["slug"]}.md').read_text("utf-8"))
    toc = "".join(f'<a href="#{hid}">{html.escape(t, quote=False)}</a>' for hid, t in doc.toc)
    prev_p = PAGES[no - 2] if no > 1 else None
    next_p = PAGES[no] if no < len(PAGES) else None
    prev_html = (f'<a class="pn prev" href="{prev_p["slug"]}.html"><small>上一篇</small>{prev_p["title"]}</a>'
                 if prev_p else '<a class="pn prev" href="index.html"><small>回到</small>栏目首页</a>')
    next_html = (f'<a class="pn next" href="{next_p["slug"]}.html"><small>下一篇</small>{next_p["title"]}</a>'
                 if next_p else '<a class="pn next" href="index.html#interview"><small>回到</small>面经题索引</a>')
    article = f"""<article class="note">
<header class="p-head">
  <div class="p-kicker">笔记 {no:02d}</div>
  <h1>{html.escape(p["full"])}</h1>
  <p class="lead">{inline(p["lead"])}</p>
  <nav class="p-toc" aria-label="本页小节">{toc}</nav>
</header>
{body}
<footer class="p-foot">
  <div class="prev-next">{prev_html}{next_html}</div>
</footer>
</article>"""
    title = f'{p["title"]} · {SITE_TITLE}'
    return page(title, p["summary"], p["slug"], article, doc.toc, ver), doc


# ---------------------------------------------------------------- 链接检查

def check_links(outputs):
    """outputs: {文件名: html}。检查站内链接的文件和锚点都存在，锚点不重复。"""
    errors = []
    id_cache = {}

    def ids_of(path):
        if path not in id_cache:
            text = outputs.get(path.name) if path.parent == OUT else None
            if text is None:
                text = path.read_text("utf-8") if path.exists() else None
            id_cache[path] = None if text is None else set(re.findall(r'\sid="([^"]+)"', text))
        return id_cache[path]

    for name, text in outputs.items():
        all_ids = re.findall(r'\sid="([^"]+)"', text)
        dups = sorted({i for i in all_ids if all_ids.count(i) > 1})
        if dups:
            errors.append(f"{name}: 锚点重复 {dups}")
        for href in re.findall(r'href="([^"]+)"', text):
            if re.match(r"(https?:|mailto:)", href):
                continue
            path_part, _, frag = href.partition("#")
            path_part = path_part.split("?")[0]
            target = (OUT / name).parent / path_part if path_part else OUT / name
            target = target.resolve()
            ids = ids_of(target)
            if ids is None:
                errors.append(f"{name}: 链接指向的文件不存在 {href}")
            elif frag and frag not in ids:
                errors.append(f"{name}: 锚点不存在 {href}")
    return errors


def main():
    ver = asset_version()
    outputs = {}
    for no, p in enumerate(PAGES, 1):
        outputs[f'{p["slug"]}.html'], _ = render_note(no, p, ver)
    index_md = (SRC / "index.md").read_text("utf-8")
    body, doc = markdown(index_md)
    body = body.replace("<!--PAGE_LIST-->", page_list())
    outputs["index.html"] = page(
        SITE_TITLE, "AI Agent 学习笔记：记忆系统、上下文工程、RAG 检索实验、上线合规，以及面经题索引。",
        "index", f'<article class="note">\n{body}\n</article>', doc.toc, ver)
    errors = check_links(outputs)
    if errors:
        for e in errors:
            print("错误:", e, file=sys.stderr)
        sys.exit(1)
    for name, text in outputs.items():
        (OUT / name).write_text(text, "utf-8")
    print(f"已生成 {len(outputs)} 个页面 → {OUT}")


if __name__ == "__main__":
    main()
