"""隐藏测试：python3 check.py <解法文件.py>，失败会抛 AssertionError。"""
import importlib.util
import random
import sys

spec = importlib.util.spec_from_file_location("sol", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
s = mod.Solution()

PAIRS = {")": "(", "]": "[", "}": "{"}


def ref(text):
    """参考实现：最朴素的栈写法（不依赖被测文件）。"""
    st = []
    for ch in text:
        if ch in "([{":
            st.append(ch)
        elif not st or st.pop() != PAIRS[ch]:
            return False
    return not st


def gen_valid(rnd, pairs_left):
    """随机生成一个有效的括号串：拼接或嵌套。"""
    if pairs_left == 0:
        return ""
    open_ch, close_ch = rnd.choice(["()", "[]", "{}"])
    inner = rnd.randint(0, pairs_left - 1)
    return (open_ch + gen_valid(rnd, inner) + close_ch
            + gen_valid(rnd, pairs_left - 1 - inner))


cases = {
    "()": True, "()[]{}": True, "{[]}": True, "{[()]}": True, "([]{})": True,
    "(]": False, "([)]": False, ")(": False, "((": False, "]": False, "(": False,
    "){": False, "(()": False, "())": False, "[({})](": False, "}{": False,
    "((((((((((": False, "()" * 50: True, "(" * 50 + ")" * 50: True,
    "([{" * 20 + "}])" * 20: True, "([{" * 20 + ")]}" * 20: False,
}
for text, want in cases.items():
    got = s.isValid(text)
    assert got is want, (text, got, want)

rnd = random.Random(5)
for _ in range(400):
    n = rnd.randint(1, 16)
    text = "".join(rnd.choice("()[]{}") for _ in range(n))
    assert s.isValid(text) == ref(text), text
for _ in range(300):
    text = gen_valid(rnd, rnd.randint(1, 12))
    assert s.isValid(text) is True, text
    # 随机改坏一个字符 / 删掉一个字符，再和参考实现对比
    pos = rnd.randrange(len(text))
    broken = text[:pos] + rnd.choice("()[]{}") + text[pos + 1:]
    assert s.isValid(broken) == ref(broken), broken
    shorter = text[:pos] + text[pos + 1:]
    assert s.isValid(shorter) is False, shorter

# 长字符串：确认不会太慢
big = gen_valid(random.Random(9), 2000)
assert s.isValid(big) is True
assert s.isValid(big + "(") is False

print("OK")
