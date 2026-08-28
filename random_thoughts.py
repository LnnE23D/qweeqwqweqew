"""
随便写的小脚本：打印几句无聊但真实的话。
用法：python3 random_thoughts.py
"""

import random
from datetime import date

thoughts = [
    "写代码很容易，难的是一遍通过。",
    "今天也要记得喝水。",
    "提交信息写清楚，三年后的你会感谢现在的你。",
    "重构一时爽，一直重构一直爽（不一定）。",
    "这个脚本没有实际用途，但它存在。",
    "咖啡因是程序员最好的朋友。",
]


def main():
    print(f"今天是 {date.today().isoformat()}，随机心得：")
    print(f">> {random.choice(thoughts)}")


if __name__ == "__main__":
    main()
