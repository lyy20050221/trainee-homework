#!/usr/bin/env python3
"""第 22 天 · 对象的序列化(JSON)"""
import json
from pathlib import Path

base = Path(__file__).parent
p = base / "_tmp_day22.json"

# ---- 字典/列表 -> JSON 字符串 ----
data = {
    "name": "通讯录示例",
    "contacts": [
        {"name": "甲", "dept": "技术部", "tags": ["py", "go"]},
        {"name": "乙", "dept": "市场部"},
    ],
    "count": 2,
}
s = json.dumps(data, ensure_ascii=False, indent=2)   # ensure_ascii=False 中文才不转义
print(s)

# ---- 写入文件 / 从文件读回 ----
p.write_text(s, encoding="utf-8")
loaded = json.loads(p.read_text(encoding="utf-8"))
print("读回后类型:", type(loaded), type(loaded["contacts"]), type(loaded["count"]))
print("与原文一致:", loaded == data)

# json.dump / json.load: 直接对着文件对象
with open(p, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False)
with open(p, encoding="utf-8") as f:
    again = json.load(f)
print("dump/load 一致:", again == data)

# ---- 类型对应关系 ----
print(json.loads('{"a": 1}'), type(json.loads('{"a": 1}')))     # 对象 -> dict
print(json.loads('[1, 2]'), type(json.loads('[1, 2]')))         # 数组 -> list
print(json.loads('null'), json.loads('true'))                   # null->None true->True

# ---- 自定义对象怎么序列化 ----
class Person:
    def __init__(self, name, dept):
        self.name = name
        self.dept = dept

person = Person("丙", "人事部")
# 直接 dumps(person) 会报 TypeError, 需要告诉它怎么转
print(json.dumps(person, default=lambda o: o.__dict__, ensure_ascii=False))
# 反过来: 从 JSON 还原成对象
restored = json.loads('{"name": "丙", "dept": "人事部"}',
                      object_hook=lambda d: Person(d["name"], d["dept"]))
print(type(restored).__name__, restored.name, restored.dept)

p.unlink()
print("临时文件已清理:", not p.exists())
