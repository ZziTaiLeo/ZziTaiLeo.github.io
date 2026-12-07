# ZziTaiLeo 论文系统化学习与知识库

基于 **Quartz + Obsidian 双向链接 + GitHub Actions** 构建的个人学术知识库（在线地址：`https://ZziTaiLeo.github.io`）。

## 目录结构

```text
.
├── content/                  # Quartz 站点内容（可直接作为 Obsidian Vault 打开）
│   ├── index.md              # 首页与近期学习动态
│   ├── plan.md               # 学习计划、阅读队列与复习追踪
│   ├── papers/               # 论文精读、Overview Pipeline 与交互 Q&A 笔记
│   ├── concepts/             # 跨论文核心概念卡片（双向链接与知识图谱节点）
│   └── assets/               # 从论文原文提取的高清架构/管线图
├── skills/
│   └── paper-study-system/   # 配套 Antigravity / Agent Skill（随仓库多端同步）
├── quartz.config.yaml        # Quartz 站点配置
└── .github/workflows/deploy.yml  # 推送 main 后自动构建并部署 GitHub Pages
```

## 多台电脑同步指南

1. **新电脑首次拉取**：
   ```bash
   git clone https://github.com/ZziTaiLeo/ZziTaiLeo.github.io.git
   ```
2. **同步 Skill 到本机 Antigravity**（按需将 `SKILL.md` 中的本地仓库路径调整为当前电脑路径）：
   ```bash
   mkdir -p ~/.gemini/config/skills
   cp -R ./skills/paper-study-system ~/.gemini/config/skills/paper-study-system
   ```
3. **日常更新与发布**：
   - 每次开始前先 `git pull --rebase`
   - 新增或更新笔记后 `git add . && git commit -m "notes: ..." && git push`
   - 无需本地安装 Node / Quartz，GitHub Actions 会在约 1 分钟内自动完成构建并发布到 `https://ZziTaiLeo.github.io`。

## 致谢与参考（Credits & References）

本知识库与配套的 `paper-study-system` 工作流受益并参考了以下开源项目与理念：
- [jackyzha0/quartz](https://github.com/jackyzha0/quartz) & [quartz-community/action](https://github.com/quartz-community/action) — 静态数字花园渲染、双向链接、知识图谱与 GitHub Actions 零环境构建
- [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) — Obsidian 开放 Markdown 规范、YAML Properties 与 Callout 语法
- [AgriciDaniel/claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian) — 基于 Andrej Karpathy 的 LLM Wiki 模式，启发了概念卡片增量编译与 Wiki 健康检查（Lint）流程
