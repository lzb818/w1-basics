"""W1 练习：Python 基础语法自检
覆盖：变量、f-string、list、dict、函数、条件、循环、异常
运行方式（任选其一）：
    uv run python hello.py
    python hello.py
"""


def classify_score(score: int) -> str:
    """根据分数返回等级 —— 练习 if/elif/else。"""
    if score>=90:
        return "youxiu"
    elif score>=75:
        return "lianghao"   
    elif score>=69:
        return "jige"
    else : 
        return "bujige"

def main() -> None:
    name = "同学"
    print(f"你好，{name}！Python 环境已跑通。")

    scores = [95, 82, 58, 71]          # list
    print(f"\n共 {len(scores)} 门成绩，总分 {sum(scores)}，平均 {sum(scores) / len(scores):.1f}")

    # 循环 + 函数调用
    for i, s in enumerate(scores, start=1):
        print(f"  第{i}门：{s} 分 -> {classify_score(s)}")

    # dict：统计各等级人数
    stat: dict[str, int] = {}
    for s in scores:
        level = classify_score(s)
        stat[level] = stat.get(level, 0) + 1
    print(f"\n等级统计：{stat}")

    # 异常处理
    try:
        _ = 10 / 0
    except ZeroDivisionError as e:
        print(f"\n捕获到预期异常：{type(e).__name__}")

    print("\n[OK] 环境验收通过：解释器、依赖、脚本执行都正常。")


if __name__ == "__main__":
    main()

