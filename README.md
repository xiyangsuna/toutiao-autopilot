# Toutiao Autopilot · 今日头条自动化运营

> 今日头条日更运营 Skill（实测账本法：选题→出稿→打分→确认发布→台账复盘），适用于 Muse / Codex / Cursor 等 Agent 平台。

## 安装

```bash
npx skills add xiyangsuna/toutiao-autopilot
```

## 一句话

不写观点先行，不写故事套娃；每篇是一本可核对的账：
**1 真实任务 + 1 组真实数字 + 1 踩坑 + 1 可复现步骤 + 1 站队问题，凑不齐不发。**

## 能力

1. **当下灵感选题**：每天先扫 X + 小红书 + 头条热榜当下热门，真实时效新、科技前沿+自己见解；选题五源过四关进池，旧闻不写「最近」。
2. **标题模板**：六簇公式 + 14 个填空模板 + 硬规则（四件套占二、禁震惊体）；话题亮点是核心，没亮点不发。
3. **草稿生成**：每天 5 篇以文章为主（3–4 文章 + 1–2 微头条），短段落空行小标题；可调用 Qoder CLI 等第二模型协同讨论选题与稿件。
4. **配图可视化**：每篇适度配生成图/截图/对比表/短视频，让人共情、容易看进来；纯文字不发，预览截图验收排版不挤。
5. **爆款点打分硬线**：六维打分 + `scripts/score.py` 规则预检，低于 8.5 改稿或放弃，不带病发布。
6. **发布前门禁 A–G**：选题/真实/标题/内容/排版配图/发布/节奏逐项勾选，任一不过不发；官方后台逐条确认、AI 声明。
7. **台账复盘**：展现/点击/完读/评论/收藏/涨粉/收益，14 天判定，一次只改一个变量。
8. **高级模块（黑科技）**：跨平台热度时间差雷达、搜索下拉需求验证、标题 CTR 预检 2.0、封面三图差异度、微头条探针扩写线、打分自校准、时段优化与同题冷却、单变量实验登记、合规哨兵预检（`scripts/precheck_plus.py`）。详见 `skills/toutiao-autopilot/references/advanced-modules.md`。

## 快速开始

对 Agent 说：「按 toutiao-autopilot 出今天的稿」→ 选题池 → 1 文章+2 微头条草稿 → 打分 → 你确认 → 官方后台定时发布 → 次日复盘。

规则预检：

```bash
python3 scripts/score.py --title "做网站第 1 天就卡了 4 小时，问题不在代码" --file examples/sample-draft.md
python3 scripts/precheck_plus.py --title "做网站第 1 天就卡了 4 小时，问题不在代码" --file examples/sample-draft.md
```

## 展示页

`docs/index.html`：公式、流水线、核心能力、高级模块、门禁与合规边界的单页展示（GitHub Pages 启用后可在线打开）。

## 目录

```text
skills/toutiao-autopilot/SKILL.md        # 技能入口
skills/toutiao-autopilot/references/     # 标题模板 / 高级模块（黑科技）
scripts/score.py                         # 爆款点规则预检
scripts/precheck_plus.py                 # 合规哨兵预检（M9）
docs/index.html                          # 展示页
docs/github-audit.md                     # GitHub 同类项目审计与借鉴决策
examples/sample-draft.md                 # 示例草稿
tests/test_score.py                      # 测试
CHANGELOG.md                             # 变更记录
```

## 合规边界

发布走今日头条官方创作者后台，逐条经账号本人确认，每篇勾选 AI 声明。不提供 cookie 提取、协议发布、批量刷量、搬运洗稿。收益数字引用须标作者自述未验证。

## License

MIT
