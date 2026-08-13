# 小红书接广选题（zhong-xhs-ad-topic-selection）

面向小红书科技/AI 赛道自媒体博主的「接广导向」选题技能：通过嗅探广告主投放信号、按三大思路批量生成选题、在行业大会节点主动释放信号，帮助博主稳定获得广告客户与合作机会。

> 方法论基于 @Linkc 的小红书 AI 赛道接广实操工作流提炼（3 个月变现 10w+ 的复利闭环）。

## 核心思路

与普通追流量不同，本技能一切内容围绕**广告主需求**展开：账号定位「接广专用」，让广告主在投放窗口期看到你并主动建联。核心闭环：

1. **嗅探广告主需求**：用新红等投放数据工具监测阿里、字节、腾讯及头部 AI 公司的商业投放趋势，提前 1–2 个月预判商业热点。
2. **三大思路选题**：直接产品攻略（2–3 条）、海外竞品对比（1–2 条）、场景化内容（1–2 条），每月至少 5–8 条。
3. **主动信号释放**：在 WAIC、世界机器人大会等节点前 1 个月，用 AI 筛选有投放意愿的参展公司，制作「行业点评 + 多公司曝光」深度内容。
4. **高价值信号筛选**：六维标准（投放活跃度、预算体量、产品匹配度、时间窗口、商业意图、可触达性），只盯 Top 5–8 个真正有预算、有时间窗口的广告主。
5. **ROI 量化**：用 CPE/CPM/ROAS 把内容价值转成广告主能买单的数字，提高续约率与报价空间。

## 安装

```bash
git clone https://github.com/jiamizhongshifu/zhong-xhs-ad-topic-selection.git ~/.codex/skills/zhong-xhs-ad-topic-selection
```

或手动将仓库内容放到 `~/.codex/skills/zhong-xhs-ad-topic-selection/`，然后新开一个 Codex 对话即可自动发现。

## 使用方法

直接对 Codex 说：

- 「用小红书接广选题帮我做本月选题计划」
- 「帮我筛选这个月的高价值广告主信号」
- 「生成下个月大会节点的内容方案」

触发词：小红书选题、接广、广告主、商业合作、AI 赛道内容规划、月度选题计划、投放趋势分析、广告主信号筛选、ROI 量化、合作报价。

## 月度运营看板

技能附带一个自包含 HTML 看板，用于展示统计数据、选题结果和行业事件日历（大会 / 参展名单 / 产品动态 / 投放窗口）：

```bash
cd ~/.codex/skills/zhong-xhs-ad-topic-selection
python3 scripts/generate_dashboard.py --output dashboard.html
```

生成后直接用浏览器打开 `dashboard.html` 即可。看板数据来自三处：

- `assets/advertiser-signal-tracker.csv` — 广告主信号记录表
- `assets/monthly-topic-plan.md` — 当月选题计划（含月末复盘统计）
- `assets/calendar-events.json` — 行业事件日历，每月把大会时间、参展名单、产品动态、投放窗口按 `{"date":"YYYY-MM-DD","type":"大会|参展|产品动态|投放窗口","title":"...","detail":"..."}` 结构追加

生成脚本支持 `--month`（基准月份）、`--stats`（合作统计覆盖）、`--tracker/--topics/--events/--template`（自定义数据源）等参数，详见 `scripts/generate_dashboard.py`。也可直接打开 `assets/dashboard-template.html` 预览，手动编辑其中的 JSON 数据。

## 文件结构

```text
zhong-xhs-ad-topic-selection/
├── SKILL.md                         # 核心工作流（5 步闭环）
├── agents/openai.yaml               # UI 元数据
├── scripts/
│   └── generate_dashboard.py        # 生成月度运营看板
├── references/
│   ├── monthly-sop.md               # 每月可打勾的执行清单
│   ├── signal-filtering.md          # 六维高价值信号筛选 SOP
│   └── roi-quantification.md        # 广告主 ROI 量化与结案报告
└── assets/
    ├── advertiser-signal-tracker.csv  # 广告主信号记录表模板
    ├── monthly-topic-plan.md          # 月度选题计划模板
    ├── calendar-events.json           # 行业事件日历（大会/参展/产品动态/投放窗口）
    └── dashboard-template.html        # 看板模板（含示例数据，可手动编辑）
```

## 适用场景与局限

- 当前核心场景为科技-AI 赛道；切换到其他垂直赛道时，替换关键词清单与产品示例即可复用。
- 新红、闲鱼共享账号、蒲公英后台属于外部工具，需使用者自行登录操作；技能负责给出可执行的流程与模板。
- 大会时间、参展名单、产品动态每月都在变化，发布前请以实时信息为准。

## License

MIT
