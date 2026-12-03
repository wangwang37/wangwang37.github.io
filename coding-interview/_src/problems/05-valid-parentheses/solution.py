class Solution:
    def isValid(self, s: str) -> bool:
        # 映射表：右括号 -> 和它配对的左括号
        pairs = {")": "(", "]": "[", "}": "{"}
        # 用 list 当栈：append 是入栈，pop 是出栈，stack[-1] 是栈顶
        stack = []
        for ch in s:
            if ch in pairs:
                # ch 是右括号，要和「最近一个还没配对的左括号」（栈顶）配对
                # 失败 1：栈是空的，前面没有左括号可以配
                # 失败 2：栈顶的左括号和 ch 类型不一样
                if not stack or stack[-1] != pairs[ch]:
                    return False
                stack.pop()  # 配对成功，把栈顶的左括号消掉
            else:
                # ch 是左括号：先压进栈里，等后面的右括号来配
                stack.append(ch)
        # 失败 3：读完了栈里还有左括号，说明有左括号没被关上
        return not stack


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.isValid("()[]{}"))  # 输出: True
    print(s.isValid("{[()]}"))  # 输出: True
    print(s.isValid("(]"))      # 输出: False
    print(s.isValid("([)]"))    # 输出: False
    print(s.isValid(")("))      # 输出: False
    print(s.isValid("(("))      # 输出: False
