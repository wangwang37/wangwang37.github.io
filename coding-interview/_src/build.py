#!/usr/bin/env python3
"""构建脚本：把 _src 里的讲解片段 + 代码文件拼成静态网页，输出到上一级目录。

只用 Python 标准库。用法：python3 _src/build.py

约定：
- _src/problems.json            20 道题的元数据（顺序即页面顺序）
- _src/problems/<slug>/content.html   讲解正文片段（不含页头页尾）
- 片段里写 <!--CODE:name--> 或 <!--CODE:name|标题-->，
  会被替换成 name.py 和 name.java 组成的「Python / Java」切换代码块
- _src/pages/home.html、_src/pages/basics.html  首页和语法速查的正文片段
- 每页最上面是全站导航栏（site_nav），样式在站点根目录的 assets/site.css
"""
import hashlib
import html
import json
import pathlib
import re
import sys

SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
PROBLEMS = json.loads((SRC / "problems.json").read_text("utf-8"))
SITE_TITLE = "面试手撕代码 20 题"
CDN = "https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0"
# 全站导航栏的栏目，和站点首页、agent/_src/build.py 里的保持一致
SITE_SECTIONS = (("home", "首页", "index.html"),
                 ("coding", "手撕代码", "coding-interview/index.html"),
                 ("agent", "Agent 学习笔记", "agent/index.html"))
SITE_CSS = OUT.parent / "assets" / "site.css"  # 全站导航栏的样式

CODE_RE = re.compile(r"<!--\s*CODE:([\w-]+)(?:\|(.*?))?\s*-->")
H2_RE = re.compile(r'<h2 id="([^"]+)">(.*?)</h2>', re.S)

warnings = []


def asset_version():
    h = hashlib.sha1()
    for name in ("style.css", "app.js"):
        h.update((OUT / "assets" / name).read_bytes())
    h.update(SITE_CSS.read_bytes())
    return h.hexdigest()[:8]


def site_nav():
    """全站导航栏（首页 / 手撕代码 / Agent 学习笔记），本栏目高亮。"""
    active = ' class="active" aria-current="true"'
    links = "".join(
        f'<a href="../{href}"{active if key == "coding" else ""}>{label}</a>'
        for key, label, href in SITE_SECTIONS
    )
    return f'<nav class="sitenav" aria-label="全站导航">\n  {links}\n</nav>'


def diff_class(d):
    return "easy" if d == "简单" else "medium"


def nav_html(active):
    parts = ['<div class="nav-top">']
    for href, label, key in (("index.html", "首页 · 学习路线", "home"),
                             ("basics.html", "语法速查 · 先热身", "basics")):
        cls = ' class="active"' if active == key else ""
        parts.append(f'<a href="{href}"{cls}>{label}</a>')
    parts.append("</div>")
    group = None
    for p in PROBLEMS:
        if p["group"] != group:
            if group is not None:
                parts.append("</div>")
            group = p["group"]
            parts.append(f'<div class="nav-group"><div class="nav-group-title">{group}</div>')
        cls = "active" if active == p["id"] else ""
        parts.append(
            f'<a href="{p["slug"]}.html" class="{cls}" data-id="{p["id"]}">'
            f'<span class="num">{p["id"]:02d}</span>'
            f'<span class="t">{p["title"]}</span>'
            f'<span class="d {diff_class(p["difficulty"])}">{p["difficulty"][0]}</span></a>'
        )
    parts.append("</div>")
    return "\n".join(parts)


def page(title, desc, active, body, ver):
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="stylesheet" href="{CDN}/styles/github.min.css" media="not all and (prefers-color-scheme: dark)">
<link rel="stylesheet" href="{CDN}/styles/github-dark.min.css" media="(prefers-color-scheme: dark)">
<link rel="stylesheet" href="assets/style.css?v={ver}">
<link rel="stylesheet" href="../assets/site.css?v={ver}">
</head>
<body>
{site_nav()}
<header class="topbar">
  <button class="nav-toggle" type="button" aria-label="打开目录">☰</button>
  <a class="brand" href="index.html"><span class="full">{SITE_TITLE}</span><span class="short">手撕 20 题</span></a>
  <div class="topbar-right">
    <div class="lang-switch" role="group" aria-label="代码语言">
      <button type="button" data-lang="python">Python</button><button type="button" data-lang="java">Java</button>
    </div>
    <label class="practice-toggle" title="打开后代码会被遮住，先自己写，写完再点开对答案"><input type="checkbox" id="practice"> 练习模式</label>
  </div>
</header>
<div class="layout">
  <nav class="sidebar" aria-label="题目目录">
{nav_html(active)}
  </nav>
  <main id="main">
{body}
  </main>
</div>
<div class="scrim"></div>
<script src="{CDN}/highlight.min.js"></script>
<script src="assets/app.js?v={ver}"></script>
</body>
</html>
"""


def code_block(pdir, name, label):
    py = pdir / f"{name}.py"
    jv = pdir / f"{name}.java"
    langs = []
    if py.exists():
        langs.append(("python", "Python", py.read_text("utf-8").rstrip("\n")))
    else:
        warnings.append(f"{pdir.name}: 缺少 {py.name}")
    if jv.exists():
        langs.append(("java", "Java", jv.read_text("utf-8").rstrip("\n")))
    else:
        warnings.append(f"{pdir.name}: 缺少 {jv.name}")
    tabs = "".join(
        f'<button type="button" class="tab" data-lang="{k}">{lab}</button>' for k, lab, _ in langs
    )
    title = f'<span class="code-title">{html.escape(label)}</span>' if label else ""
    pres = "\n".join(
        f'<pre class="code" data-lang="{k}"><code class="language-{k}">{html.escape(src)}</code></pre>'
        for k, _, src in langs
    )
    return f"""<div class="code-group">
<div class="code-bar">{tabs}{title}<span class="spacer"></span><a class="run-hint" href="basics.html#run">怎么运行？</a><button type="button" class="copy">复制</button></div>
<div class="code-body">
{pres}
<button type="button" class="reveal">练习模式：先自己写一遍，写完点这里看答案</button>
</div>
</div>"""


def render_problem(p, ver):
    pdir = SRC / "problems" / p["slug"]
    content_file = pdir / "content.html"
    if content_file.exists():
        content = content_file.read_text("utf-8")
        content = CODE_RE.sub(lambda m: code_block(pdir, m.group(1), (m.group(2) or "").strip()), content)
    else:
        warnings.append(f"{p['slug']}: 还没有 content.html")
        content = '<div class="callout warn"><p>这道题还在编写中。</p></div>'

    idx = p["id"] - 1
    prev_p = PROBLEMS[idx - 1] if idx > 0 else None
    next_p = PROBLEMS[idx + 1] if idx + 1 < len(PROBLEMS) else None

    toc = "".join(
        f'<a href="#{hid}">{re.sub(r"<.*?>", "", text)}</a>' for hid, text in H2_RE.findall(content)
    )
    tags = "".join(f'<span class="tag">{t}</span>' for t in p["tags"])
    head = f"""<article class="problem">
<header class="p-head">
  <div class="p-kicker">第 {p["id"]} 题 · {p["group"]}</div>
  <h1>{p["title"]}</h1>
  <div class="p-meta">
    <span class="badge {diff_class(p["difficulty"])}">{p["difficulty"]}</span>{tags}
    <a class="lc-link" href="https://leetcode.cn/problems/{p["lcSlug"]}/" target="_blank" rel="noopener">LeetCode {p["lc"]} 去做题 ↗</a>
  </div>
  <nav class="p-toc" aria-label="本页小节">{toc}</nav>
</header>
"""
    prev_html = (
        f'<a class="pn prev" href="{prev_p["slug"]}.html"><small>上一题</small>{prev_p["id"]:02d} {prev_p["title"]}</a>'
        if prev_p else '<a class="pn prev" href="basics.html"><small>上一页</small>语法速查</a>'
    )
    next_html = (
        f'<a class="pn next" href="{next_p["slug"]}.html"><small>下一题</small>{next_p["id"]:02d} {next_p["title"]}</a>'
        if next_p else '<a class="pn next" href="index.html"><small>全部完成</small>回到首页复习</a>'
    )
    foot = f"""
<footer class="p-foot">
  <button type="button" class="master-btn" data-id="{p["id"]}">标记为「已掌握」</button>
  <div class="prev-next">{prev_html}{next_html}</div>
</footer>
</article>"""
    body = head + content + foot
    title = f"{p['id']:02d}. {p['title']} · {SITE_TITLE}"
    return page(title, f"{p['title']}（LeetCode {p['lc']}）：{p['summary']}", p["id"], body, ver)


def render_problem_table():
    rows = []
    group = None
    for p in PROBLEMS:
        if p["group"] != group:
            group = p["group"]
            rows.append(f'<tr class="grp"><td colspan="4">{group}</td></tr>')
        rows.append(
            f'<tr data-id="{p["id"]}"><td class="n">{p["id"]:02d}</td>'
            f'<td><a href="{p["slug"]}.html">{p["title"]}</a><div class="sum">{p["summary"]}</div></td>'
            f'<td><span class="badge {diff_class(p["difficulty"])}">{p["difficulty"]}</span></td>'
            f'<td class="tags">{"".join(f"<span class=tag>{t}</span>" for t in p["tags"])}</td></tr>'
        )
    return ('<table class="plist"><thead><tr><th>#</th><th>题目 · 一句话思路</th><th>难度</th><th>考点</th></tr></thead><tbody>'
            + "\n".join(rows) + "</tbody></table>")


def main():
    ver = asset_version()
    n_easy = sum(1 for p in PROBLEMS if p["difficulty"] == "简单")
    home = (SRC / "pages" / "home.html").read_text("utf-8")
    home = (home.replace("<!--PROBLEM_TABLE-->", render_problem_table())
                .replace("<!--N_EASY-->", str(n_easy))
                .replace("<!--N_MEDIUM-->", str(len(PROBLEMS) - n_easy)))
    (OUT / "index.html").write_text(
        page(SITE_TITLE, "20 道最常见的面试手撕代码题，Python + Java 双语，写给很久没写代码的人。", "home",
             home, ver), "utf-8")
    basics = (SRC / "pages" / "basics.html").read_text("utf-8")
    basics = CODE_RE.sub(lambda m: code_block(SRC / "pages" / "basics", m.group(1), (m.group(2) or "").strip()), basics)
    (OUT / "basics.html").write_text(
        page(f"语法速查 · {SITE_TITLE}", "Python 和 Java 刷题常用语法对照、复杂度入门、怎么运行代码。", "basics",
             basics, ver), "utf-8")
    for p in PROBLEMS:
        (OUT / f"{p['slug']}.html").write_text(render_problem(p, ver), "utf-8")
    for w in warnings:
        print("警告:", w, file=sys.stderr)
    print(f"已生成 {len(PROBLEMS) + 2} 个页面 → {OUT}")


if __name__ == "__main__":
    main()
