# Changelog — app-icon-design

所有重要变更都会记录在此文件。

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
