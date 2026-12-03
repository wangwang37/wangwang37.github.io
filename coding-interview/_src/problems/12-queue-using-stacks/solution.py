class MyQueue:
    def __init__(self):
        # 两个栈（都用 list，只用 append / pop / [-1] 这几个栈操作）
        self.in_stack = []   # 输入栈：新元素一律先放这里
        self.out_stack = []  # 输出栈：取队头一律从这里取

    def push(self, x: int) -> None:
        # 进队：直接压进输入栈，O(1)
        self.in_stack.append(x)

    def pop(self) -> int:
        self._transfer()  # 保证输出栈里有东西
        # 输出栈的栈顶就是队头
        return self.out_stack.pop()

    def peek(self) -> int:
        self._transfer()
        return self.out_stack[-1]  # 只看队头，不取走

    def empty(self) -> bool:
        # 两个栈都空，队列才是空的
        return not self.in_stack and not self.out_stack

    def _transfer(self) -> None:
        # 只有输出栈空了，才把输入栈的元素「全部」倒过去
        # 倒过去之后顺序反转：最早进来的元素到了输出栈的栈顶
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())


# ===== 以下是本地测试代码，面试时只需写上面的 MyQueue =====
if __name__ == "__main__":
    # 按 LeetCode 示例的调用顺序：
    # push(1), push(2), peek(), pop(), empty()
    q = MyQueue()
    q.push(1)
    q.push(2)
    print(q.peek())   # 输出: 1
    print(q.pop())    # 输出: 1
    print(q.empty())  # 输出: False
    # 再多试几步：先进先出的顺序不会乱
    q.push(3)
    print(q.pop())    # 输出: 2
    print(q.peek())   # 输出: 3
    print(q.pop())    # 输出: 3
    print(q.empty())  # 输出: True
