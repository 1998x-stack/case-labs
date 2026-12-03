# Case Labs · 沉浸式商业案例实验室

以真实商业问题为起点，通过角色扮演、决策、交互模型与复盘学习战略、谈判、运营和组织能力。独立教学作品，不代表任何商学院官方课程。

## 课程入口

- [课程网站（Pages 启用后）](https://1998x-stack.github.io/case-labs/)
- [CASE LAB 001：中国高铁——市场如何换取能力](cases/001-china-high-speed-rail/index.html)
- PPTX 原始课件将与案例同目录归档；以首页显示的实际可用状态为准。

## 本地开发

Python 3.10+，无需第三方依赖。

```sh
python scripts/build.py
python -m http.server 8000 --directory dist
```

访问 http://localhost:8000/ 。`dist/` 为生成目录，不提交。

## 添加案例

1. 阅读 [AGENTS.md](AGENTS.md)，复制 [templates/case.json](templates/case.json) 到新的 `cases/NNN-slug/case.json`。
2. 放入独立交互网页 `index.html`、可编辑 `slides.pptx`，按需增加 `assets/`；仅使用相对路径。
3. 填写真实来源、教学目标、时长、标签、版本及课件 SHA-256；完成事实核验与模型测试。
4. 执行 `python scripts/build.py --check`，预览生成目录后提交 PR。发布流程自动生成目录及网站，不要手改生成文件。

## GitHub Pages

Settings → Pages → Build and deployment → Source: **GitHub Actions**。推送 main 或手动运行 Pages 工作流；只有构建、部署及真实网址检查成功才能标记已上线。

## 目录

```text
cases/       每个案例独立目录
site/        课程首页模板
templates/   新案例元数据模板
scripts/     构建与验证
.github/     CI 与 Pages 工作流
dist/        生成的站点（忽略）
```

历史证据与课堂假设必须明确区分；不发布无权转载的素材，不添加未经证实的商学院背书。贡献者应先确认素材授权。

## Pi Agent Skill

[.pi/skills/business-case-lab/SKILL.md](.pi/skills/business-case-lab/SKILL.md) encapsulates case research, teaching design, synchronized HTML/PPTX production, artifact QA and authorized Pages publishing. It includes references, a shared blueprint template, evaluation prompts and a standard-library structural validator.

In Pi, invoke `/skill:business-case-lab` (or request a new immersive business case). Run skill unit tests with `python -m unittest discover -s .pi/skills/business-case-lab/scripts -p 'test_*.py'`.
