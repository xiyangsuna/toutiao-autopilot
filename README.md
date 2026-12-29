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

1. **选题五源**：真实工作 / 价格规则变化 / 评论区搜索词 / 热榜落地刀 / 爆款结构拆解，过四关进池。
2. **标题模板**：六簇公式 + 14 个填空模板 + 硬规则（四件套占二、禁震惊体）。
3. **草稿生成**：文章实测报告体（1000–1500 字）+ 微头条（200–300 字），每天 1+2。
4. **爆款点打分**：六维打分 + `scripts/score.py` 规则预检，参照线 8.5。
5. **发布清单**：官方后台、逐条确认、AI 声明、三图封面；不用 cookie 偷登/协议绕过/搬运。
6. **台账复盘**：展现/点击/完读/评论/收藏/涨粉/收益，14 天判定，一次只改一个变量。

## 快速开始

对 Agent 说：「按 toutiao-autopilot 出今天的稿」→ 选题池 → 1 文章+2 微头条草稿 → 打分 → 你确认 → 官方后台定时发布 → 次日复盘。

规则预检：

```bash
python3 scripts/score.py --title "做网站第 1 天就卡了 4 小时，问题不在代码" --file examples/sample-draft.md
```

## 目录

```text
skills/toutiao-autopilot/SKILL.md        # 技能入口
skills/toutiao-autopilot/references/     # 标题模板 / 方法论摘要
scripts/score.py                         # 爆款点规则预检
docs/github-audit.md                     # GitHub 同类项目审计与借鉴决策
examples/sample-draft.md                 # 示例草稿
tests/test_score.py                      # 测试
```

## 合规边界

发布走今日头条官方创作者后台，逐条经账号本人确认，每篇勾选 AI 声明。不提供 cookie 提取、协议发布、批量刷量、搬运洗稿。收益数字引用须标作者自述未验证。

## License

MIT
