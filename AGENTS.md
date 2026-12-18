# AGENTS.md

本文件为在此仓库工作的 AI Coding Agent 提供协作与提交流程约定。

## 远端仓库约定（Remotes）

- `origin`（主远端）：`git@github.com:dinglevin/minimind.git`，所有个人学习分支、代码修改与推送均面向 `origin`。
- `upstream`（上游仓库）：`https://github.com/jingyaogong/minimind.git`，仅用于同步上游更新（`git fetch upstream`），不向 `upstream` 推送。

## Git 提交与推送（必须遵守）

- 涉及代码推送时统一使用 `git_remote_push`（包括提交并推送新改动，以及推送已有本地提交），禁止直接执行本地 `git push`。
- 非交互式 Shell 未自动加载该函数时，在仓库根目录按如下方式调用：

  ```bash
  source /Users/dinglevin/code/levin-github/levin-misc/host_env/common/common.sh
  git_remote_push "提交说明"   # 有未提交变更：自动 git add . -> commit -> 远端 push -> 本地 git pull --ff-only
  git_remote_push             # 无未提交变更：直接将本地已有提交推送至远端当前跟踪分支
  ```

- **调用前检查**：`git_remote_push` 内部会自动执行 `git add .`。执行前必须通过 `git status --short` 与 `git diff --check` 检查工作区，确保不包含无关改动、IDE 目录、训练产物（`checkpoints/`、`out/`、`*.pth`）或数据集文件（`dataset/*.jsonl`）。
- 推送前确认当前分支已正确关联 `origin` 跟踪分支（`git branch -vv`），因为远端推送阶段执行无参 `git push`。
- 若 `git_remote_push` 执行失败，直接排查并报告该脚本链路（OSS / SSH / 跟踪分支配置）问题，不得回退为本地 `git push`。
- 仅在用户明确要求提交或推送时调用 `git_remote_push`，日常修改代码后不自动推送。

## 开发与验证提示

- 仓库核心模块（`model/`、`dataset/`、`trainer/`）采用原生 PyTorch 从零实现，修改或扩展训练代码时保持直接、透明的实现风格，避免引入黑盒高层封装。
- `trainer/` 下脚本的默认路径参数（如 `../dataset`、`../out`、`../checkpoints`）相对于 `trainer/` 目录定义；从仓库根目录执行时需显式传入路径参数或切换至 `trainer/` 目录运行。
