class Solution:
    def isPalindrome(self, s: str) -> bool:
        # 左指针从开头出发，右指针从末尾出发，向中间靠拢
        left, right = 0, len(s) - 1
        while left < right:
            # 左指针跳过不是字母、也不是数字的字符
            # 也要判断 left < right：防止全是符号时一路冲出字符串
            while left < right and not s[left].isalnum():
                left += 1
            # 右指针同理，从右往左跳过非字母数字
            while left < right and not s[right].isalnum():
                right -= 1
            # 两个指针都停在字母或数字上了，统一转小写再比较
            if s[left].lower() != s[right].lower():
                return False
            # 这一对没问题，两个指针各往中间走一步
            left += 1
            right -= 1
        return True


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.isPalindrome("A man, a plan, a canal: Panama"))  # 输出: True
    print(s.isPalindrome("race a car"))  # 输出: False
    print(s.isPalindrome("Race car!"))   # 输出: True
    print(s.isPalindrome(" "))           # 输出: True
    print(s.isPalindrome(".,"))          # 输出: True
    print(s.isPalindrome("0P"))          # 输出: False
