"""W1 Day1 项目：hello.py —— 6 门成绩 + 补考等级 + 分数段统计

需求（照这个实现，别改规则）：
  1. 6 门成绩，0–100 的整数或小数
  2. 单科等级： >=90 A / >=80 B / >=70 C / >=60 D / <60 F（F 表示不及格，要补考）
  3. 补考判定： 0 门不及格 = "无补考"；1–2 门 = "补考"；>=3 门 = "重修预警"
  4. 分数段统计： 返回 5 个区间的人次，键名固定为 "90+", "80-89", "70-79", "60-69", "<60"
  5. 日志处理： 用生成器逐行读文件，不许 readlines() 一次性读进内存
     （10 万行看不出差别，1000 万行就是 OOM 和 O(1) 的区别，面试会问）

跑法：
  python hello.py     # 演示模式：用内置的 6 门成绩跑一遍
  python check.py     # 自测：5 组全绿再 git commit

怎么填（每个函数都一样，三步）：
  第 1 步：删掉那一行 raise NotImplementedError("xxx 还没写")
  第 2 步：按 TODO 注释写几行逻辑（一般 2–6 行）
  第 3 步：用 return 把结果交出去
  然后 cd w1 跑 python check.py，看那一组从 [X] 变 [OK]

这 6 个函数都是"小机器"：给一个输入，吐一个输出，不打印、不读键盘。
"""

from collections import Counter  # 分数段统计用得上，也可以不用


# ---------------------------------------------------------------- 第 3 步：分支
def score_level(score: float) -> str:
    if score>=90:
        return 'A'
    elif score >=80:
        return 'B'
    elif score >=70:
        return 'C'
    elif score >=60:
        return 'D'
    else: return 'F'


# ---------------------------------------------------------------- 第 4 步：循环
def average(scores: list[float]) -> float:
    if not scores:
        return 0.0
    total=0
    for s in scores:
        total+=s
    average1=total/len(scores)
    return round(average1,1)

# ---------------------------------------------------------------- 第 5 步：函数 + 字典
def makeup_status(scores: list[float]) -> str:
    fails=0
    for s in scores:
        if s<60:
            fails+=1
    if fails==0:
        return '无补考'
    elif fails <= 2:
        return "补考"
    else:
        return "重修预警"


def score_distribution(scores: list[float]) -> dict[str, int]:
    dist = {"90+": 0, "80-89": 0, "70-79": 0, "60-69": 0, "<60": 0}
    for s in scores:
        if s >= 90:
            dist["90+"] += 1
        elif s >= 80:
            dist["80-89"] += 1
        elif s >= 70:
            dist["70-79"] += 1
        elif s >= 60:
            dist["60-69"] += 1
        else:
            dist["<60"] += 1
    return dist

# ---------------------------------------------------------------- 第 6 步：生成器
def log_lines(path: str):
    """逐行产出，不一次性读进内存。"""
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line


def count_log_lines(path: str) -> int:
    n = 0
    for _ in log_lines(path):
        n += 1
    return n

# ---------------------------------------------------------------- 演示
def demo() -> None:
    scores = [88, 76, 59, 92, 45, 71]
    print(f"6 门成绩：{scores}")
    print(f"平均分：{average(scores):.1f}")
    print(f"补考情况：{makeup_status(scores)}")
    print(f"分数段：{score_distribution(scores)}")
    print("单科等级：" + " ".join(f"{s}->{score_level(s)}" for s in scores))


if __name__ == "__main__":
    demo()
