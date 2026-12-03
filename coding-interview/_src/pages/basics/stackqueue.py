from collections import deque

# 栈：后进先出。Python 直接用列表当栈
stack = []
stack.append(1)         # 压栈（放到最上面）
stack.append(2)
print(stack[-1])        # 看一眼栈顶，不拿走
# 输出: 2
print(stack.pop())      # 弹出栈顶
# 输出: 2
print(len(stack) == 0)  # 判空，也常写成 not stack
# 输出: False

# 队列：先进先出。用 deque（双端队列），两头进出都是 O(1)
queue = deque()
queue.append(1)         # 从队尾进
queue.append(2)
print(queue.popleft())  # 从队头出
# 输出: 1
print(queue[0])         # 看一眼队头，不拿走
# 输出: 2
print(len(queue))       # 输出: 1
