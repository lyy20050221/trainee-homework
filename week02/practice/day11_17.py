#!/usr/bin/env python3
"""第 11-17 天 · 函数: 定义、参数、作用域、lambda、递归"""

# ---- 定义与返回值 ----
def greet(name, greeting="你好"):      # 默认参数
    return f"{greeting}, {name}"
print(greet("小明"))
print(greet("小明", greeting="早上好"))   # 关键字参数

def stats(*nums):                      # 可变位置参数 -> 元组
    if not nums:
        return None
    return sum(nums) / len(nums), max(nums), min(nums)
print(stats(1, 2, 3, 4))
print(stats())

def show(**kw):                        # 可变关键字参数 -> 字典
    for k, v in kw.items():
        print(f"  {k}={v}")
show(city="沈阳", temp=-5)

# ---- 作用域: 局部 / global / nonlocal ----
total = 0
def add(n):
    global total                     # 改全局变量要声明
    total += n
add(5); add(7)
print(total)

def outer():
    cnt = 0
    def inner():
        nonlocal cnt                 # 改外层函数的变量
        cnt += 1
        return cnt
    inner(); inner()
    return inner()
print(outer())                       # 3, 闭包计数

# ---- lambda / 高阶函数 ----
nums = [3, 1, 4, 1, 5, 9, 2, 6]
print(sorted(nums, key=lambda x: -x))            # 降序
pairs = [("甲", 3), ("乙", 1), ("丙", 2)]
print(sorted(pairs, key=lambda p: p[1]))         # 按第二个元素排
print(list(map(lambda x: x * x, nums[:4])))
print(list(filter(lambda x: x % 2, nums)))
from functools import reduce
print(reduce(lambda a, b: a + b, nums))          # 求和

# ---- 递归 ----
def fact(n):
    return 1 if n <= 1 else n * fact(n - 1)
print(fact(5))                       # 120

def fib(n, memo={}):                 # 带记忆化的递归
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fib(n - 1, memo) + fib(n - 2, memo)
    return memo[n]
print([fib(i) for i in range(10)])

# ---- 文档字符串与类型标注 ----
def clamp(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    """把 v 限制在 [lo, hi] 区间内。"""
    return max(lo, min(hi, v))
print(clamp(1.5), clamp(-0.3), clamp(0.5))
print(clamp.__doc__)
