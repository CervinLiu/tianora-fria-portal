# Tianora FRIA Portal — PRD

> **历史需求草案（非当前部署方案）**：文中托管平台、数据库与认证选型均为旧提案，未获当前发布批准。当前没有公开仓库或已部署的网站/API；以根目录 `README.md` 和 `docs/SECURITY.md` 为准。

## 1. 项目概述
- 中文名：（虚拟）天安联邦共和国内政部出入境管理局——外国人境内身份管理网站
- 英文名：Foreign Resident Identity Administration Portal of the Immigration
  Administration Bureau, Federal Ministry of Internal Affairs,
  Federal Republic of Tianora (Virtual)
- 性质：纯虚构世界观项目，仅技术演示
- 免责：所有页面、证件、印章必须标注 VIRTUAL / FICTIONAL。
  禁止生成、签发、验证任何真实证件。禁止上传真实证件。

## 2. 目标用户
- 主用户：虚拟国家"天安联邦共和国"的虚拟外国人居民
- 次用户：虚拟出入境官员（后台审核）
- 管理员：系统维护

## 3. 语言
- 四语：English（默认）、简体中文、繁體中文、日本語
- 大标题：花体英文（Cinzel Decorative）+ 三语小字
- 其他内容：单语，跟随用户选择
- 切换位置：右上角，标题右方

## 4. 页面结构（多页面）
- index.html — 主页面（标题 + 公告 + 三大入口）
- register-guide.html — 注册身份材料准备及流程
- register.html — 身份注册及更新（三子模块入口）
- entry-card.html — 入境卡填写
- update.html — 身份更新
- apply.html — 身份申请（旅游 / 其它 / 永居）
- query.html — 身份查询
- naturalization.html — 入籍（点击显示"项目未开放"）
- admin/ — 官员后台（后期）

## 5. 主页面结构
1. 顶部：大标题（四语）
2. 右上角：语言切换器 [🌐 EN ▾]
3. 公告区
4. 三大入口：
   - 注册身份材料准备及流程
   - 身份注册及更新
   - 身份查询

## 6. 核心流程

### 6.1 入境卡填写
- 第一步：导入签证信息
  - 有签证用户：填写签证编号 → 自动带出部分信息 → 继续填入境卡
  - 免签用户：点击"免签，无签证" → 跳过导入 → 直接填入境卡
- 第二步：填写入境卡其余字段
  - 护照号、姓名、国籍、出生日期、入境机场、出境机场、
    航班号、联系电话、邮箱、境内地址
- 提交后生成入境记录

### 6.2 身份更新
- 强制年度更新或入境前更新
- 字段：现有签证编号、更新类型、原因、附加信息

### 6.3 身份申请（三栏）
- 旅游签证申请
- 其它签证申请（工作 / 学习 / 商务 / 探亲）
- 永久居留证明申请
- 提交后立即生成申请编号（TIA-{年份}-{6位随机数字}）
- 提示："已申请，将在三个工作日内返回结果或要求面签。
  无论结果如何，您都将获得一个申请编号，可在身份查询中查询进度。"

### 6.4 身份查询
- 用申请编号/身份编号登录
- 显示所有签证、永居卡、进行中的申请进度

### 6.5 官员后台（后端）
- 审核申请：通过 / 驳回 / 要求补件
- 批准后生成签证编号（格式待定）
- PDF 生成（先半自动后全自动）

## 7. 编号体系
- 申请编号：TIA-{年份}-{6位随机数字}，提交后立即生成
- 签证编号：批准后生成，格式待用户定义，代码先占位 {{VISA_NUMBER_PENDING}}

## 8. PDF 方案
- 阶段一（B）：官员手动用模板生成 → 后端发送
- 阶段二（A）：批准后自动生成 → 存 Storage → 用户下载
- 生成器：WeasyPrint + Jinja2（模板待用户定稿）

## 9. 技术栈
- 前端：HTML + CSS + JS，Vue 3 后期迁移，多页面结构
- 后端：Python FastAPI
- 数据库：Supabase PostgreSQL
- 认证：Supabase Auth 或 JWT
- 存储：Supabase Storage
- 前端部署：GitHub Pages
- 后端部署：Hugging Face Spaces（Docker，端口 7860）

## 10. 数据库表（初稿）
users / profiles / visa_types / applications / permits /
entry_exit_records / announcements / audit_logs

## 11. 视觉风格
- 背景：深蓝底 + 金色纹样，国徽感（seal emblem gold on navy）
- 大标题：Cinzel Decorative 花体
- 页脚：固定免责声明（中英双语）

## 12. 免责声明（必须出现在每页页脚）
见 docs/DISCLAIMER-final.md。
