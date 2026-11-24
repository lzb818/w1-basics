# w1-basics

Python 环境验证项目 —— 2027 春招求职准备的第 1 个仓库。

## 这是干什么的

搭好 Python 开发环境后，用一段覆盖基础语法的脚本证明「环境真的能跑」，
而不是装完就以为装好了。

脚本覆盖：f-string、list、dict、函数、`if` 分支、`for` 循环、`try/except` 异常处理。

## 环境

| 项 | 版本 |
|---|---|
| Python | 3.12.16 |
| uv | 0.13.9 |
| Git | 2.50.1 |
| VS Code | 1.105.1 |

Python 由 `uv python install 3.12` 安装，不依赖系统 Python，也不需要管理员权限。

## 怎么跑

```bash
# 首次：按 uv.lock 还原依赖
uv sync

# 运行
uv run python hello.py
```

预期输出：

```
你好，同学！Python 环境已跑通。

共 4 门成绩，总分 306，平均 76.5
  第1门：95 分 -> 优秀
  第2门：82 分 -> 良好
  第3门：58 分 -> 不及格
  第4门：71 分 -> 及格

等级统计：{'优秀': 1, '良好': 1, '不及格': 1, '及格': 1}

捕获到预期异常：ZeroDivisionError

[OK] 环境验收通过：解释器、依赖、脚本执行都正常。
```

## 目录

```
.
├── hello.py              # 语法自检脚本
├── pyproject.toml        # 项目元信息与依赖
├── uv.lock               # 依赖锁文件（提交进仓库，保证可复现）
├── .python-version       # 指定 Python 版本
├── .vscode/settings.json # 编辑器配置（解释器路径、保存时格式化）
├── src/w1_basics/        # 包源码目录
└── W1-环境验收.md        # 逐项验收清单
```

## 开发约定

- 依赖用 `uv add <包名>` 添加，不要手工 `pip install`
- `.venv/` 与 `.env` 已在 `.gitignore` 中忽略，不会进仓库
- 提交信息遵循 Conventional Commits（`feat:` / `fix:` / `docs:` / `chore:`）
