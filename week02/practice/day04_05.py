#!/usr/bin/env python3
"""第 4-5 天 · 循环结构 / 推导式"""

# ---- for 循环与 range ----
for i in range(1, 6):          # 1..5, 右端取不到
    print(i, end=" ")
print()

# while 循环: 猜数字的思路(这里直接演示收敛)
x = 100
steps = 0
while x > 1:
    x //= 2                    # 整除, 每次减半
    steps += 1
print(f"{steps} 次减半到 {x}")

# break / continue / else
for i in range(10):
    if i == 3:
        continue               # 跳过 3
    if i == 7:
        break                  # 到 7 就停
    print(i, end=" ")
print()
for i in range(3):
    pass
else:
    print("循环正常结束(没被 break)")   # for-else: 没被 break 才走

# ---- 推导式 ----
sq = [i * i for i in range(6)]
print(sq)                                   # [0, 1, 4, 9, 16, 25]
evens = [i for i in range(20) if i % 2 == 0]
print(evens)
pairs = [(a, b) for a in "ab" for b in "12"]
print(pairs)                                # 嵌套推导
d = {k: k * 2 for k in range(4)}
print(d)                                    # 字典推导
s = {i % 3 for i in range(10)}
print(sorted(s))                            # 集合推导自动去重

# enumerate / zip: 循环的两种常用姿势
names = ["甲", "乙", "丙"]
for idx, v in enumerate(names, start=1):
    print(idx, v)
for a, b in zip(names, range(1, 4)):
    print(a, b)
