"""隐藏测试：python3 check.py <解法文件.py>，失败会抛 AssertionError。"""
import importlib.util
import random
import string
import sys

spec = importlib.util.spec_from_file_location("sol", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
s = mod.Solution()

ALNUM = set(string.ascii_letters + string.digits)


def ref(text):
    """参考实现：只认 ASCII 的字母数字，过滤后和反转比较。"""
    cleaned = [c.lower() for c in text if c in ALNUM]
    return cleaned == cleaned[::-1]


cases = {
    "A man, a plan, a canal: Panama": True, "race a car": False, " ": True,
    "": True, ".,": True, "0P": False, "a": True, "ab": False, "aA": True,
    "Race car!": True, "No 'x' in Nixon": True, "!!!a!!!": True,
    "a.": True, ".a": True, "a.b": False, "1b1": True, "12321": True,
    "123 21": True, "1 2 3 4": False, ",,,,a,,,,b": False, "Aa,aA": True,
}
for text, want in cases.items():
    got = s.isPalindrome(text)
    assert got is want, (text, got, want)

rnd = random.Random(6)
printable = [chr(c) for c in range(32, 127)]
for _ in range(500):
    n = rnd.randint(0, 20)
    text = "".join(rnd.choice("aAbB01 ,.:!'") for _ in range(n))
    assert s.isPalindrome(text) == ref(text), repr(text)
for _ in range(300):
    n = rnd.randint(0, 20)
    text = "".join(rnd.choice(printable) for _ in range(n))
    assert s.isPalindrome(text) == ref(text), repr(text)
for _ in range(300):
    # 先造一个真正的回文，再随机改大小写、随机插入符号
    half = "".join(rnd.choice("abcXYZ019") for _ in range(rnd.randint(0, 8)))
    mid = rnd.choice(["", rnd.choice("pQ7")])
    core = half + mid + half[::-1]
    out = []
    for c in core:
        while rnd.random() < 0.3:
            out.append(rnd.choice(" ,.:;!?'-"))
        out.append(c.upper() if rnd.random() < 0.5 else c.lower())
    text = "".join(out)
    assert s.isPalindrome(text) is True, repr(text)

big = "ab" * 50000
assert s.isPalindrome(big + big[::-1]) is True
assert s.isPalindrome(big + "c" + big) is False

print("OK")
