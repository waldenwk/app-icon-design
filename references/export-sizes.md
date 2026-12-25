# App Icon 导出尺寸与管道

## 一、各平台尺寸

### iOS（App Store）
| 用途 | 尺寸(px) | 备注 |
|---|---|---|
| App Store | 1024×1024 | 必需，无圆角、无透明 |
| iPhone @3x | 180×180 | 60pt @3x |
| iPhone @2x | 120×120 | 60pt @2x |
| iPad Pro | 167×167 | 83.5pt @2x |
| iPad / mini | 152×152 | 76pt @2x |
| Spotlight @3x | 120×120 | 40pt @3x |
| Spotlight @2x | 80×80 | 40pt @2x |
| Settings @3x | 87×87 | 29pt @3x |
| Settings @2x | 58×58 | 29pt @2x |
| Notifications @3x | 60×60 | 20pt @3x |
| Notifications @2x | 40×40 | 20pt @2x |

> 圆角由系统裁切，图标内容需落在安全区内（见下）。

### Android（Play Store）
| 用途 | 尺寸(px) |
|---|---|
| Play Store | 512×512 |
| xxxhdpi | 192×192 |
| xxhdpi | 144×144 |
| xhdpi | 96×96 |
| hdpi | 72×72 |
| mdpi | 48×48 |
| Adaptive icon 前景 | 108×108 dp（安全区 73×73） |

### PWA / Web
| 用途 | 尺寸(px) |
|---|---|
| apple-touch-icon | 180×180 |
| icon-192 | 192×192 |
| icon-512 | 512×512 |
| maskable | 512×512（安全区中心 80%） |
| favicon.ico | 16/32/48 三档 |
| favicon.svg | 矢量 |

### 桌面
| 平台 | 尺寸 |
|---|---|
| macOS .icns | 16/32/128/256/512/1024 |
| Windows .ico | 16/24/32/48/256 |
| Linux | 48/64/128/256/512 |

## 二、安全区（Squircle Safe Area）

App 图标是**超椭圆（squircle）**，系统会按平台曲率裁切。设计时：

- **有效区**：整个 1024×1024 画布
- **安全区**：中心约 **80%**（即四周留 ~10% 边距）
- 关键元素（文字、主符号）必须落在安全区内
- 背景渐变/底色可以铺满整个画布（含圆角外）
- 不要自己画圆角，交给系统裁切（Android adaptive 例外）

快速验证：把图标缩到 **32 px**，主体仍清晰可辨即合格。

## 三、导出管道

使用 `logo-design` 技能的脚本（纯 Python，无需额外依赖）：

```bash
SKILL=<logo-design 技能目录>
R=$SKILL/scripts/render_png.py
E=$SKILL/scripts/export_variants.py

# 1) 渲染主标志（矢量 → 各尺寸 PNG，透明底）
python3 $R icon.svg -o icon-1024.png --size 1024
python3 $R icon.svg -o icon-512.png  --size 512
python3 $R icon.svg -o icon-192.png  --size 192
python3 $R icon.svg -o icon-64.png   --size 64
python3 $R icon.svg -o icon-32.png   --size 32
python3 $R icon.svg -o icon-16.png   --size 16

# 2) favicon（多尺寸 .ico，自动包含 16/32/48）
python3 $R icon.svg --ico favicon.ico --ico-sizes 16 32 48

# 3) 网页 favicon（SVG 直接用）
cp icon.svg favicon.svg

# 4) maskable（需要带安全边距的版本）
python3 $R icon-maskable.svg -o maskable-512.png --size 512
```

## 四、网站接入（head-snippet）

```html
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#00C853">
```

`site.webmanifest` 示例：
```json
{
  "name": "产品名",
  "short_name": "简称",
  "icons": [
    { "src": "/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "/icon-512.png", "sizes": "512x512", "type": "image/png" },
    { "src": "/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ],
  "theme_color": "#00C853",
  "background_color": "#ffffff",
  "display": "standalone"
}
```

## 五、交付目录模板

```
icons/
├── <name>-icon.svg            # 主标志（矢量）
├── favicon.svg                # 矢量 favicon
├── favicon.ico                # 16/32/48
├── icon-1024.png              # App Store / Play
├── icon-512.png
├── icon-192.png               # PWA
├── apple-touch-icon.png       # 180
├── maskable-512.png           # PWA maskable
├── site.webmanifest
├── head-snippet.html
└── brand-manual.html          # 品牌手册（含色值、用法、禁用示例）
```

## 六、自检清单

- [ ] 16 / 32 / 64 px 下主体仍可辨
- [ ] 关键元素在安全区内（不贴边）
- [ ] 深色底、浅色底各测一次
- [ ] 单色（深/浅）版本可用
- [ ] 圆角外无元素溢出（用 clipPath 保证）
- [ ] 已生成 favicon.ico（含 16/32/48）
- [ ] 已生成 maskable 版本
- [ ] 提供了 webmanifest + head 片段
- [ ] 附简短品牌说明（释义、色值、最小尺寸、禁用示例）

## 七、商店专用素材（App Store / Google Play）

商店图标与 App 内图标**规则不同**：商店要求**满幅、直角、无透明、无圆角**（圆角由系统与商店自行裁切）。因此需要单独导出一份 **fullbleed（满幅）版本**。

### 7.1 尺寸清单

#### Apple App Store
| 用途 | 尺寸(px) | 要求 |
|---|---|---|
| App Store Connect | **1024×1024** | 必需；**无圆角、无透明、无 Alpha** |
| iPhone @3x | 180×180 | 60pt @3x |
| iPhone @2x | 120×120 | 60pt @2x |
| iPad Pro | 167×167 | 83.5pt @2x |
| iPad / mini | 152×152 | 76pt @2x |
| Spotlight @3x | 120×120 | 40pt @3x |
| Spotlight @2x | 80×80 | 40pt @2x |
| Settings @3x | 87×87 | 29pt @3x |
| Settings @2x | 58×58 | 29pt @2x |
| Notifications @3x | 60×60 | 20pt @3x |
| Notifications @2x | 40×40 | 20pt @2x |

#### Google Play
| 用途 | 尺寸(px) | 要求 |
|---|---|---|
| Play 商店展示图 | **512×512** | JPG 或 PNG-32 |
| Play Feature Graphic | **1024×500** | 商店顶部大图，**建议不放文字主体** |
| 设备图标（各密度） | 192 / 144 / 96 / 72 / 48 | xxxhdpi → mdpi |
| Adaptive icon 前景 | 108×108 dp（安全区 73×73） | 会被遮罩裁切 |

### 7.2 满幅（fullbleed）版做法

App 内图标用**圆角方形 + 留白**；商店图标要把渐变背景**铺满整个画布**，符号放大居中。

做法（以 512 画布为例）：
1. 把背景渐变改为**满幅矩形**（去掉圆角与内边距）
2. 删除 `clipPath`（不再需要裁切）
3. 符号按原比例放大并居中（约占画布 55%–65%）
4. 导出即为商店版

> 建议同时保留两份源文件：`<name>-icon-v4.svg`（圆角，App 内用）与 `<name>-icon-fullbleed.svg`（满幅，商店用）。

### 7.3 截图模板尺寸

| 设备 | 尺寸(px) |
|---|---|
| 6.9" iPhone | 1320×2868 |
| 6.7" / 6.5" iPhone | 1284×2778 |
| 6.1" iPhone | 1179×2556 |
| 13" iPad（横屏） | 2064×2752 |
| 12.9" iPad（横屏） | 2048×2732 |

截图模板做法：同渐变背景 + 网点 + 星光，几何符号居中，上下留出安全区供叠加界面截图与文案。

### 7.4 提交流程

1. **导出满幅版**：1024×1024（App Store）+ 512×512、1024×500（Play）
2. **检查**：无 Alpha、无圆角、无留白边；在白色与深色背景上各看一次
3. **命名**：`ios-1024.png`、`android-512.png`、`feature-graphic-1024x500.png`
4. **截图**：按 7.3 尺寸出图，套用品牌底
5. **上传**：App Store Connect 与 Play Console 分别上传，注意 Play 的 Feature Graphic 会被部分裁切
6. **归档**：把源 SVG 与导出 PNG 一起交付，附 `store-icons/README.md` 清单

### 7.5 自检清单（商店版）

- [ ] 1024×1024 无圆角、无透明、无 Alpha 通道
- [ ] 512×512 与 1024×500 已导出
- [ ] 满幅版符号未贴边（四周留白 ≥ 8%）
- [ ] 在深色/浅色背景上均清晰
- [ ] 截图模板尺寸正确、安全区无关键元素
- [ ] 文件命名与清单一致
