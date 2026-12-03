#!/usr/bin/env python3
"""测试脚本：确认网页上展示的每一段代码都能跑、输出和注释里写的一致、并通过隐藏测试。

用法：
    python3 _src/run_tests.py                 # 测全部题目
    python3 _src/run_tests.py 01-two-sum 08   # 只测名字里包含这些字样的目录

每个题目目录里：
- name.py / name.java   网页展示的代码（可直接运行的完整程序，Java 里含 public class Main）
- 代码里每个带「# 输出: xxx」（Python）或「// 输出: xxx」（Java）注释的行，
  按顺序对应程序的一行标准输出，必须完全一致
- check.py：python3 check.py name.py  对 name.py 里的解法跑更多测试，失败就抛异常
- Check.java：和 name.java（改名为 Main.java）一起编译，java Check 跑更多测试
- 展示的代码每行不超过 80 个显示宽度（汉字算 2）
"""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata

SRC = pathlib.Path(__file__).resolve().parent
EXPECT_RE = {
    "py": re.compile(r"#\s*输出[:：]\s?(.*?)\s*$"),
    "java": re.compile(r"//\s*输出[:：]\s?(.*?)\s*$"),
}
failures = []
passed = 0
MAX_W = 80  # 网页代码块一行最多 80 个显示宽度（一个汉字算 2），太长在网页上要横向滚动


def width(s):
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in s)


def check_width(pdir, f):
    for no, line in enumerate(f.read_text("utf-8").splitlines(), 1):
        w = width(line.replace("\t", "    "))
        if w > MAX_W:
            failures.append(f"{pdir.name}/{f.name} 第 {no} 行太长（{w} > {MAX_W}，汉字算 2），"
                            f"请把注释挪到上一行或拆行：{line.strip()[:40]}…")


def expected_lines(path, kind):
    out = []
    for line in path.read_text("utf-8").splitlines():
        m = EXPECT_RE[kind].search(line)
        if m:
            out.append(m.group(1))
    return out


def compare(label, path, kind, stdout):
    exp = expected_lines(path, kind)
    got = [l.rstrip() for l in stdout.rstrip("\n").splitlines()] if stdout.strip() else []
    if not exp:
        failures.append(f"{label}: 代码里没有任何「输出:」注释，无法核对示例输出")
        return False
    if exp != got:
        failures.append(f"{label}: 示例输出和注释不一致\n    注释期望: {exp}\n    实际输出: {got}")
        return False
    return True


def run(cmd, cwd=None, timeout=30):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout,
                          stdin=subprocess.DEVNULL)


def test_python(pdir, f):
    global passed
    label = f"{pdir.name}/{f.name}"
    r = run([sys.executable, str(f)], cwd=pdir)
    if r.returncode != 0:
        failures.append(f"{label}: 运行出错\n{r.stderr[-1500:]}")
        return
    if not compare(label, f, "py", r.stdout):
        return
    check = pdir / "check.py"
    if check.exists():
        r = run([sys.executable, str(check), str(f)], cwd=pdir, timeout=120)
        if r.returncode != 0:
            failures.append(f"{label}: check.py 失败\n{(r.stdout + r.stderr)[-1500:]}")
            return
    else:
        failures.append(f"{pdir.name}: 缺少 check.py")
        return
    passed += 1


def test_java(pdir, f):
    global passed
    label = f"{pdir.name}/{f.name}"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        shutil.copy(f, tmp / "Main.java")
        check = pdir / "Check.java"
        if check.exists():
            shutil.copy(check, tmp / "Check.java")
        srcs = [str(p) for p in tmp.glob("*.java")]
        r = run(["javac", "-encoding", "UTF-8", "-d", str(tmp / "out"), *srcs], cwd=tmp, timeout=120)
        if r.returncode != 0:
            failures.append(f"{label}: 编译失败\n{r.stderr[-1500:]}")
            return
        r = run(["java", "-ea", "-cp", str(tmp / "out"), "Main"], cwd=tmp)
        if r.returncode != 0:
            failures.append(f"{label}: 运行出错\n{r.stderr[-1500:]}")
            return
        if not compare(label, f, "java", r.stdout):
            return
        if not check.exists():
            failures.append(f"{pdir.name}: 缺少 Check.java")
            return
        r = run(["java", "-ea", "-cp", str(tmp / "out"), "Check"], cwd=tmp, timeout=120)
        if r.returncode != 0:
            failures.append(f"{label}: Check.java 失败\n{(r.stdout + r.stderr)[-1500:]}")
            return
    passed += 1


def test_dir(pdir, need_checks=True):
    global passed
    pys = sorted(p for p in pdir.glob("*.py") if p.name != "check.py")
    javas = sorted(p for p in pdir.glob("*.java") if p.name != "Check.java")
    names_py = {p.stem for p in pys}
    names_java = {p.stem for p in javas}
    for n in sorted(names_py ^ names_java):
        failures.append(f"{pdir.name}: {n} 只有一种语言（Python 和 Java 需要成对出现）")
    content = pdir / "content.html"
    if content.exists():
        used = set(re.findall(r"<!--\s*CODE:([\w-]+)", content.read_text("utf-8")))
        for n in sorted(used - (names_py & names_java)):
            failures.append(f"{pdir.name}: content.html 引用了 CODE:{n}，但缺少 {n}.py 或 {n}.java")
    for f in pys + javas:
        check_width(pdir, f)
    if not need_checks:
        # 速查页里读标准输入的 ACM 模式示例不自动运行（只检查行宽）
        pys = [p for p in pys if not p.stem.startswith("acm")]
        javas = [p for p in javas if not p.stem.startswith("acm")]
    for f in pys:
        if need_checks:
            test_python(pdir, f)
        else:
            r = run([sys.executable, str(f)], cwd=pdir)
            if r.returncode == 0 and compare(f"{pdir.name}/{f.name}", f, "py", r.stdout):
                passed += 1
            elif r.returncode != 0:
                failures.append(f"{pdir.name}/{f.name}: 运行出错\n{r.stderr[-1500:]}")
    for f in javas:
        if need_checks:
            test_java(pdir, f)
        else:
            with tempfile.TemporaryDirectory() as tmp:
                tmp = pathlib.Path(tmp)
                shutil.copy(f, tmp / "Main.java")
                r = run(["javac", "-encoding", "UTF-8", "-d", str(tmp), str(tmp / "Main.java")], timeout=120)
                if r.returncode != 0:
                    failures.append(f"{pdir.name}/{f.name}: 编译失败\n{r.stderr[-1500:]}")
                    continue
                r = run(["java", "-cp", str(tmp), "Main"], cwd=tmp)
                if r.returncode == 0 and compare(f"{pdir.name}/{f.name}", f, "java", r.stdout):
                    passed += 1
                elif r.returncode != 0:
                    failures.append(f"{pdir.name}/{f.name}: 运行出错\n{r.stderr[-1500:]}")


def main():
    filters = sys.argv[1:]
    dirs = sorted(d for d in (SRC / "problems").iterdir() if d.is_dir())
    if filters:
        dirs = [d for d in dirs if any(f in d.name for f in filters)]
    for d in dirs:
        test_dir(d)
    basics = SRC / "pages" / "basics"
    if basics.is_dir() and (not filters or "basics" in filters):
        test_dir(basics, need_checks=False)
    print(f"通过 {passed} 段代码")
    if failures:
        print(f"\n失败 {len(failures)} 处：")
        for f in failures:
            print(" -", f)
        sys.exit(1)
    print("全部通过 ✓")


if __name__ == "__main__":
    main()
