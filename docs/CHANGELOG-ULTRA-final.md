# CHANGELOG — TOW-UPPER-ULTRA

> 任务：**去玩具化视觉重构**（Phase A.5 前端增强）
> 版本：**Tianora FG FRIA 1 Aether**　日期：2026-10-05
> 范围：仅前端（HTML / CSS / i18n / 文档）。未改动后端、未改动四语切换机制、未删除任何历史 i18n key 名、未改动页脚三行结构。

## 变更清单

| 编号 | 类型 | 文件 | 描述 |
|---|---|---|---|
| U-001 | 重构 | `frontend/index.html` | 首页由「公告列表 + 三张 emoji 卡片」重建为真实门户：官方横幅条 → 紧急公告 + 公告轮播 → Part I 服务入口 → 数据条 → Part II 快速查询 → Part III FAQ → Part IV 关于 → 完整页脚（106 行 → 318 行） |
| U-002 | 新增 | `frontend/index.html` | 官方横幅条：机关名 + `VIRTUAL / FICTIONAL` 标记 + 服务状态指示点（脉冲动画）+ 系统日期（`<time id="bannerDate">`，内联脚本写入 ISO 日期）；原含 AI 生成国家象征 SVG，已由 TOW-UPPER-ULTRA-FIX 删除并留占位 |
| U-003 | 新增 | `frontend/index.html` | 公告区：紧急公告置顶（红色告警三角 SVG + URGENT 徽标）+ 4 条公告轮播（上一条 / 暂停 / 下一条 / 指示点，6 秒自动切换，悬停与聚焦暂停，`prefers-reduced-motion` 下不自动播放） |
| U-004 | 新增 | `frontend/index.html` | 服务入口卡增强：状态徽标（受理中 / 仅供查阅）、办理时长与材料份数元信息行、卡片悬停金色扫光 |
| U-005 | 新增 | `frontend/index.html` | 数据条：可办理服务 3 / 标准办理时限 3 工作日 / 支持语言 4 / 辖区数量 6 |
| U-006 | 新增 | `frontend/index.html` | 快速查询：编号正则校验 `^TIA-(ENTRY-\|UPDATE-)?\d{4}-\d{6}$`，通过后跳转 `query.html?tracking=…` |
| U-007 | 新增 | `frontend/index.html` | FAQ 三问三答（Q / A 悬挂标记）+ 「查看全部」入口；关于区（正文）+ 「了解更多」入口 |
| U-008 | 新增 | `frontend/faq.html` | 新页面：常见问题 5 问 5 答 + 虚构声明引文块 |
| U-009 | 新增 | `frontend/about.html` | 新页面：§ 1 项目目的 / § 2 组织架构 / § 3 服务范围 + 虚构声明引文块 |
| U-010 | 新增 | `frontend/accessibility.html` | 新页面：§ 1 键盘操作 / § 2 表单报错 / § 3 语言 + 虚构声明引文块 |
| U-011 | 修改 | `frontend/query.html` | 支持 `?tracking=` 预填并自动执行查询，承接首页快速查询跳转 |
| U-012 | 修改 | 11 页 `*.html` | 语言切换按钮 `🌐` + `▾` → 内联 SVG（球体图标 + 折角箭头），并统一为单行写法使 11 页 header 完全一致 |
| U-013 | 修改 | 11 页 `*.html` | 页脚升级：新增三栏信息区（信息导航 / 服务时间 · 联系电话 · 办公地址 / 法条依据 · 无障碍声明 · 档案编号 · 生效日期 · 版本）；原有三行 `disclaimer` + 双 copyright 原样保留 |
| U-014 | 修改 | `frontend/register.html` | 三张入口卡 emoji `✈️ / 🔄 / 📄` → 内联 SVG（送达 / 循环 / 文档） |
| U-015 | 修改 | `frontend/apply.html` | 三张类型卡 emoji `🏖 / 💼 / 🏛` → 内联 SVG（日照 / 公文包 / 立柱） |
| U-016 | 新增 | `frontend/css/style.css` | 内联图标基线 `.ico / .ico-xs / .ico-lg / .ico-alert`（`currentColor` 描边）、`.sr-only` 读屏专用类 |
| U-017 | 新增（已删除） | `frontend/css/style.css` | 虚构国徽 SVG 配套样式（5 个类）—— TOW-UPPER-ULTRA-FIX 已删除，改为占位注释 |
| U-018 | 新增 | `frontend/css/style.css` | 官方横幅条 `.portal-banner` 全套（品牌区 / 状态点脉冲 `statusPulse` / 分隔线 / 日期） |
| U-019 | 新增 | `frontend/css/style.css` | 分区标题 `.section-head`（前置金线 + 后置渐隐线）、`.section-head-text` |
| U-020 | 新增 | `frontend/css/style.css` | 公告区：`.notice-panel / .notice-urgent / .notice-tag-urgent / .notice-carousel / .notice-slide / .notice-btn / .notice-dots / .notice-dot` |
| U-021 | 新增 | `frontend/css/style.css` | 服务卡增强：`.entry-badge / .entry-badge-open / .entry-badge-ref / .entry-meta`；金色扫光 `cardSweep` |
| U-022 | 新增 | `frontend/css/style.css` | 数据条 `.stat-strip / .stat-cell / .stat-value / .stat-label` |
| U-023 | 新增 | `frontend/css/style.css` | 快速查询 `.quick-form / .quick-input`；FAQ `.faq-list / .faq-item / .faq-q / .faq-a`（Q / A 悬挂标记）；关于区 `.about-grid / .about-text` |
| U-024 | 新增 | `frontend/css/style.css` | 内容页排版层次 `.content-block / .content-subhead / .content-body / .notice-quote` |
| U-025 | 新增 | `frontend/css/style.css` | 表单字段编号：`counter-reset: fieldno` + `.form-group > .form-label::before { content: 'F-' counter(fieldno, decimal-leading-zero) }` |
| U-026 | 新增（已删除） | `frontend/css/style.css` | 受理凭证纹样（双层旋转虚线圆环）—— TOW-UPPER-ULTRA-FIX 已删除，改为占位注释 |
| U-027 | 新增 | `frontend/css/style.css` | 微交互：`.btn:active` 按压位移、`:focus-visible` 金色辉光、`.form-input:focus` 聚焦辉光、`.step-panel` 步骤入场 `stepIn`、`prefers-reduced-motion` 全局降级 |
| U-028 | 新增 | `frontend/css/style.css` | 页脚信息区 `.footer-info / .footer-col / .footer-col-title / .footer-col-text / .footer-links / .footer-meta-list` + 768 / 1024 断点 |
| U-029 | 新增 | `frontend/css/style.css` | `@media print`：白底深棕文字、隐藏装饰与交互控件、公告全部展开、卡片 `break-inside: avoid` |
| U-030 | 新增 | `frontend/css/style.css` | 补齐 `.footer-col`（列基线）定义（原国徽盾面底色规则已由 TOW-UPPER-ULTRA-FIX 删除） |
| U-031 | 修改 | `frontend/locales/{en,zh-CN,zh-TW,ja}.json` | 新增 94 个 key（206 → 300）：`portal.*` 36、`footer.*` 24、`faqpage.*` 13、`about.*` 9、`a11y.*` 9、`announcement.*` 2、`entry.*.meta` 3 |
| U-032 | 重新生成 | `frontend/js/i18n.js` | 内联 `FALLBACK` 由脚本从四份 json 重新注入，四语零差异 |
| U-033 | 新增 | `docs/CHANGELOG-ULTRA-final.md` | 本文件 |
| U-034 | 修改 | `docs/TASKS-final.md` | `TOW-UPPER-ULTRA` 由待办转为已完成；当前阶段更新为 Phase A.5 已完成（11 页） |
| U-035 | 修改 | `docs/PROJECT_STATE-final.md` | 当前状态、文件清单（新增 3 页 + CHANGELOG-ULTRA-final.md）、key 数 206 → 300、新增「图标：零 emoji / 内联 SVG」约定、最后更新标记 |

## TOW-UPPER-ULTRA-FIX 修正记录

> 发起人已持有真实虚拟国徽与印章素材，AI 生成版本全部删除并留占位。

| 编号 | 类型 | 文件 | 描述 |
|---|---|---|---|
| F-001 | 删除 | `frontend/index.html` | 横幅条 `.banner-brand` 内国徽 SVG → 占位注释（任务书指定文案） |
| F-002 | 删除 | `frontend/index.html` | Part IV 关于区 `.about-grid` 内国徽 SVG → 同上占位注释 |
| F-003 | 删除 | `frontend/css/style.css` | 国徽相关 6 个样式类 → 占位注释（任务书指定文案） |
| F-004 | 删除 | `frontend/css/style.css` | 受理凭证纹样（`.receipt-card::before` / `::after` 双层旋转虚线圆环及配套 `position: relative`）→ 占位注释（任务书指定文案） |
| F-005 | 删除 | `frontend/css/style.css` | `@media print` 选择器中的国徽类引用移除 |
| F-006 | 删除 | `frontend/locales/*.json` ×4 | 仅用于国徽的 key 1 个，四语全删（300 → 299 key） |
| F-007 | 重新生成 | `frontend/js/i18n.js` | 内联 FALLBACK 同步，四语零差异 |
| F-008 | 修复 | `frontend/css/style.css` | `.ico` 图标描边基线重写：父级与直接子元素一并声明 `fill: none; stroke: currentColor`；`stroke-width` 1.6 → 1.5；`.ico-xs / .ico-lg` 变体同步补齐子元素规则 |
| F-009 | 修改 | `docs/CHANGELOG-ULTRA-final.md` | U-002 / U-007 / U-017 / U-026 / U-030 描述同步；新增本节 |
| F-010 | 修改 | `docs/PROJECT_STATE-final.md` / `docs/TASKS-final.md` | key 数 300 → 299；新增 TOW-UPPER-ULTRA-FIX 完成标记 |

## 未触碰的红区（逐项确认）

| 红区 | 状态 |
|---|---|
| 四语切换机制（`#langBtn` / `#langMenu` / `#langLabel` / `localStorage["tianora.lang"]`） | 未改动 |
| 历史 i18n key 名 | 未删除；本任务新增的 `portal.notice.label` 因未被采用而移除（非历史 key） |
| 页脚三行结构（`disclaimer` + 双 copyright） | 原样保留，信息区为新增前置块 |
| 大标题四语常显且无 `data-i18n` | 未改动 |
| 四处 `// TODO TCW-001` 契约注释 | 未改动 |
| localStorage 结构与键名 | 未改动 |
| 所有 `<script src>` 引用 | 未改动（无新增外链脚本，仅 index 新增一段内联脚本） |
| 8 条页面路径与链路 | 未改动；新增 3 页并挂入首页与页脚导航 |
| `VIRTUAL / FICTIONAL` 声明 | 未删除，且在横幅条与 3 个新页中新增出现位置 |
