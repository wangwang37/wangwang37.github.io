class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}   # 字典：字符 -> 它最后一次出现的下标
        left = 0    # 窗口左边界（包含）
        best = 0
        for right, ch in enumerate(s):
            if ch in last:
                # ch 以前出现过，窗口新的左边界至少要在旧位置的下一格
                # 用 max：旧位置可能早就在窗口左边了，左边界不能往回退
                left = max(left, last[ch] + 1)
            last[ch] = right  # 更新 ch 最后一次出现的位置
            best = max(best, right - left + 1)
        return best


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.lengthOfLongestSubstring("abcabcbb"))  # 输出: 3
    print(s.lengthOfLongestSubstring("pwwkew"))    # 输出: 3
    print(s.lengthOfLongestSubstring("abba"))      # 输出: 2
