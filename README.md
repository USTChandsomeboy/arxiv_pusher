# Arxiv Daily Pusher (React Version)

这是一个基于 Python (FastAPI) 和 React (Vite) 的每日 Arxiv 论文推送工具。
它可以帮助你每天自动跟踪 CV, CL, RO 等领域的最新论文，并利用 AI 生成中文解读。

## 技术栈

- **Backend**: Python, FastAPI, Arxiv API, OpenAI API
- **Frontend**: React, Vite, Tailwind CSS, Framer Motion

## 目录结构

```
arxiv_pusher/
├── backend/           # FastAPI 后端服务
│   ├── main.py
│   └── ...
└── frontend/          # React 前端项目
    ├── src/
    ├── package.json
    └── ...
```

## 快速开始

### 1. 后端环境准备

```bash
cd backend
pip install -r requirements.txt

# 设置 API Key (必须，否则无法生成 AI 解读)
export OPENAI_API_KEY="sk-..."
```

启动后端 API 服务：

```bash
python main.py
```
此时后端运行在 `http://localhost:8000` (仅 API)。

### 2. 前端环境准备

需要 Node.js 环境。

```bash
cd frontend
npm install
```

启动前端开发服务器：

```bash
npm run dev
```

此时前端运行在 `http://localhost:5173`。
打开浏览器访问此地址即可。

### 3. (可选) 构建生产版本

如果你想通过 Python 后端直接提供前端页面服务：

```bash
cd frontend
npm run build
```
构建完成后，生成的 `dist` 目录会被后端自动识别。此时访问 `http://localhost:8000` 即可看到完整应用。

## 功能特性

- **每日筛选**: 点击 "Showing Today" 可仅查看今日发布的论文。
- **AI 深度解读**: 每篇论文包含 "AI Insight" 侧边栏，提供中文核心摘要。
- **美观交互**: 使用 Framer Motion 实现丝滑的卡片加载和展开动画。
