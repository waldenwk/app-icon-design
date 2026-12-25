# Changelog — app-icon-design

所有重要变更都会记录在此文件。

## [1.4.0] — 2026-12-25

### 变更（合规）
- **仓库不再托管图标二进制**：从 Git 中移除全部 PNG，仅保留 `index.json`（清单/来源）、脚本与文档
- 本地技能目录仍保留全部 141 个图标，日常使用不受影响
- `.gitignore` 排除 `references/icon-library/**/*.png`
- README 新增「图标分发说明」：说明第三方素材版权边界，以及 clone 后本地生成图标的步骤

### 目的
降低未经授权传播第三方版权素材的风险：公开仓库仅含"清单 + 抓取脚本"，图标由用户本地按需生成。

## [1.3.0] — 2026-12-25

### 新增
- **图标参考库扩充至 18 个品类、141 个图标**
  - 新增 4 个品类：汽车、房产家居、天气与效率工具、政务与公共（共 23 个）
- **README 完善**：内容总览、目录结构、使用方式（viewer/catalog/index.json）、字段说明、更新指南、错配处理与合规说明

### 修正
- 贝壳找房此前误匹配为「我爱我家」，改用 bundleId `com.lianjia.beike` 精确获取

## [1.2.0] — 2026-12-25

### 新增
- **图标参考库扩充至 14 个品类、118 个图标**
  - 原有 8 个品类各扩充至 9–10 个
  - 新增 6 个品类：游戏、摄影与剪辑、健康运动、教育学习、办公协作、海外主流
- 抓取脚本增强：
  - `--new` 只抓取未更新的图标
  - 支持 per-app 指定 store 区（`country` 字段）
  - 429 限流自动重试与退避
  - 新增 App 的 bundleId 精确映射（避免搜索错配）

### 修正
- CapCut 改用美区数据（此前误匹配为剪映）
- 考拉海购已下架，替换为「什么值得买」
- 饿了么已整合为「淘宝闪购」，名称同步更新

## [1.1.0] — 2026-12-25

### 新增
- **主流 App 图标参考库** `references/icon-library/`：8 个品类、40 个主流 App 官方图标（180×180 PNG）
  - 品类：社交沟通 / 短视频内容 / 电商购物 / AI 与效率 / 金融理财 / 出行生活 / 音乐视频 / 资讯阅读
  - `viewer.html`：可视化查看器（搜索、品类筛选、深/浅底切换）
  - `catalog.md`：清单表格（名称、厂商、App Store 链接）
  - `index.json`：结构化数据（trackId、bundleId、源 URL）
  - `README.md`：版权声明与使用说明
- **脚本**
  - `scripts/fetch_icon_library.py`：抓取/更新图标（内置易错配 App 的 bundleId 精确映射）
  - `scripts/build_icon_library.py`：从 index.json 重建 catalog.md 与 viewer.html
- `SKILL.md` 新增「图标参考库」章节：取样方法、观察三件事、更新命令

## [1.0.0] — 2026-12-25

首个正式发布。

### 新增
- 完整 App 图标工作流：brief → 3 方向 → 精修 → 导出
- 三种已验证风格：渐变底+符号 / 单色扁平 / 微立体
- 渲染与自检：`render_png.py`、16/32/64 px 小尺寸验证、深/浅底验证
- 交付清单：主标志、各尺寸 PNG、favicon、maskable、webmanifest、head 片段
- **商店素材章节**：App Store / Google Play 满幅直角图标的做法与关键尺寸
- 参考文件 `references/export-sizes.md`（含商店素材、Feature Graphic、截图模板、提交流程）
- 参考文件 `references/brand-manual-template.html`（品牌手册模板）
- `agents/openai.yaml`（界面元数据）

### 来源
本技能的方法论来自「页何 Yehem」App 图标与品牌手册的实战设计过程，包含：
- 半调网点（halftone）+ 放射星光 的渐变底风格
- 几何符号的三层叠加构造
- 满幅（fullbleed）与圆角双版本策略
