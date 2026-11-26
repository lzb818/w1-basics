import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

"""hello.py 自测脚本 —— 只判断对错，不告诉你答案。

跑法：python check.py
全绿（5/5）再 commit。哪一组红，就回去做对应那一步。
"""

import inspect
import os
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

try:
    import hello
except Exception as exc:  # 连 import 都过不了，说明有语法错误
    print(f"[X] hello.py 导入失败：{type(exc).__name__}: {exc}")
    raise SystemExit(1)

passed = 0
failed = 0


def check(name, fn, hint):
    global passed, failed
    try:
        fn()
    except NotImplementedError:
        print(f"[X] {name} —— 还没实现（{hint}）")
        failed += 1
    except AssertionError as exc:
        print(f"[X] {name} —— 结果不对：{exc or hint}")
        failed += 1
    except Exception as exc:
        print(f"[X] {name} —— 报错 {type(exc).__name__}: {exc}")
        failed += 1
    else:
        print(f"[OK] {name}")
        passed += 1


# ---------------- 第 3 步：分支 ----------------
def g1():
    assert hello.score_level(90) == "A", "90 分应该是 A"
    assert hello.score_level(89) == "B", "89 分应该是 B"
    assert hello.score_level(80) == "B", "80 分应该是 B"
    assert hello.score_level(70) == "C", "70 分应该是 C"
    assert hello.score_level(60) == "D", "60 分应该是 D（及格线）"
    assert hello.score_level(59) == "F", "59 分应该是 F"
    assert hello.score_level(0) == "F", "0 分应该是 F"


# ---------------- 第 4 步：循环 ----------------
def g2():
    assert hello.average([100, 90, 80, 70, 60, 50]) == 75.0, "平均分算错了"
    assert hello.average([60]) == 60.0, "单个成绩也要对"
    assert hello.average([]) == 0.0, "空列表按约定返回 0.0"


# ---------------- 第 5 步：函数 + 字典 ----------------
def g3():
    assert hello.makeup_status([90, 80, 70, 60, 55, 55]) == "补考", "2 门不及格是补考"
    assert hello.makeup_status([90, 80, 70, 60, 61, 62]) == "无补考", "全过是无补考"
    assert hello.makeup_status([50, 40, 30, 20, 10, 0]) == "重修预警", "3 门以上是重修预警"
    assert hello.makeup_status([59]) == "补考", "1 门不及格是补考"


def g4():
    got = hello.score_distribution([95, 85, 75, 65, 55])
    want = {"90+": 1, "80-89": 1, "70-79": 1, "60-69": 1, "<60": 1}
    assert got == want, f"期望 {want}，得到 {got}"
    empty = hello.score_distribution([])
    assert empty == {"90+": 0, "80-89": 0, "70-79": 0, "60-69": 0, "<60": 0}, "空列表时 5 个键也要在"


# ---------------- 第 6 步：生成器 ----------------
def g5():
    has_gen = any(
        inspect.isgeneratorfunction(v) for v in vars(hello).values() if inspect.isfunction(v)
    )
    assert has_gen, "hello.py 里没找到生成器函数：这一步要求写出 yield"
    path = os.path.join(tempfile.gettempdir(), "w1_check_100k.log")
    if not os.path.exists(path) or os.path.getsize(path) < 1000:
        with open(path, "w", encoding="utf-8") as f:
            for i in range(100_000):
                f.write(f"2026-11-25 19:00:00 INFO req={i} path=/api/score status=200\n")

    t0 = time.perf_counter()
    n = hello.count_log_lines(path)
    gen_cost = time.perf_counter() - t0
    assert n == 100_000, f"行数不对，应该是 100000，得到 {n}"

    # 对照：一次性读入内存（这就是你不该在项目里写的东西）
    t0 = time.perf_counter()
    with open(path, encoding="utf-8") as f:
        n2 = len(f.readlines())
    mem_cost = time.perf_counter() - t0
    assert n2 == n
    print(f"    生成器 {gen_cost * 1000:.0f} ms / readlines {mem_cost * 1000:.0f} ms"
          f"（内存差 10 万倍量级，耗时接近是正常的）")


check("第3步 score_level 分支", g1, "看廖雪峰 5.4 条件判断")
check("第4步 average 循环", g2, "看廖雪峰 5.6 循环 + 6.2 定义函数")
check("第5步 makeup_status 判定", g3, "sum(1 for s in scores if s < 60)")
check("第5步 score_distribution 字典", g4, "看廖雪峰 5.7 dict + 16.2 collections")
check("第6步 count_log_lines 生成器", g5, "看廖雪峰 7.4 生成器 + 13.1 文件读写")

print(f"\n{passed}/5 通过" + ("　收工，去 commit" if failed == 0 else f"，还有 {failed} 组没绿"))
raise SystemExit(0 if failed == 0 else 1)

