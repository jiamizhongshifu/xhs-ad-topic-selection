---
name: zhong-xhs-ad-topic-selection
description: 为小红书科技/AI赛道自媒体博主生成"接广导向"的选题方案与执行闭环，帮助其稳定获得广告客户与合作机会。核心能力：(1) 嗅探广告主投放信号（新红等投放数据工具监测、行业大会参展名单、付费咨询与线下社交）；(2) 按直接产品攻略/海外竞品对比/场景化内容三大思路批量生成选题并排期；(3) 用六维标准筛选高价值广告主信号（投放活跃度、预算体量、产品匹配度、时间窗口、商业意图、可触达性）；(4) 量化合作ROI用于报价谈判与结案报告。当用户提到小红书选题、接广、广告主、商业合作、AI赛道内容规划、月度选题计划、投放趋势分析、广告主信号筛选、ROI量化、合作报价、WAIC/机器人大会节点内容时使用。
---

# 小红书接广选题

## 目标与定位前提

- 账号商业定位必须是"接广"：一切内容围绕广告主需求展开，而非普通用户兴趣。
- 在 AI 等周期不明确、格局不稳定的赛道，广告主需求 ≈ 行业需求。
- 最终目标不是单纯涨粉，而是让广告主在投放窗口期看到你并主动建联。

## 何时读取哪些文件

- 生成月度选题计划、执行清单、月末复盘 → [references/monthly-sop.md](references/monthly-sop.md)
- 筛选与打分广告主信号、大会名单 AI 二次筛选 → [references/signal-filtering.md](references/signal-filtering.md)
- 报价谈判、合作追踪、结案报告、ROI 量化 → [references/roi-quantification.md](references/roi-quantification.md)
- 输出「广告主信号」记录表 → [assets/advertiser-signal-tracker.csv](assets/advertiser-signal-tracker.csv)
- 输出当月选题计划 → [assets/monthly-topic-plan.md](assets/monthly-topic-plan.md)
- 维护大会/参展名单/产品动态/投放窗口日历事件 → [assets/calendar-events.json](assets/calendar-events.json)
- 生成月度运营看板 → 运行 [scripts/generate_dashboard.py](scripts/generate_dashboard.py)，读取信号记录表、选题计划、日历事件，输出 dashboard.html
- 看板模板（可直接打开预览，含示例数据）→ [assets/dashboard-template.html](assets/dashboard-template.html)

## 核心工作流（每月闭环）

按顺序执行以下 5 步；涉及细节时读取对应 references。

### Step 1 嗅探广告主需求

1. 登录投放数据工具（新红或同类品牌跟踪平台），查看阿里、字节、腾讯及头部 AI 公司近 30 天投放数据，对比近 90 天趋势。
2. 记录未来 1–2 个月可能有投放的产品/品牌，标注优先级：高（明确投放迹象）/中（潜在）/低。
3. 控制成本：不直接订阅，去闲鱼找共享账号或试用账号。
4. 频率：2026 年起每月一次；目标是提前 1–2 个月预判商业热点与投放方向。
5. 辅助视角（可选）：关注少量品牌方、代理公司视角的博主，了解竞争对手。

筛选标准与打分细节见 [signal-filtering.md](references/signal-filtering.md)。

### Step 2 选题生成与内容布局

针对高/中优先级信号，立即按三大思路生成选题：

- **直接产品攻略**：主题直接覆盖产品名（如 workbuddy、千问工作、TRAE Work）。信号最强、最直接，但竞争激烈。计划 2–3 条。
- **海外竞品对比**：覆盖 Claude CoWork、Codex、Manus 等海外同类产品。用户群体与国内广告主目标客户高度重合，具备传播价值。计划 1–2 条。
- **场景化内容**：不点名产品但高度相关（如白领办公痛点、职场效率）。第一波热点红利难吃到，但精细化传播阶段容易被广告主主动邀约。计划 1–2 条。

汇总当月至少 5–8 条选题，排布发布日历。用 [monthly-topic-plan.md](assets/monthly-topic-plan.md) 输出计划。

### Step 3 主动信号释放（按行业节点执行）

1. 提前 30 天关注大型行业大会（WAIC、世界机器人大会等）。
2. 大会前用 AI 筛选有投放意愿的参展公司名单（提示词见 [signal-filtering.md](references/signal-filtering.md)）。
3. 制作 1 条「行业点评 + 多公司曝光」深度内容：系统梳理当下热门问题，尽可能曝光有投放意愿的公司。
4. 时机把控：在大会前 1 个月发布，让即将投放的公司看到内容并提前建联。
5. 发布后同步到广告主信号记录表，记录曝光公司。

### Step 4 补充情报渠道（每季度一次）

- 付费咨询：找 1 位行业内人士做 1–2 小时访谈（预算 1–2 千元），提前获知半年后真实趋势。
- 线下社交：参加至少 1 场科技厂商活动，加品牌/业务同学微信，持续积累人脉与一手信息。

### Step 5 执行与复盘闭环（每月最后一天）

1. 检查当月内容是否全部按三大思路发布。
2. 统计广告咨询数、建联数、实际合作数。
3. 复盘哪些选题带来了广告主，下月调整优先级。
4. 更新广告主信号记录表，准备下月循环。
5. 更新看板：把本月「大会时间 / 参展名单 / 产品动态 / 投放窗口」补充进 calendar-events.json，重新运行 generate_dashboard.py 生成当月 dashboard.html。

## 月度运营看板

每月更新一次，用于把统计数据、选题结果和行业日历集中可视化：

1. 维护 [calendar-events.json](assets/calendar-events.json)：按 `{"date":"YYYY-MM-DD","type":"大会|参展|产品动态|投放窗口","title":"...","detail":"..."}` 结构追加当月事件；支持 `endDate` 表示多日事件。
2. 运行 `python3 scripts/generate_dashboard.py --output dashboard.html`（可选参数 `--tracker/--topics/--events/--month`），脚本解析信号记录表、选题计划和日历事件，注入模板后输出自包含 HTML。
3. 用浏览器打开 dashboard.html 查看 KPI 统计、三大思路选题分布、广告主信号表、选题结果表和月历（可切换月份、按事件类型筛选）。
4. 也可直接打开 dashboard-template.html 预览效果；模板内含示例数据，可手动编辑 `<script id="dashboard-data">` 中的 JSON。

## 执行原则

- 每月固定 1 日启动，3 日内完成选题规划。
- 成本极低（共享账号 + 坚持），可操作性强，关键在于坚持。
- 只盯真正有预算、有需求、时间窗口匹配的广告主，过滤噪音。
- 坚持 3 个月以上可形成稳定获客节奏。
