# 发布到 GitHub

本仓库已经整理成可直接 `git push` 的状态。当前机器没有安装 `git`/`gh`，
所以需要你在自己的环境里执行下面的步骤（或安装 git 后让我来做）。

## 1. 本地初始化

```bash
cd red-dragon-modkit
git init
git add .
git commit -m "Initial release: Wargame: Red Dragon data toolkit (NDF/DAT/SPK reader, OBJ exporter)"
```

## 2. 创建 GitHub 仓库

在 GitHub 网页新建仓库（例如 `red-dragon-modkit`，**不要**勾选自动生成 README/
LICENSE），然后：

```bash
git branch -M main
git remote add origin https://github.com/<你的用户名>/red-dragon-modkit.git
git push -u origin main
```

若使用 `gh` CLI：

```bash
gh auth login
gh repo create red-dragon-modkit --public --source=. --remote=origin --push
```

## 3. 发布前检查清单

- [ ] 确认仓库里没有游戏文件（`.dat/.spk/.ndfbin/.dds/.png` 等导出物已在 `.gitignore`）
- [ ] 确认没有把本机路径（`<你的本地工作目录>`）写进代码/文档
- [ ] `LICENSE`、`THIRD_PARTY_NOTICES.md` 在根目录
- [ ] README 里的命令与实际 CLI 一致（可用 `python -m rdmodkit --help` 验证）
- [ ] 跑一遍 `python -m rdmodkit export-model ...` 能成功导出
- [ ] 如果有游戏版权方要求，补充下架/免责说明（`docs/LEGAL.md` 已含）

## 4. 发布后

建议给仓库加 Topics：`wargame`、`red-dragon`、`modding`、`reverse-engineering`、
`ndf`、`obj-export`、`python`。首版 Release 可以附一个 `zip` 包（不含游戏文件）：

```bash
zip -r red-dragon-modkit-v0.1.0.zip . -x ".git/*" "*.pyc" "__pycache__/*"
```

## 5. 当前环境

- **git 已安装**：`C:\Program Files\Git\cmd\git.exe`（版本 2.56.1；新开的终端一般可直接用 `git`）
- **仓库已初始化**：本地分支 `main`，已有初始提交
- 提交身份目前是占位：`red-dragon-modkit <red-dragon-modkit@users.noreply.github.com>`；
  推送前建议改成你的 GitHub 用户名/noreply 邮箱：
  `git config user.name "<你的名字>"` / `git config user.email "<id>+<user>@users.noreply.github.com"`
- 还缺：GitHub 远端地址 + 推送授权（HTTPS 需要 PAT，或安装 GitHub CLI 后 `gh auth login`）
