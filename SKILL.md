---
name: app-icon-design
description: Design and deliver app icons (iOS / Android / PWA / desktop) from a product brief to a full export set. Covers squircle-safe composition, gradient-and-halftone and single-symbol styles, size ladder testing (16/32/64 px), and export to PNG, favicon.ico, maskable icon and web manifest. Use when the user wants an app icon, launcher icon, favicon, or a complete icon delivery set for a product or brand.
metadata:
  short-description: Design and export app icons
---

# App Icon Design

从一份产品简介交付一套可用的 App 图标。目标：**在 16 px 仍可辨、在 512 px 仍有细节、风格符合产品气质。**

## 何时用

- 用户要"App 图标 / 启动图标 / 桌面图标 / favicon / 全套图标"
- 为新产品、新品牌、小程序、PWA 做图标
- 已有 Logo 但需要适配到图标尺寸

**不适用**：纯 Logo / 字标设计（那属于标识设计）；需要商标检索与注册建议时只做提示，不承诺可注册性。

## 核心原则

1. **图标是缩小的标识**：先保证 32 px 可读，再追求大尺寸细节。
2. **一个符号，一个主意**：App 图标不是把 Logo 塞进方框，而是提取一个能独立成立的符号。
3. **三种标记类型优先**：字母形（一个字母的再设计）＞ 抽象形（几何概念）＞ 图形形（可识别物）。避免"把完整 Logo 压进去"。
4. **圆角方形内切**：所有可见元素必须落在安全区内（见 `references/export-sizes.md`），避免贴边。
5. **少即是多**：≤3 种主色；一个高光；一种纹理。

## 工作流

### 1. Brief 采集（必经，一次问清）

**必须拿到**（一次问完，不分多轮）：

- 产品名（含英文 / 拼音）
- 一句话定位：是做什么的 App？
- 目标用户：个人 / 企业 / 开发者…
- 3–5 个品牌形容词（如：专业、科技、活力）
- 颜色偏好（没有可写「你定」）
- 参考图（可选，直接发图）

**执行规则**：

- 用户已给出 → 直接进入第 2 步
- 用户没给全 → **先输出下面的 Brief 模板**请用户一次填完，**不要在信息不足时直接出方案**
- 仅当用户明确说「你先出方案 / 随便做」时，才可基于假设推进，并注明假设内容

**Brief 模板**（信息不全时发送给用户，一次问完）：

```markdown
【核心 6 项 · 必填】
1. 产品名（中文 + 英文/拼音）
2. 一句话定位：是做什么的 App / 产品？
3. 目标用户：个人 / 企业 / 开发者…
4. 3–5 个品牌形容词（如：专业、科技、活力）
5. 颜色偏好（没有可写「你定」）
6. 参考图（可选，直接发图）

【扩展项 · 有则更好，没有我按假设处理】
7. 行业 / 品类（如：AI、电商、金融）
8. 参考对象与禁用项：希望像谁 / 明确不要什么（如：不要像 Chrome、不要用字母 Y）
9. 平台优先级：iOS / Android / PWA / 桌面，哪个为主？
10. 目标市场：国内 / 全球 / 特定地区
11. 现有品牌资产：Logo、手册、色值、字体（有则提供）
12. 交付范围：静态图标 / 深色模式 / 动态 / 商店素材 / favicon 全套
```

### 2. 方向探索（出 3 个**不同**概念）
- 3 个必须来自**不同标记类型**（如：字母形 / 抽象形 / 图形形），不要 3 个同风格微调。
- 每个概念写一句话说明 + 为什么契合 brief。
- 先给渲染图（PNG，见下），**不要先做完整交付物**。等用户选方向。

### 3. 精修
用户选定后，再：
- 校准几何（对齐、等距、视觉居中而非数学居中）
- 光学校正：曲线末端、尖角、overshoot
- 验证小尺寸（16/32/64 px），必要时出一版"简化符号"用于小尺寸
- 检查深色底 / 浅色底 / 单色 / 反白四种用法

### 4. 交付（导出全套）
见 `references/export-sizes.md`：尺寸清单、导出命令、交付目录结构。

## 商店素材（App Store / Google Play）

商店图标与 App 内图标规则不同：**满幅、直角、无透明、无圆角**（圆角由系统与商店自行裁切）。因此必须单独导出一份 **fullbleed 版本**。

### 关键尺寸
- **App Store**：1024×1024（无 Alpha、无圆角）
- **Google Play**：512×512、Feature Graphic 1024×500
- **截图模板**：6.9" iPhone 1320×2868、6.7" 1284×2778、13" iPad 2064×2752

### 满幅版做法
1. 背景渐变改为**满幅矩形**（去掉圆角与内边距）
2. 删除 `clipPath`（不再需要裁切）
3. 符号放大居中（约占画布 55%–65%）
4. 导出即为商店版

> 建议保留两份源文件：`<name>-icon.svg`（圆角，App 内用）与 `<name>-icon-fullbleed.svg`（满幅，商店用）。

完整尺寸表、Feature Graphic、截图模板、提交流程与自检清单见 `references/export-sizes.md` 第七节。

## 常用风格（已验证）

**A. 渐变底 + 单一几何符号**
- 1–2 个色相的对角渐变（如翠绿→黄绿、蓝→紫）
- 中心一个高对比白色/深色符号
- 可选：半调网点（halftone）从一角渐隐，增加质感
- 可选：右上角放射星光/粒子，增加"活力"感

**B. 单色扁平 + 强烈符号**
- 一个饱和底色 + 一个极简符号
- 适合工具类、效率类产品

**C. 微立体**
- 轻微高光 + 柔和阴影，符号有厚度
- 注意：立体感不能影响 16 px 可读性

**避免**：拟物细节、复杂渐变、多色分割、细小文字、把完整 Logo 缩小。

## 图标参考库（主流产品）

`references/icon-library/` 内置 **43 个品类、261 个主流 App 官方图标**，用于设计前的品类惯例研究。

### 怎么用

1. **先按品类取样**：打开 `references/icon-library/viewer.html`（或翻 `catalog.md`），取 5–8 个同类产品图标。
2. **观察三件事**：
   - **标记类型**：字母形 / 抽象形 / 图形形——该品类主流是哪种？
   - **色彩策略**：渐变底 + 高对比符号，还是单色扁平？饱和度落在哪个区间？
   - **小尺寸可读性**：缩到 32 px，哪个符号仍然成立、哪个开始糊？
3. **不要照抄**：参考是为了理解用户预期与品类惯例，最终符号必须为品牌独有。

### 文件

| 文件 | 用途 |
| --- | --- |
| `references/icon-library/README.md` | 参考库完整说明（字段、更新、合规） |
| `references/icon-library/viewer.html` | 可视化查看（搜索、品类筛选、深/浅底切换） |
| `references/icon-library/catalog.md` | 清单表格（名称、厂商、App Store 链接） |
| `references/icon-library/index.json` | 结构化数据（trackId、bundleId、源 URL） |
| `references/icon-library/<category>/<app>.png` | 图标本体（180×180） |

### 更新

```bash
python3 <skill>/scripts/fetch_icon_library.py   # 重新抓取图标
python3 <skill>/scripts/build_icon_library.py   # 重建 catalog.md + viewer.html
```

> 图标版权归原厂商所有，**仅供设计参考**，不得直接用于交付物或商业产品。

## 渲染与检查

使用 `logo-design` 技能的脚本（无需额外依赖）：

```bash
# 渲染单张（透明底）
python3 <logo-design>/scripts/render_png.py concept.svg -o out.png --size 512

# 批量渲染
python3 <logo-design>/scripts/render_png.py a.svg b.svg c.svg --out-dir renders --size 420
```

**必做检查**：
- 16 / 32 / 64 px 三档截图，符号是否仍可辨
- 深色底与浅色底各看一次
- 圆角外没有元素溢出（用 clipPath 保证）

## 交付清单

交付目录建议结构：
```
icons/
├── <name>-icon.svg          # 主标志（矢量）
├── <name>-icon-1024.png     # 最大位图
├── icon-512.png / icon-192.png
├── apple-touch-icon.png     # 180
├── favicon.ico              # 16/32/48
├── favicon.svg
├── maskable-512.png
├── site.webmanifest
└── head-snippet.html        # 网站 <head> 引用
```

附一份简短说明：标志释义、色值表、最小尺寸、禁用示例。

## 交付后提醒

- 图标同样需要做**商标检索**（数据库 + 反向图片搜索），不保证可注册
- 字体若用于图标内文字，需确认可商用或已转曲
- 如用户要上架 App Store / Google Play，按其最新尺寸规范再核对一次

## 参考

- `references/export-sizes.md` — 平台尺寸、导出命令、交付模板
- `references/icon-library/` — 主流 App 图标参考库（43 品类 261 图标）
