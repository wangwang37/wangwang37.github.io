class Solution:
    def isValid(self, s: str) -> bool:
        while True:
            # 把所有紧挨着的成对括号删掉（替换成空字符串）
            new_s = s.replace("()", "").replace("[]", "").replace("{}", "")
            if new_s == s:
                # 这一轮一个都没删掉，说明删不动了，停下
                break
            s = new_s
        # 全部删光 → 有效；还剩东西 → 无效
        return s == ""


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.isValid("{[()]}"))  # 输出: True
    print(s.isValid("([)]"))    # 输出: False
    print(s.isValid("(("))      # 输出: False
