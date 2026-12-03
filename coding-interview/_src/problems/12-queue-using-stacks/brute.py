class MyQueue:
    def __init__(self):
        self.stack = []   # 主栈：始终保持「栈顶就是队头」
        self.helper = []  # 辅助栈：倒腾的时候临时放一下

    def push(self, x: int) -> None:
        # 1. 把主栈的元素全部倒进辅助栈（顺序反过来）
        while self.stack:
            self.helper.append(self.stack.pop())
        # 2. 新元素放进空的主栈，它就在最底下（队尾）
        self.stack.append(x)
        # 3. 再把辅助栈的元素全部倒回来，压在新元素上面
        while self.helper:
            self.stack.append(self.helper.pop())

    def pop(self) -> int:
        return self.stack.pop()  # 栈顶就是队头，直接取

    def peek(self) -> int:
        return self.stack[-1]

    def empty(self) -> bool:
        return not self.stack


# ===== 以下是本地测试代码，面试时只需写上面的 MyQueue =====
if __name__ == "__main__":
    q = MyQueue()
    q.push(1)
    q.push(2)
    print(q.peek())   # 输出: 1
    print(q.pop())    # 输出: 1
    print(q.empty())  # 输出: False
