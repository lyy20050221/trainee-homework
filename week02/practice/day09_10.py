#!/usr/bin/env python3
"""第 9-10 天 · 集合 / 字典"""

# ---- 集合: 去重、交并差 ----
a = {1, 2, 3, 3}               # 自动去重 -> {1, 2, 3}
b = {3, 4, 5}
print(a, b)
print(a | b)                   # 并集
print(a & b)                   # 交集
print(a - b)                   # 差集
print(a ^ b)                   # 对称差(只在一边出现的)
a.add(9)
a.discard(9)                   # 删, 不存在也不报错
print(3 in a)                  # 成员判断 O(1)

# 集合做去重的实际用法
words = ["py", "go", "py", "rs", "go"]
print(sorted(set(words)))

# ---- 字典 ----
d = {"name": "小明", "dept": "技术部"}
d["role"] = "工程师"            # 新增键
print(d["name"], d.get("age", 0))   # get 带默认值, 不抛错
print(list(d.keys()), list(d.values()), list(d.items()))
for k, v in d.items():
    print(f"  {k} = {v}")
d.update({"dept": "平台部", "level": 3})   # 批量更新
print(d)
del d["level"]                 # 删键
print("level" in d)

# 统计类用法(第 2 周交付脚本的核心就是这个)
from collections import Counter, defaultdict
depts = ["技", "技", "市", "技", "市", "人"]
print(Counter(depts))          # 计数
groups = defaultdict(list)
for person, dep in [("甲", "技"), ("乙", "技"), ("丙", "市")]:
    groups[dep].append(person)
print(dict(groups))
