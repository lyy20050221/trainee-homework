#!/usr/bin/env python3
"""第 6-8 天 · 列表 / 元组 / 字符串方法"""

# ---- 列表 ----
lst = [3, 1, 2]
lst.append(9)                  # 尾部加一个
lst.extend([7, 8])             # 拼接另一个列表
lst.insert(0, 0)               # 指定位置插入
print(lst)
lst.remove(9)                  # 按值删第一个
popped = lst.pop()             # 按位置删并返回
print(lst, popped)
lst.sort()                     # 原地排序
print(lst, lst[::-1])          # 反转的一份拷贝
print(sorted(lst, reverse=True))   # 不改动原列表的排序
print(len(lst), lst[0], lst[-1])

# 列表常用: 成员、计数、切片赋值
print(2 in lst, lst.count(2))
lst2 = lst[:]                  # 浅拷贝, 改 lst2 不影响 lst
lst2[0] = 99
print(lst[0], lst2[0])

# ---- 元组: 不可变, 适合当"打包的多个返回值" ----
point = (3, 4)
x, y = point                   # 解包
print(x, y)
a, b = 1, 2
a, b = b, a                    # 交换不用临时变量
print(a, b)
print(point.count(3), point.index(4))

# 函数返回元组的例子
def min_max(nums):
    return min(nums), max(nums)
lo, hi = min_max(lst)
print(lo, hi)

# ---- 字符串方法(第 8 天) ----
s = "hello-world"
print(s.split("-"))            # 切分
print(s.partition("-"))        # 切成(前, 分隔符, 后)
print(s.upper(), s.title())
print(s.startswith("he"), s.endswith("ld"))
print(s.find("world"), s.find("nope"))    # 找不到返回 -1
print("a,b,,c".split(","))     # 空串也会保留
print(s.center(17, "*"))       # 对齐
print("123".isdigit(), "ab".isalpha())
