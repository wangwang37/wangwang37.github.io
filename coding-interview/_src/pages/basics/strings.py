s = "Hello, World"
print(len(s), s[0], s[-1])   # 输出: 12 H d
print(s.lower())             # 输出: hello, world
print(s[0:5])                # 切片取子串
# 输出: Hello
print("a".isalnum(), ",".isalnum())  # 是不是字母或数字
# 输出: True False

for ch in "abc":             # 逐个字符遍历
    print(ch, end=" ")       # end=" " 表示不换行
print()                      # 输出: a b c

# 字符串不能原地修改；要拼接很多次时，先放进列表再 join
parts = ["a", "b", "c"]
print("-".join(parts))       # 输出: a-b-c
print("abc"[::-1])           # 反转字符串
# 输出: cba
print(ord("b") - ord("a"))   # 字符转编号，常用来算字母序号
# 输出: 1
print("hi" == "h" + "i")     # 比较内容直接用 ==
# 输出: True
