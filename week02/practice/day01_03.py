#!/usr/bin/env python3
"""第 1-3 天 · 变量与类型 / 字符串 / 分支结构"""

# ---- 第 1 天: 变量、类型、输入输出 ----
age = 25                      # int
price = 9.9                   # float
name = "小明"                  # str
ok = True                     # bool
print(type(age), type(price), type(name), type(ok))
print(f"{name} 今年 {age} 岁, 单价 {price:.2f} 元")   # f-string 格式化

# 类型转换: 字符串 <-> 数字
s = "42"
print(int(s) + 1)             # 43, 字符串转整数后参与运算
print(str(age) + "岁")         # 拼接前转字符串

# ---- 第 2 天: 字符串常用操作 ----
t = "  Hello, Python-100-Days  "
print(t.strip())              # 去掉首尾空白
print(t.strip().lower())      # 转小写
print(t.strip().replace("Python", "py"))
print(t.strip().split(", "))  # 按分隔符切成列表
print("-".join(["a", "b"]))   # 列表拼回字符串
print("Py" in t)              # 子串判断 -> True
print(len(t.strip()))         # 长度
print(t.strip()[0], t.strip()[-1])   # 首尾字符(索引/负索引)
print(t.strip()[7:13])        # 切片: 从 7 到 12

# ---- 第 3 天: 分支 if/elif/else ----
score = 87
if score >= 90:
    grade = "优秀"
elif score >= 80:
    grade = "良好"
elif score >= 60:
    grade = "及格"
else:
    grade = "不及格"
print("等级:", grade)

# 三元表达式与逻辑运算
n = 7
print("奇数" if n % 2 else "偶数")
print(1 < n < 10)             # 链式比较
print(n > 5 and n < 100)      # and / or / not
print(not (n == 7))
