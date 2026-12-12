#!/usr/bin/env python3
"""第 21 天 · 文件读写和异常处理"""
import os
from pathlib import Path

base = Path(__file__).parent
tmp = base / "_tmp_day21"
tmp.mkdir(exist_ok=True)

# ---- 写文件: with 语句保证自动关闭 ----
p = tmp / "note.txt"
with open(p, "w", encoding="utf-8") as f:      # w=覆盖写
    f.write("第一行\n第二行\n")
with open(p, "a", encoding="utf-8") as f:      # a=追加
    f.write("第三行\n")

# ---- 读文件: 三种方式 ----
with open(p, encoding="utf-8") as f:
    print("read():", repr(f.read()))
with open(p, encoding="utf-8") as f:
    print("readlines():", f.readlines())
with open(p, encoding="utf-8") as f:
    for line in f:                              # 逐行迭代, 最省内存
        print("逐行:", line.strip())

# pathlib 的便捷写法(交付脚本里用的就是它)
text = p.read_text(encoding="utf-8")
print("pathlib 读:", text.count("\n"), "行")
p.write_text(text + "第四行\n", encoding="utf-8")

# ---- 异常处理: try / except / else / finally ----
def safe_div(a, b):
    try:
        r = a / b
    except ZeroDivisionError:
        print("  抓到除零错误, 返回 None")
        return None
    except TypeError as e:
        print(f"  类型不对: {e}")
        return None
    else:
        print("  没出异常才会走这里")
        return r
    finally:
        print("  finally 总会执行(常用于释放资源)")

print(safe_div(10, 2))
print(safe_div(10, 0))
print(safe_div(10, "x"))

# 主动抛异常 + 自定义异常
class NotPositiveError(ValueError):
    pass

def require_positive(n):
    if n <= 0:
        raise NotPositiveError(f"{n} 不是正数")
    return n

try:
    require_positive(-3)
except NotPositiveError as e:
    print("自定义异常:", e)

# 清理临时文件
for f in tmp.iterdir():
    f.unlink()
tmp.rmdir()
print("临时文件已清理:", not tmp.exists())
