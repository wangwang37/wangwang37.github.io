nums = [5, 2, 8]           # 创建列表
print(len(nums))           # 输出: 3
print(nums[0], nums[-1])   # -1 表示最后一个
# 输出: 5 8
nums.append(1)             # 末尾追加
print(nums)                # 输出: [5, 2, 8, 1]
nums[1] = 7                # 按下标修改
print(nums[1:3])           # 切片：下标 1 到 2，不含 3
# 输出: [7, 8]
print([0] * 4)             # 4 个 0
# 输出: [0, 0, 0, 0]
nums.sort()                # 原地排序
print(nums)                # 输出: [1, 5, 7, 8]

# 三种遍历方式
for x in nums:                 # 只要值
    pass
for i in range(len(nums)):     # 只要下标：i = 0, 1, 2, 3
    pass
for i, x in enumerate(nums):   # 下标和值都要
    pass

a, b = 1, 2
a, b = b, a                # 交换两个变量
print(a, b)                # 输出: 2 1

print(7 // 2, 7 % 2, 7 / 2)  # 整除、取余、普通除法
# 输出: 3 1 3.5
print(-7 // 2)             # 注意：// 是向下取整
# 输出: -4

# 二维列表：n 行 m 列，必须这样写
grid = [[0] * 3 for _ in range(2)]
grid[0][0] = 9
print(grid)                # 输出: [[9, 0, 0], [0, 0, 0]]
