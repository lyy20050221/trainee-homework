#!/usr/bin/env python3
"""
dept_count.py — 读一个 JSON 通讯录文件，按部门统计人数后打印出来

用法:
    python dept_count.py                 # 读同目录下的 contacts.json
    python dept_count.py 我的通讯录.json   # 读指定文件

JSON 支持两种常见写法:
    [ {"name": ..., "dept": ...}, ... ]            # 直接是列表
    { "contacts": [ {...}, ... ] }                 # 包在一层 contacts 里
部门字段名兼容 dept / department / 部门 三种写法;
缺部门的人归入「未填部门」，不会漏统计。
"""

import json
import sys
from collections import Counter
from pathlib import Path

DEPT_KEYS = ("dept", "department", "部门")
NO_DEPT = "未填部门"


def load_contacts(path: Path) -> list:
    """读文件并解析出人员列表；出错时给出能看懂的报错并退出。"""
    if not path.exists():
        print(f"错误: 找不到文件 {path}", file=sys.stderr)
        sys.exit(1)
    try:
        # utf-8-sig: 兼容 Windows 记事本/编辑器常带的 BOM 头，没有 BOM 也正常读
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as e:
        print(f"错误: {path} 不是合法的 JSON（第 {e.lineno} 行: {e.msg}）",
              file=sys.stderr)
        sys.exit(1)
    except UnicodeDecodeError:
        print(f"错误: {path} 不是 UTF-8 编码的文本", file=sys.stderr)
        sys.exit(1)

    if isinstance(data, list):
        return data
    if isinstance(data, dict) and isinstance(data.get("contacts"), list):
        return data["contacts"]
    print("错误: JSON 顶层既不是列表，也没有 contacts 列表字段", file=sys.stderr)
    sys.exit(1)


def dept_of(person) -> str:
    """从一条记录里取出部门名；取不到就归入未填部门。"""
    if not isinstance(person, dict):
        return NO_DEPT
    for key in DEPT_KEYS:
        if key in person and person[key]:
            return str(person[key])
    return NO_DEPT


def main() -> None:
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
    else:
        path = Path(__file__).with_name("contacts.json")

    people = load_contacts(path)
    if not people:
        print("通讯录是空的，没有可统计的人。")
        return

    counter = Counter(dept_of(p) for p in people)

    width = max(len(d) for d in counter) + 2
    print(f"通讯录: {path.name}    总人数: {len(people)}")
    print("-" * (width + 12))
    for dept, n in counter.most_common():
        print(f"{dept:<{width}}{n:>3} 人")
    print("-" * (width + 12))
    print(f"共 {len(counter)} 个部门")


if __name__ == "__main__":
    main()
