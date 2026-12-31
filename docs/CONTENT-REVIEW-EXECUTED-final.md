# CONTENT REVIEW · 执行记录

> **归档历史快照（非当前操作指南）**：本文保留旧阶段记录，其中流程、文件清单、部署状态和安全描述可能已过时。当前事实以仓库根目录 `README.md` 与 `docs/SECURITY.md` 为准。历史演示口令和个人联系信息已脱敏。

> **VIRTUAL / FICTIONAL** — 本项目为虚构世界技术演示，不代表任何真实政府或机构。
> 建立任务：**TOW-CHANGE-001** · 执行日期：2026-10-06 · 消费源：`docs/CONTENT-REVIEW-final.md`
> 本文只记录「做了什么 / 推迟什么 / 还有什么矛盾」，不重复清单正文。

---

## 1 · 本轮已执行

### 1.1 A · 四语 json 文案替换（B-1 ~ B-10）

| # | 项 | key / 位置 | 结果 |
|---|---|---|---|
| A-1 | 首页「关于本门户」正文 | `portal.about.text` | 四语替换，「宣安」英文固定 Senar |
| A-2 | About §1 项目目的 | `about.sec1.text` | 复用 A-1 全文，四语同步 |
| A-3 | About §2 组织架构 | `about.sec2.text` | 四语替换（大明帝国 → 2019 建国 → 2023 改元；众和主义 / 共生主义；1581 万 km²、5 亿 3000 万；60 州 / 72 加盟国 / 6 特别试验区 / 2 道 / 2 特别行政区） |
| A-4 | About §3 服务范围 | `about.sec3.text` | 四语替换 |
| A-5 | FAQ 第 3 问 | `faqpage.q3` / `faqpage.a3` | 四语替换（联邦制 + 特殊辖区跳转说明） |
| A-6 | 日期 | `index.html` 五处 `<time>` + `footer.effective.value` | 紧急 2026-09-28；公告 1~4 = 10-11 / 10-12 / 10-13 / 10-14；页脚生效 2026-10-10；`bannerDate` 保持动态 |
| A-7 | 地址 / 邮箱 / 服务时间 | `footer.address.value` / `footer.contact.value` / `footer.hours.value` | 地址四语（英文含 No. 233 North Fog Avenue …）；联系方式四语统一 `[redacted historical contact address]`（替换电话）；时间四语统一口径 |
| A-8 | 法条 / 版本 | `footer.legal.value` / `footer.version.value` | 四部法条四语；版本 `1.0 Aether`；旧 `footer.archive.value` 占位已撤销，当前为“尚未分配”，正式编号尚未确定 |
| A-9 | 首页 FAQ 3 条 | `portal.faq.q1~q3` / `a1~a3` | 四语替换（含「仅供娱乐，请勿当真」） |
| A-10 | FAQ 页 5 条 | `faqpage.q1/q2/q4/q5`、`a1/a2/a4/a5` | 四语替换；q3/a3 由 A-5 处理未重复 |
| A-11 | 无障碍声明 | `a11y.sec1~3.title` / `text` | 四语替换；§2 由「暂未开放」改为**承认已有校验功能** |
| A-12 | 服务卡状态 | `portal.service.open` / `portal.service.reference` | 四语统一「受理中」等义 |
| A-13 | 顶部公告 | 新增 `announcement.banner` + `portal.notice.banner_tag` | 四语；原 5 条公告保留现状 |

**key 数变化**：299 → **300**（删 `updatecard.option.infochange`，增 `announcement.banner`、`portal.notice.banner_tag`）。四语 key 集合一致，与 `js/i18n.js` 内联 FALLBACK **零差异**。

### 1.2 B · 地区枚举（B-2）

| 旧短码（已废弃） | 新短码 | zh-CN |
|---|---|---|
| `vantara` | `guangan` | 广安道 |
| `serenis` | `free-island` | 自由岛特别行政区 |
| `caldris` | `singapore-sa` | 新加坡南亚特别行政区 |
| `marovia` | `socialist-union` | 联邦内社会主义联盟 |
| `ithoria` | `beian` | 北安王国 |
| `estmere` | `nanan` | 南安共生共和国 |

替换范围：四语 json `region.*`；`entry-card.html` / `update.html` / `apply.html` 的 `<option>` value 与 `data-i18n`。`region.select` / `region.special` / `region.special_notice` / `region.special_action` 保持。
`frontend/` 内旧短码 grep **零命中**。

### 1.3 C · 删除「信息变更」（B-13-2）

| 层 | 删除内容 |
|---|---|
| HTML | `update.html` 的 `<option value="infochange">`、`#changeBlock`（含 `<textarea id="fChange">`）、确认页 `#changeRow` |
| JS | `fType` change 事件里的显隐逻辑、`isInfoChange` 变量、`fChange` 的校验 / 报错 / 清错 / 赋值、payload 里的 `change_detail` |
| json | 删除 `updatecard.option.infochange`；**保留** `updatecard.field.change_detail`（标注 deprecated，不再被引用） |

### 1.4 D · 首页顶部独立公告（B-10）

`index.html` 在 `.notice-urgent` 上方新增 `.notice-banner`（标签 `portal.notice.banner_tag` + 正文 `announcement.banner`）；`css/style.css` 末尾追加 `.notice-banner` 与 `.notice-tag-info` 样式（金色系，区别于红色紧急条），并补打印样式。

### 1.5 F · 锚点文件

`PROJECT_STATE-final.md`（当前状态 / 文件清单 / 关键约定 / 关键裁定 +5 / 遗留追踪 +11）、`TASKS-final.md`（+`TOW-CHANGE-001`、+`TCW-005`）、`ENGINEERING-LOG-final.md`（D-032 ~ D-040、变更日志一行）、`CONTENT-REVIEW-final.md`（末尾追加执行标记）。

### 1.6 附带修正（授权第 4 项 · 前后端字段一致性）

| 文件 | 修正 |
|---|---|
| `docs/API-final.md` §4 | 地区枚举改为新 6 个 + `special`，并标注 B-13-6「六个新单位同时属特殊地区范围」 |
| `docs/API-final.md` §3.2 | `update_type` 删除 `infochange`；`data.change_detail` 标注 **deprecated**，后端无需建列 |
| `docs/ENGINEERING-LOG-final.md` §2.3 | 地区短码行更新为新 6 个，并保留废弃说明 |
| `docs/HANDOFF-final.md` / `docs/FILE-TREE-final.txt` | 目录树与预览引用同步：preview 仅 `index-preview.html`；新增两份 CONTENT-REVIEW 文档；速查表补签证编号 / 地区枚举 / 更新类型 / 版本号 |

### 1.7 追加项

| 追加 | 结果 |
|---|---|
| 1 · 删旧 zip 重打 | 两个旧包已删除并按最新内容重建（存档包 / 部署包，均放 `/workspace` 根） |
| 2 · 删离线预览 | 入境卡页与查询页的离线预览已删除，`docs/preview/` 仅剩首页预览 `index-preview.html` |
| 3 · 重建首页预览 | 基于更改后的 `frontend/index.html` 重新生成单文件预览（CSS / JS 内联、顶部红条、内链 `../frontend/`） |
| 4 · 自主发挥 | 见 §1.6；未实现任何后端接口，未触碰 4 处 `// TODO TCW-001`，未引入第三方库 |

---

## 2 · 已登记但未实施（推迟）

| 来源 | 项 | 推迟到 |
|---|---|---|
| B-11 | PDF 生成（签证 / 永居证明 / 入境卡） | Phase B（TCW-003 一带） |
| B-12 | 签证编号 `TASV-…` 服务端生成 | Phase B |
| B-13-3 | 面签 1 对 1 实时通讯（当前仅预约版） | Phase D |
| B-13-4 | 编号生命周期（通过后失效、签发才出 PDF、驳回重申新编号） | Phase B |
| B-13-5 | 官员后台（独立登录、两级权限、只记关键动作） | Phase D |
| B-13-6 | 特殊地区跳转（现为占位「项目未开放」，域名留空） | 保持占位 |
| B-13-7 | 用户注册（邮箱 + 密码，不强制） | Phase B |
| B-13-8 | 免签国可配 / 超期停留警告 + 暂撤签证 / 同时只能一个申请 / 填表数据翻译 | Phase B |
| B-14 | 自定义域名（`workers.dev` 大陆被墙，候选 Porkbun） | 挂起，等后端完成 |
| B-15 | TCW 开工前确认 | 待填 |

---

## 3 · 矛盾与待裁定清单

| # | 矛盾 | 现状 | 需裁定 |
|---|---|---|---|
| 1 | FAQ 页 a2 称支持「签证编号 / 永居卡编号」，但查询页校验仍为 `^TIA-(ENTRY-\|UPDATE-)?\d{4}-\d{6}$`，入口提示也只列三类 TIA 编号 | 文案已按 B-7 落地，前端行为未动 | 改文案，还是放宽查询校验（需后端支持签证号查询） |
| 2 | B-9 要求 `portal.service.reference` 也标「受理中」，但注册指南卡本身不收件 | 已按 B-9 执行 | 是否保留「受理中」，或单独给指南一个「仅供查阅」标记 |
| 3 | B-12 类型号「旅游 V」与英文首字母直觉不符（Tourist → T） | 已按 B-12 登记，前端无此字段 | 类型号枚举最终表（旅游 V / 商务 B / 探亲 F / 工作 ? / 学习 ?） |
| 4 | FAQ a1「1~3 天」与 B-13-3「旅游 3 天，其它更长，永居最长」粒度不同；`apply.html` 回执仍写「three working days」 | 回执文案未动 | 是否按 B-13-3 改回执文案 |
| 5 | `footer.contact.value` 使用真实邮箱 `[redacted historical contact address]` | 已按 B-4 执行，页脚已有 VIRTUAL / FICTIONAL 声明 | 是否需额外标注该联系方式为虚构用途 |
| 6 | 演示数据仍用 `TAV-2026-xxxxxx` 旧占位前缀（`js/mock/visas.js`、`js/mock/records.js`） | 未改（B-12 规定编号由后端生成，前端不生成） | 是否把 mock 签证号批量改为 `TASV-…` 格式以保持演示一致 |
| 7 | 首页 FAQ a2 说「选择国家国籍」，前端按钮文案为「Visa-free, no visa」 | 文案按 B-7 落地，按钮未动 | 是否同步按钮文案 |

---

## 4 · 自检结果

| # | 项 | 结果 |
|---|---|---|
| 1 | 四语 key 集合一致 | ✅ 各 300 key |
| 2 | FALLBACK 与 json 零差异 | ✅ 四语均零差异 |
| 3 | `data-i18n` key 全部存在 | ✅ 298 个页面 key 全覆盖 |
| 4 | 旧地区短码全仓零命中 | ✅ `frontend/` 内 0 命中 |
| 5 | infochange UI 全删 | ✅ `#changeBlock` / `#changeRow` / `#fChange` / `#rChange` 均不存在，页面无 `infochange` / `isInfoChange` / `change_detail` |
| 6 | 首页顶部新公告可见 | ✅ 唯一、位于紧急公告之前、金色系、含 Open Tianora 与 1.0 Aether |
| 7 | 部署包第一层为 `index.html` | ✅ 无 `frontend/` 前缀 |
| 8 | 四个锚点文件已更新 | ✅ |
| 9 | 两个 zip 已重建 | ✅ 存档包 + 部署包 |
| 10 | `docs/preview/` 仅剩 `index-preview.html` | ✅ |
| 11 | 新预览可 `file://` 打开且与最新首页一致 | ✅ |
| 12 | 11 页双协议冒烟 | ✅ HTTP + `file://` 全通过 |
| 13 | 未触碰红线 | ✅ 大标题四语常显、页脚三行、4 处 TODO、localStorage 结构、手写 i18n、无外部图片、VIRTUAL / FICTIONAL |
