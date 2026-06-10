# 未央映像局 / Weiyang Vision Studio — GitHub 部署说明

## 1. 项目说明

| 项目 | 详情 |
|------|------|
| 项目名 | 未央映像局 / Weiyang Vision Studio |
| 类型 | Vite + React + TypeScript 静态官网 |
| 前端目录 | `web/` |
| 构建产物 | `web/dist/` |
| 本地开发端口 | 5174 |
| 路由 | 8 页面 SPA (react-router-dom) |
| 样式 | 暗黑电影风格，金色强调色 (#C89B3C) |

## 2. GitHub 新建仓库

在 GitHub 网页上操作：

1. 点击右上角 **+** → **New repository**
2. **Repository name**: `weiyang-vision-studio`
3. **Visibility**: Public（推荐）或 Private
4. ⚠️ **不要**勾选 "Add a README file"
5. ⚠️ **不要**勾选 "Add .gitignore"
6. ⚠️ **不要**勾选 "Choose a license"
7. 点击 **Create repository**

创建后你会得到一个 URL，类似：
```
https://github.com/TheFinalDreamer/weiyang-vision-studio.git
```

## 3. 本地初始化 Git

在 PowerShell / CMD 中执行：

```bash
cd /d D:\AIDouyinVideoAccount\AI_Douyin_Video_Account

# 初始化（如果尚未执行）
git init

# 添加所有文件（.gitignore 已配置，会自动排除 node_modules / dist / .venv 等）
git add .

# 查看将要提交的文件
git status

# 提交
git commit -m "init: weiyang vision studio"
```

## 4. 绑定远程仓库并推送

```bash
# 添加 remote（替换为你的仓库 URL）
git remote add origin https://github.com/TheFinalDreamer/weiyang-vision-studio.git

# 设置主分支名为 main
git branch -M main

# 推送
git push -u origin main
```

> 如果 `git remote add` 报错 "origin already exists"：
> ```bash
> git remote -v          # 查看当前 remote
> git remote remove origin   # 删除错误的 origin
> git remote add origin https://github.com/TheFinalDreamer/weiyang-vision-studio.git  # 重新添加
> ```

## 5. Vercel 部署配置

| 配置项 | 值 |
|--------|-----|
| Framework Preset | **Vite** |
| Root Directory | `web` |
| Install Command | `npm install` |
| Build Command | `npm run build` |
| Output Directory | `dist` |

Vercel 会自动检测 Vite 项目，通常只需要在 Import 仓库后手动设置 **Root Directory** 为 `web`。

## 6. Cloudflare Pages 部署配置

| 配置项 | 值 |
|--------|-----|
| Root Directory | `web` |
| Build command | `npm run build` |
| Build output directory | `dist` |
| Node.js version | 20 或 22 |

Cloudflare Pages 需要在 Dashboard → Workers & Pages → Create → Pages → Connect to Git 中配置。

## 7. GitHub Pages 方案

> 不推荐优先使用 GitHub Pages。Vite 项目部署 GitHub Pages 需要：
> - 在 `vite.config.ts` 中设置 `base: '/weiyang-vision-studio/'`
> - 配置 GitHub Actions 自动构建部署
> - 或使用 `gh-pages` 包手动部署
>
> **推荐优先使用 Vercel 或 Cloudflare Pages**，零配置且自动 HTTPS。

## 8. 后续更新流程

```bash
# 修改代码后
git add .
git commit -m "描述你的改动"
git push

# Vercel / Cloudflare Pages 会自动检测推送并重新部署
```
