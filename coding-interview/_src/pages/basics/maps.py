# 字典 dict：键 -> 值，就是哈希表
ages = {"tom": 18}
ages["amy"] = 20            # 新增或修改都这样写
print(ages["tom"])          # 输出: 18
print("amy" in ages)        # 判断键在不在，平均 O(1)
# 输出: True
print(ages.get("bob", 0))   # 键不存在时返回默认值 0
# 输出: 0
for k, v in ages.items():   # 遍历所有键值对
    print(k, v)
# 输出: tom 18
# 输出: amy 20

# 计数的常见写法
count = {}
for ch in "abca":
    count[ch] = count.get(ch, 0) + 1
print(count)                # 输出: {'a': 2, 'b': 1, 'c': 1}

# 集合 set：只关心「有没有」，自动去重
seen = set()
seen.add(3)
seen.add(3)                 # 重复添加没有效果
print(len(seen), 3 in seen) # 输出: 1 True
seen.remove(3)
print(len(seen) == 0)       # 输出: True
