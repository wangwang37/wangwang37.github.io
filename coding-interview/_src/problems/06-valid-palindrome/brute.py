class Solution:
    def isPalindrome(self, s: str) -> bool:
        # 第 1 步：只留下字母和数字，并统一转成小写
        chars = []
        for ch in s:
            if ch.isalnum():
                chars.append(ch.lower())
        # 把字符列表拼成一个字符串，比如 ['a', 'b'] -> "ab"
        cleaned = "".join(chars)
        # 第 2 步：和反转后的自己比较；[::-1] 表示「倒着取一遍」
        return cleaned == cleaned[::-1]


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.isPalindrome("A man, a plan, a canal: Panama"))  # 输出: True
    print(s.isPalindrome("race a car"))  # 输出: False
    print(s.isPalindrome(" "))           # 输出: True
