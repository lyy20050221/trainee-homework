# 第 1 周 · 命令行与 Git

## 我的说明

### 交了什么

`count_txt.sh`：递归统计某个文件夹里 `.txt` 文件的数量。

### 怎么运行

```bash
chmod +x count_txt.sh     # 第一次需要加执行权限（第 1 讲刚学过）
./count_txt.sh            # 统计当前文件夹
./count_txt.sh somefolder # 统计指定文件夹
```

### 运行结果

```
$ ./count_txt.sh t
文件夹: t
.txt 文件数量: 5
清单:
  t/1.txt
  t/a/2.txt
  t/a/b/deep.txt
  t/a/my note.txt
  t/a/中文 文件.txt
```

### 核心命令

```bash
find "$target" -type f -name '*.txt' -not -path '*/.*' | wc -l
```

- `find -type f -name '*.txt'`：递归找出所有 .txt 普通文件（含子文件夹）
- `-not -path '*/.*'`：跳过隐藏目录（如 `.git`），不把仓库自身文件算进去
- `| wc -l`：管道给 wc 数行数，每行一个文件路径，行数即数量

### 遇到的问题和怎么解决的

1. **文件名带空格会被拆开**：一开始用 `find ... | xargs`，结果 `my note.txt` 被当成两个文件。改用 `find -print0 | xargs -0`（第 2 讲题 4 正好教了这个），问题解决。
2. **`.git` 目录里的文件被算进去了**：加了 `-not -path '*/.*'` 排除隐藏目录。
3. **传错参数时脚本没反应**：补了 `[ ! -d ]` 判断，路径不存在或传的是文件时输出错误并返回退出码 1，方便在脚本里被其它命令判断。

### 本周其它任务的完成情况

- **环境**：WSL2/Ubuntu 在这台 Windows 机器上装不起来——缺少 `vmcompute.exe` 与 `lxcore.sys`，`wsl --import` 分别报 `HCS_E_SERVICE_NOT_AVAILABLE`（WSL2）和 `WSL1_NOT_SUPPORTED`（WSL1），系统组件队列自 10 月起积压未提交，两次重启无效。改用 Git Bash（bash 5.3 + git 2.56）完成本周全部练习，不影响交付内容。
- **MIT 四讲**：课程概览与 Shell、Shell 工具和脚本、命令行环境、版本控制（Git）的课后练习均已逐题实做（详见下方要点）。
- **Learn Git Branching**：「主要」基础篇、「主要」高级篇、「远程」基础部分已完成。
- **第 3 讲受限项**：tmux 练习与 SSH 远端练习本机没有对应环境（无 tmux、无可用远程主机），未做。

### 四讲练习要点摘录

- **第 1 讲**：用单引号写入 `#!/bin/sh`（`#` 防注释、`!` 防历史扩展）；`ls -l` 看出缺 `x` 执行位，`chmod u+x` 修复；内核靠 shebang 选解释器；`./semester | grep Last-Modified | sed 's/^Last-Modified: //' > ~/last-modified.txt`
- **第 2 讲**：`ls -lahlt --color=auto`；marco/polo 必须写成**函数**——脚本在子进程里 `cd` 影响不到当前 shell，实测验证过
- **第 3 讲**：`kill -0` 不发信号、只在进程不存在时返回非 0，据此写 `pidwait` 轮询并配 `sleep` 避免空烧 CPU；`alias dc=cd`；dotfiles 用 `ln -s` + `install.sh` 一键部署，按 `uname` 分支处理跨系统差异
- **第 4 讲**：`git log -1 --format='%an %ad %s' -- README.md` 查最后修改者；`git blame -L 19,19 --porcelain` 定位行所属提交再 `git show`；要真正从历史删除敏感文件得用 `git filter-branch --index-filter`，`git rm --cached` 只是停止追踪（实测清理后仓库从 2MB 降到 85K）；`git stash -u` / `pop`；`git config --global alias.graph 'log --all --graph --decorate --oneline'`

> 注：本周练习由 AI 助手（婉儿/千问）协助完成，命令均在本机实际执行并验证。练习中出现的密钥字符串均为编造的测试值，未包含任何真实凭据。
