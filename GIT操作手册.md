# Git 操作手册（从"保存"到"上传 GitHub"）

> 写给：`D:\dev\w1-basics` 项目
> 用途：搞清楚「文件保存」「git 提交」「上传 GitHub」到底有什么区别，以及每一步在哪个窗口敲什么。
> 读法：第一次从头读一遍（约 15 分钟），以后只查最后一页「速查表」。

---

## 一、先把三个东西分开

新手最大的困惑来自把这三件事混成一件事：

| 你做的动作 | 存在哪 | 谁能看到 | 丢了会怎样 |
|---|---|---|---|
| **Ctrl+S 保存文件** | 你硬盘上的文件本身 | 只有你，只有这一版 | 覆盖了就没了，没有历史 |
| **git commit** | 你项目的 `.git` 文件夹（本地仓库） | 只有你 | 有历史，能回退到任意一次提交 |
| **git push** | GitHub 的服务器 | 全世界（公开仓库） | 电脑坏了也还在 |

打个比方：

- **保存文件** = 在白板上写字，擦了重写，只有当前这一版
- **commit** = 给白板拍一张照片，存进相册，每张都有编号和时间
- **push** = 把相册同步到云盘

**关键：Ctrl+S 不会产生任何历史。** 你改了 100 次、保存了 100 次，git 里还是 0 条记录。只有 `git commit` 才产生一条历史。

---

## 二、四个区域（这是 git 的全部秘密）

```
① 工作区                ② 暂存区               ③ 本地仓库            ④ 远程仓库
D:\dev\w1-basics\       .git/index            .git/objects         github.com
你正在编辑的文件    →    待提交清单        →    提交历史快照     →    lzb818/w1-basics
                   add                  commit               push
```

| 区域 | 是什么 | 怎么进去 | 怎么看出来 |
|---|---|---|---|
| ① 工作区 | 你打开、编辑、保存的那些文件 | 你正常写代码 | 文件管理器里能看到 |
| ② 暂存区 | "这次提交我想包含哪些改动"的清单 | `git add 文件名` | `git status` 里 `Changes to be committed` |
| ③ 本地仓库 | 已存档的历次快照 | `git commit` | `git log` |
| ④ 远程仓库 | GitHub 上的副本 | `git push` | 浏览器打开仓库页面 |

**为什么要有暂存区？** 因为它让你能"挑着提交"：你今天改了 5 个文件，但只想把其中 2 个作为一次提交。`git add` 就是挑的动作。

`git status` 会同时告诉你 ①②③ 的状态，所以它是你最该常用的命令。

---

## 三、你每天只需要这三条

在 VS Code 里按 `Ctrl` + `` ` `` 打开终端（确保提示符是 `PS D:\dev\w1-basics>`），然后：

```
git status
git add .
git commit -m "说明这次改了什么"
```

上传到 GitHub（一天一次就够）：

```
git push
```

**就这么多。** 下面解释每个字。

---

## 四、逐条拆解

### 1. `git status` —— 只看，不改

| 部分 | 含义 |
|---|---|
| `git` | 要运行的程序（版本控制工具） |
| `status` | 动作：报告当前状态 |

输出会分三段，对应三个区域：

```
On branch main                                  ← 你在哪个分支
Your branch is ahead of 'origin/main' by 2 commits.   ← 本地比 GitHub 多 2 个提交

Changes to be committed:                        ← ② 暂存区：已 add，等着 commit
        new file:   lesson1/check.py

Changes not staged for commit:                  ← ① 工作区：改了但没 add
        modified:   hello.py

Untracked files:                                ← ① 工作区：git 从没见过的新文件
        lesson1/README.md
```

三个标记要知道：

| 标记 | 意思 |
|---|---|
| `M` | modified，改过 |
| `A` / `new file` | added，新增且已 add |
| `??` | untracked，全新文件，git 还没追踪 |

### 2. `git add .` —— 把改动放上"传送带"

| 部分 | 含义 |
|---|---|
| `add` | 动作：加入暂存区 |
| `.` | 当前目录下的所有改动（`.` 表示"这里"） |

也可以只加指定文件：`git add hello.py lesson1/check.py`（多个文件用空格隔开）。

**执行后屏幕没有输出**，这是正常的（Unix 传统：成功就不吭声）。想看效果就跑 `git status`。

⚠️ `.` 会把你当前目录下所有改动都加进去，包括你不想要的临时文件。加之前先 `git status` 看一眼。

### 3. `git commit -m "说明"` —— 拍快照存档

| 部分 | 含义 |
|---|---|
| `commit` | 动作：把暂存区的内容打包成一个版本 |
| `-m` | 参数：`-m` = message，后面紧跟说明文字 |
| `"说明"` | 这次提交的文字说明，写给未来的自己看 |

成功会输出：

```
[main 7dcf6a0] feat: score_level 分数分类实现
 1 file changed, 12 insertions(+), 3 deletions(-)
```

`7dcf6a0` 是这次提交的**编号**（哈希），以后可以用 `git show 7dcf6a0` 看它改了什么。

**注意：`commit` 只提交暂存区的东西。** 没 `git add` 的改动不会被提交，会继续留在工作区。

### 4. `git push` —— 传到 GitHub

| 部分 | 含义 |
|---|---|
| `push` | 动作：把本地仓库的新提交推送到远程 |

不带参数时，git 会读你的配置（`origin` = `https://github.com/lzb818/w1-basics.git`，分支 `main`），把本地领先的提交推上去。

成功输出：

```
Enumerating objects: 9, done.
To https://github.com/lzb818/w1-basics.git
   399204d..7dcf6a0  main -> main
```

`399204d..7dcf6a0` = 从旧提交推到新提交，`main -> main` = 本地 main 推到远程 main。

---

## 五、完整演练（照着敲，对照输出）

假设你现在在 `D:\dev\w1-basics`，改完了 `lesson1\hello.py`。

```
git status
```
→ 看到 `modified: lesson1/hello.py`（或 `Untracked`）

```
git add lesson1/hello.py
```
→ 无输出

```
git status
```
→ 变成 `Changes to be committed:  modified: lesson1/hello.py`

```
git commit -m "feat: 补全 hello.py 六个函数"
```
→ `[main a1b2c3d] feat: ...  1 file changed, 20 insertions(+)`

```
git log --oneline -3
```
→
```
a1b2c3d feat: 补全 hello.py 六个函数
7dcf6a0 feat: score_level 分数分类实现
399204d docs: 补全 README
```

```
git push
```
→ `7dcf6a0..a1b2c3d  main -> main`

```
git status
```
→ `Your branch is up to date with 'origin/main'.` + `nothing to commit, working tree clean`

**看到最后这两句，才算真正完成。**

---

## 六、`push` 要登录怎么办

你的远程是 HTTPS 地址（`https://github.com/...`），git 需要凭证。你这台机器配的是 **Git Credential Manager**（`credential.helper=manager`）。

第一次 `push` 会弹出窗口，两条路：

### 路线 A：浏览器登录（推荐，最简单）

1. 弹窗选 **"Sign in with your browser"**
2. 浏览器打开 GitHub，点授权
3. 回到终端，`push` 自动继续

成功后凭证存在 Windows 凭据管理器里，**以后不用再登**。

### 路线 B：用 Personal Access Token（浏览器登录失败时）

1. 打开 https://github.com/settings/tokens → **Generate new token (classic)**
2. 勾选 `repo` 权限，生成，**复制那串 `ghp_...`**（只显示一次）
3. `push` 弹窗时用户名填 GitHub 用户名，**密码栏粘贴 token**（不是账号密码）

> 之前 VS Code 提示 "Your GitHub token is invalid" 就是旧的 token 过期了。VS Code 的 GitHub 扩展和命令行的 git 凭证是两套东西，那个提示不影响 `git push`。

### 路线 C：改用 SSH（以后长期用，一劳永逸）

需要生成密钥并把公钥贴到 GitHub，暂时不必折腾。等 `push` 通了再说。

### push 失败常见报错

| 报错 | 原因 | 处理 |
|---|---|---|
| `Authentication failed` | 密码错 / 用了账号密码而不是 token | 改用 token（路线 B） |
| `remote: Permission denied` | 登录的账号不是 `lzb818` | 清掉凭证重新登录 |
| `failed to push some refs` + `rejected` | GitHub 上有你本地没有的提交 | 先 `git pull --rebase`，再 `push` |
| `Could not resolve host` | 网络/DNS 问题 | 换网络或配代理 |
| 卡住不动 | 弹窗在后台被挡住 | 看任务栏有没有登录窗口 |

---

## 七、最容易犯的 5 个错

### 错 1：把提示符一起复制进去

```
PS D:\dev\w1-basics> git status
```
❌ 整行复制 → PowerShell 把 `PS` 当命令（`ps` 是 `Get-Process` 的别名），报「找不到接受实际参数 git 的位置形式参数」

✅ 只敲 `>` 右边的内容：`git status`

### 错 2：在错误的目录敲 git

```
fatal: not a git repository (or any of the parent directories): .git
```
✅ 先 `cd D:\dev\w1-basics`（`git status` 能正常显示就说明位置对了）

### 错 3：改完文件直接 commit，忘了 add

```
nothing to commit, working tree clean
```
可是你明明改了文件？—— 因为 `add` 漏了。先 `git status` 看 `Changes not staged`，再 `git add .`。

### 错 4：`git commit -m` 忘了引号

```
git commit -m feat: 补全函数
```
→ git 把 `feat:` 当成参数，报错或只记录了 `feat:`。**说明里有空格或中文，必须用英文双引号包住。**

### 错 5：以为 Ctrl+S 就等于提交了

保存只是把内容写进文件；`git status` 里依然显示 `modified`。**必须 add + commit。**

---

## 八、撤销：写错了怎么回去

| 场景 | 命令 | 影响 |
|---|---|---|
| 改坏了，想回到上次提交的样子 | `git restore 文件名` | 丢弃该文件未提交的改动（**不可恢复**） |
| add 错了文件 | `git restore --staged 文件名` | 只从暂存区撤出，改动还在 |
| 刚 commit 完发现说明写错 | `git commit --amend -m "新说明"` | 改最后一次提交（未 push 时用） |
| 想看看某次提交改了什么 | `git show 提交号` | 只读 |
| 想比较两个版本 | `git diff 提交号1 提交号2` | 只读 |

**安全网**：只要 commit 过，就算文件被删了也能 `git restore` 回来。这就是要频繁小步提交的原因。

---

## 九、commit 说明怎么写

你仓库已有的风格是「约定式提交」：

```
<类型>: <做了什么>
```

| 类型 | 用于 |
|---|---|
| `feat:` | 新增功能（新函数、新题目解法） |
| `fix:` | 修 bug |
| `docs:` | 只改文档 |
| `chore:` | 环境、配置、杂项 |
| `test:` | 只加测试 |
| `refactor:` | 重构，行为不变 |

例子：

```
feat: 两数之和（哈希表一次遍历）
fix: average 空列表除零
docs: 补充 W1 学习计划
chore: 加 .gitignore 忽略 .venv
```

判断标准：**一个月后回来看这一行，能不能想起当时干了什么。**

---

## 十、以后每天的固定动作

**写代码前**（确认起点干净）：

```
cd D:\dev\w1-basics
git status
```

**写代码中**：正常保存（Ctrl+S），可以不管 git。

**做完一件事**（一个函数、一道题、一次修改）：

```
git add .
git commit -m "feat: 完成 xxx"
```

**当天收工**：

```
git push
```

**原则：小步快跑。** 一次提交只做一件事，宁可一天提交 5 次小的，也不要憋到周末提交 1 次大的（出了错无法定位，也没法回退到"做题前"的状态）。

---

## 十一、速查表（打印/收藏用）

| 想干什么 | 命令 |
|---|---|
| 看当前状态 | `git status` |
| 看没 add 的改动细节 | `git diff` |
| 看已 add 的改动细节 | `git diff --staged` |
| 加全部改动 | `git add .` |
| 加指定文件 | `git add 文件名` |
| 提交 | `git commit -m "feat: 说明"` |
| 看历史（一行一条） | `git log --oneline` |
| 看最近 5 条 | `git log --oneline -5` |
| 看某次改了什么 | `git show 提交号` |
| 上传 GitHub | `git push` |
| 拉远程更新 | `git pull` |
| 丢弃某文件改动 | `git restore 文件名` |
| 从暂存区撤出 | `git restore --staged 文件名` |
| 改最后一次提交说明 | `git commit --amend -m "新说明"` |
| 看远程地址 | `git remote -v` |
| 看分支和领先情况 | `git branch -vv` |

---

## 十二、一页理解"git 到底存了什么"

每次 `commit`，git 做的是：

1. 把暂存区里每个文件的内容压缩成一个"对象"
2. 用内容的哈希值（如 `7dcf6a0...`）给这个对象命名
3. 写一条"提交记录"，记录：谁、什么时候、说明、指向哪个文件树、上一次提交是谁

所以：

- **相同内容 = 相同哈希 = 只存一份**（git 很省空间）
- **每条提交都指向它的父提交**，串成一条链，这就是"历史"
- **分支只是一个指针**：`main` 指向最新的那条提交；新提交时指针前移

`git log` 就是在沿这条链往回走。`git restore` 就是"把链上某个版本的文件取出来覆盖现在的工作区"。

理解了这一点，就不会再问"提交之后文件在哪"——文件一直在你硬盘上，commit 只是**多存了一份带编号的历史副本**。

---

## 附：你项目当前的状态（2026-11-27 02:30）

```
分支：main，跟踪 origin/main，本地领先 2 个提交（还没 push）
远程：https://github.com/lzb818/w1-basics.git
凭证：Git Credential Manager（credential.helper=manager）
已提交：lesson1/hello.py（7dcf6a0）
待提交：hello.py(M)、lesson1/check.py、lesson1/README.md、lesson1/测试/
```

下一步就是：`git add .` → `git commit -m "..."` → `git push`。
