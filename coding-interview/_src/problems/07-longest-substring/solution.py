class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()  # 窗口里现在有哪些字符（集合查找平均 O(1)）
        left = 0        # 窗口左边界（包含）
        best = 0        # 目前见过的最长无重复子串的长度
        # right 是窗口右边界（包含），每轮往右扩张一格
        for right in range(len(s)):
            ch = s[right]
            # ch 已经在窗口里 → 放进来就重复了
            # 那就不断把最左边的字符移出窗口，直到旧的那个 ch 被移走
            while ch in window:
                window.remove(s[left])
                left += 1
            # 现在窗口里没有 ch 了，放心放进来
            window.add(ch)
            # 当前窗口是 s[left..right]，长度 right - left + 1
            best = max(best, right - left + 1)
        return best


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.lengthOfLongestSubstring("abcabcbb"))  # 输出: 3
    print(s.lengthOfLongestSubstring("bbbbb"))     # 输出: 1
    print(s.lengthOfLongestSubstring("pwwkew"))    # 输出: 3
    print(s.lengthOfLongestSubstring("dvdf"))      # 输出: 3
    print(s.lengthOfLongestSubstring("abba"))      # 输出: 2
    print(s.lengthOfLongestSubstring(""))          # 输出: 0
