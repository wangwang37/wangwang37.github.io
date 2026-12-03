class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        best = 0
        for i in range(n):              # 子串的起点 i
            for j in range(i, n):       # 子串的终点 j（包含）
                sub = s[i:j + 1]        # 取出 s[i..j]，切片不含右端，所以 +1
                # set 会自动去重：去重后长度没变，说明没有重复字符
                if len(set(sub)) == len(sub):
                    best = max(best, len(sub))
        return best


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.lengthOfLongestSubstring("abcabcbb"))  # 输出: 3
    print(s.lengthOfLongestSubstring("bbbbb"))     # 输出: 1
    print(s.lengthOfLongestSubstring("pwwkew"))    # 输出: 3
