# W1 Day1 上手包：从"看完还是不会写"到"今天就能写出 hello.py"

## 这个目录是干什么的

你的 W1 教材是**廖雪峰 Python 教程**（文字版，官方没有视频课），而"只有书、没有课"带来的真实问题不是缺课，是缺了中间那一级台阶：看完一节 → 打开编辑器 → 面对空白文件不知道第一行写什么。

所以这里放了三个文件，把那一级台阶补上：

| 文件 | 是什么 |
|------|--------|
| `hello.py` | 6 个函数的**空壳**：签名、注释、样例都写好了，函数体是 `raise NotImplementedError`。你只填函数体 |
| `check.py` | 自测脚本，5 组红绿灯。填完一个函数就跑一次，看哪组从 `[X]` 变 `[OK]` |
| `README.md` | 本文件：每一步看哪一节、填哪个函数、什么算绿灯 |

**用法只有一条**：读一节廖雪峰 → 回来把一个函数填上 → 跑 `check.py` → 看红变绿。不要先把整章读完再动手。

```powershell
cd C:\Users\32010\Documents\deepseek-harness\default-workspace\w1
python check.py        # 现在应该是 0/5，这就是你的进度条
```

## 六步走：每一步都有红绿灯

| 步 | 读什么（20 分钟内） | 填什么 | 绿灯 |
|---|---|---|---|
| 1 | [3 安装 Python](https://liaoxuefeng.com/books/python/install/index.html) + [4 第一个程序](https://liaoxuefeng.com/books/python/first-program/index.html) | 不填，先跑通 `print("hello")` | 终端 `python hello.py` 不报错 |
| 2 | [4.2 输入和输出](https://liaoxuefeng.com/books/python/first-program/input-output/index.html) + [5.1 数据类型和变量](https://liaoxuefeng.com/books/python/basic/data-types/index.html) + [5.3 list 和 tuple](https://liaoxuefeng.com/books/python/basic/list-tuple/index.html) | 不填，自己写一个 6 门成绩的 list 并打印 | 能打印出列表和 `len()` |
| 3 | [5.4 条件判断](https://liaoxuefeng.com/books/python/basic/if/index.html) | `score_level()` | 第 3 步 `[OK]` |
| 4 | [5.6 循环](https://liaoxuefeng.com/books/python/basic/loop/index.html) + [6.2 定义函数](https://liaoxuefeng.com/books/python/function/define-function/index.html) | `average()` | 第 4 步 `[OK]`（2/5） |
| 5 | [5.7 使用 dict 和 set](https://liaoxuefeng.com/books/python/basic/dict-set/index.html) | `makeup_status()` + `score_distribution()` | 第 5 步两组 `[OK]`（4/5） |
| 6 | [7.3 列表生成式](https://liaoxuefeng.com/books/python/advanced/list-comprehension/index.html) → [7.4 生成器](https://liaoxuefeng.com/books/python/advanced/generator/index.html) → [13.1 文件读写](https://liaoxuefeng.com/books/python/io/file/index.html) | `count_log_lines()`（**必须用 `yield`**） | **5/5 通过** |

最后补 `demo()`，让 `python hello.py` 能一次打印平均分 / 补考情况 / 分数段统计——这就是今天要交给自己的东西。

## 六个函数对应书里的哪一节（卡住时只查这一页）

| 函数 | 干什么 | 对应廖雪峰 |
|------|--------|-----------|
| `score_level(score)` | 分数 → A/B/C/D/F | 5.4 条件判断 |
| `average(scores)` | 平均分，保留 1 位；空列表给 0.0 | 5.6 循环 + 6.2 定义函数 |
| `makeup_status(scores)` | 0 门「无补考」/ 1–2 门「补考」/ ≥3 门「重修预警」 | 5.6 循环 + 7.3 列表生成式（一行够用） |
| `score_distribution(scores)` | 5 个分数段各几人，返回 dict | 5.7 dict |
| `count_log_lines(path)` | 数日志行数，**内部必须有 `yield`** | 7.4 生成器 + 13.1 文件读写 |
| `demo()` | 用内置样例跑一遍并打印 | 上面五个填完自然就通 |

## 想要视频的话（可选，不替代上面的流程）

廖雪峰本人没有视频课，官方站是纯文字教程。真想边看演示边学，另配一套视频，**只当"看不懂那一节时的补充"**，不要变成看完视频再看书：

- 微软 Python for Beginners 中文 44 集（每集 3–5 分钟，最轻）：https://learn.microsoft.com/zh-cn/shows/intro-to-python-development/
- 尚硅谷 Python 核心基础（讲得细，看到"函数"为止就够今天用）：https://www.bilibili.com/video/BV14a411Z73v/
- B 站有第三方按廖雪峰教程重录的版本（非官方、顺序有调整，以官网原文为准）：https://www.bilibili.com/video/BV1xt411m7VR/

## 今天的验收（抄下来贴屏幕上）

- [ ] `python check.py` 输出 `5/5 通过`
- [ ] `python hello.py` 能打印 6 门成绩的平均分 / 补考情况 / 分数段
- [ ] 生成器版读 10 万行日志跑通，记下耗时（本周第一条可量化数据）
- [ ] `git add . && git commit -m "feat: w1 hello.py 成绩统计"`（今天至少 2 次 commit）

## 卡住的判断标准

- 卡 **30 分钟**：只去看上面对应的那一页，别回头从头读
- 再卡 **30 分钟**：把 `python check.py` 的完整报错贴给我，外加一句话「我以为要做什么、实际发生了什么」
- 不要为了"自己想出来"耗掉一上午——W1 的目标是跑通流程，不是解谜
