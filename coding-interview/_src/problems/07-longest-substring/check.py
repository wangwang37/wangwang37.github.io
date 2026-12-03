"""隐藏测试：python3 check.py <解法文件.py>，失败会抛 AssertionError。"""
import importlib.util
import random
import sys

spec = importlib.util.spec_from_file_location("sol", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
s = mod.Solution()


def ref(text):
    """参考实现：每个起点往右延伸，遇到重复就停（O(n²)，简单可靠）。"""
    best = 0
    for i in range(len(text)):
        seen = set()
        for j in range(i, len(text)):
            if text[j] in seen:
                break
            seen.add(text[j])
        best = max(best, len(seen))
    return best


cases = {
    "abcabcbb": 3, "bbbbb": 1, "pwwkew": 3, "": 0, " ": 1, "a": 1,
    "au": 2, "dvdf": 3, "abba": 2, "tmmzuxt": 5, "abcdef": 6,
    "aab": 2, "abca": 3, "  ": 1, "a b": 3, "a1!a1!": 3, "cdd": 2,
    "abcdeafghij": 10, "wobgrovw": 6,
}
for text, want in cases.items():
    got = s.lengthOfLongestSubstring(text)
    assert got == want, (text, got, want)

rnd = random.Random(7)
alphabets = ["ab", "abc", "abcd", "abcdefgh", "ab c1!", "xyzXYZ012 "]
for _ in range(600):
    alpha = rnd.choice(alphabets)
    n = rnd.randint(0, 25)
    text = "".join(rnd.choice(alpha) for _ in range(n))
    assert s.lengthOfLongestSubstring(text) == ref(text), repr(text)

printable = [chr(c) for c in range(32, 127)]
for _ in range(5):
    text = "".join(rnd.choice(printable) for _ in range(300))
    assert s.lengthOfLongestSubstring(text) == ref(text), repr(text)
all_chars = "".join(printable)
assert s.lengthOfLongestSubstring(all_chars * 3) == 95

print("OK")
