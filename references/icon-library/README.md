# 主流 App 图标参考库

`app-icon-design` 技能内置的参考素材库：**18 个品类、141 个主流 App 的官方图标**，用于在设计前研究品类惯例——成熟产品如何选择**标记类型、色彩策略、符号抽象程度**，以及如何在 16–32 px 小尺寸下保持可读性。

> **版权声明**：所有图标版权归原厂商所有，**仅供设计参考与学习**，不得直接用于商业产品或作为交付物。

---

## 图标分发说明（重要）

**本仓库不托管任何图标二进制文件。** 为避免未经授权传播受版权保护的第三方素材，PNG 图标已从 Git 中移除（本地技能目录仍保留，供你日常设计参考）。

克隆本仓库后，需本地生成一次图标：

```bash
python3 scripts/fetch_icon_library.py      # 抓取全部（约 1–2 分钟）
python3 scripts/build_icon_library.py      # 重建 catalog.md 与 viewer.html
```

生成后即可使用 `viewer.html` 与 `catalog.md`。

> 补充：本技能目录在你本机已存有全部 261 个图标，无需重新抓取即可直接使用。

---

## 内容总览

| 品类 | 数量 | 代表 |
| --- | --- | --- |
| 社交沟通 | 9 | 微信、QQ、微博、小红书… |
| 短视频内容 | 10 | 抖音、快手、哔哩哔哩、AcFun… |
| 电商购物 | 10 | 淘宝、京东、拼多多、闲鱼… |
| AI 与效率 | 10 | 豆包、DeepSeek、Kimi、通义千问… |
| 金融理财 | 10 | 支付宝、招商银行、中国工商银行、同花顺… |
| 出行生活 | 10 | 美团、滴滴出行、高德地图、大众点评… |
| 音乐视频 | 10 | 网易云音乐、QQ音乐、酷狗音乐、腾讯视频… |
| 资讯阅读 | 10 | 今日头条、知乎、豆瓣、得到… |
| 游戏 | 8 | 王者荣耀、原神、崩坏：星穹铁道、和平精英… |
| 摄影与剪辑 | 8 | 剪映、CapCut、美图秀秀、醒图… |
| 健康运动 | 5 | Keep、华为运动健康、薄荷健康、悦跑圈… |
| 教育学习 | 5 | 作业帮、网易有道词典、百词斩、墨墨背单词… |
| 办公协作 | 5 | 钉钉、腾讯会议、WPS Office、腾讯文档… |
| 海外主流 | 8 | WhatsApp、Instagram、YouTube、Spotify… |
| 汽车 | 5 | 汽车之家、懂车帝、瓜子二手车、途虎养车… |
| 房产家居 | 5 | 贝壳找房、安居客、链家、自如… |
| 天气与效率工具 | 8 | 墨迹天气、彩云天气、倒数日、滴答清单… |
| 政务与公共 | 5 | 交管12123、国家政务服务平台、个人所得税、铁路12306… |
| 母婴亲子 | 5 | 宝宝树、亲宝宝、妈妈网、宝宝知道… |
| 医疗健康 | 5 | 丁香医生、好大夫在线、微医、平安好医生… |
| 招聘求职 | 5 | BOSS直聘、智联招聘、前程无忧、猎聘… |
| 美食下厨 | 5 | 下厨房、豆果美食、懒饭、美食杰… |
| 旅行攻略 | 5 | 马蜂窝、穷游、途牛、飞猪… |
| 运动户外 | 4 | 咕咚、悦动圈、每日瑜伽、训记 |
| 宠物 | 5 | 波奇宠物、E宠商城、小佩宠物、有宠… |
| 潮流 | 5 | 识货、有货、微店、Nice… |
| 网文阅读 | 5 | 番茄小说、七猫小说、起点读书、晋江… |
| 动漫 | 4 | 腾讯动漫、咚漫漫画、哔哩哔哩漫画、vomic漫 |
| 浏览器 | 5 | UC浏览器、QQ浏览器、Chrome、Via… |
| 邮箱与网盘 | 5 | QQ邮箱、网易邮箱大师、阿里云盘、坚果云… |
| 体育 | 4 | 咪咕视频、央视频、学习强国、中国体育 |
| 咖啡与新消费 | 5 | 瑞幸咖啡、星巴克、喜茶、库迪咖啡… |
| 商超零售 | 5 | 盒马、山姆会员店、沃尔玛、永辉超市… |
| 物流快递 | 5 | 京东物流、菜鸟、中通快递、圆通速递… |
| 票务演出 | 5 | 大麦、猫眼电影、票牛、摩天轮票务… |
| 语言学习 | 5 | 多邻国、扇贝单词、英语流利说、沪江开心词场… |
| 财税与报销 | 5 | 金蝶精斗云、用友畅捷通、百望云、分贝通… |
| 智能家居 | 5 | 米家、华为智慧生活、海康威视、涂鸦智能… |
| 无人机与机器人 | 4 | DJI大疆、科沃斯、石头科技、云鲸智能 |
| 记账与信用卡 | 5 | 随手记、鲨鱼记账、钱迹、卡牛… |
| 设计与创意 | 5 | 站酷、花瓣、Pinterest、Behance… |
| 开发者工具 | 5 | GitHub、Textastic、Working Copy、Koder… |
| 数字资产 | 4 | OKX、Binance.US、imToken、MetaMask |

共 **261** 个图标，统一为 180×180 PNG（约 6.0 MB）。

---

## 目录结构

```
references/icon-library/
├── README.md          # 本文件
├── index.json         # 结构化目录数据（唯一数据源）
├── catalog.md         # 清单表格（由脚本生成）
├── viewer.html        # 可视化查看器（由脚本生成）
└── <category>/<slug>.png   # 图标本体（本地生成，不入库；见上「图标分发说明」）
```

> `catalog.md` 与 `viewer.html` 均由 `index.json` 生成，**不要手改**。改数据请编辑 `index.json` 后重跑生成脚本。

---

## 使用方式

### 1. 可视化查看（推荐）

用浏览器打开 `viewer.html`：

- **搜索**：按名称或厂商过滤（如输入「Tencent」「AI」）
- **品类筛选**：下拉选择品类
- **深 / 浅底切换**：右上角按钮，检验图标在深色模式下的表现
- 每个卡片附 App Store 链接，可跳转查看官方页面与截图

### 2. 清单速查

`catalog.md` 以表格列出：图标缩略图、名称、厂商、App Store 链接、文件路径。

### 3. 程序化引用

读 `index.json`，按 `file` 字段拼路径：

```python
import json, os
lib = json.load(open('references/icon-library/index.json'))
for cat in lib['categories']:
    for app in cat['apps']:
        if app['status'] != 'ok':
            continue
        path = os.path.join('references/icon-library', app['file'])
        # path 相对技能根目录
```

### `index.json` 字段说明

| 字段 | 说明 |
| --- | --- |
| `slug` | 文件名标识（也是 PNG 文件名） |
| `name` | 显示名称 |
| `search` / `vendor` | iTunes 搜索关键词与厂商（用于匹配） |
| `country` | 可选，指定 store 区（如海外 App 用 `us`） |
| `status` | `ok` / `not_found` / `error` |
| `trackName` / `sellerName` / `trackId` | App Store 实际信息 |
| `bundleId` | 部分 App 有精确映射，避免搜索错配 |
| `sourceUrl` | 官方 `artworkUrl512` 原图地址 |
| `file` | 图标路径（相对技能根目录） |

---

## 何时参考

设计图标前，**按产品品类取 5–8 个同类图标**，观察三件事：

1. **标记类型**：这一品类主流用字母形、抽象形还是图形形？为什么？
2. **色彩策略**：渐变底 + 高对比符号，还是单色扁平？饱和度落在哪个区间？
3. **小尺寸可读性**：缩到 32 px，哪个符号仍然成立、哪个开始糊？糊的原因是什么？

### 参考的边界

- ✅ 理解品类惯例与用户预期
- ✅ 学习色彩、对比、负空间的处理手法
- ❌ **照抄或改色冒充**——符号必须为品牌独有
- ❌ 把参考图标直接放进交付物

---

## 更新方式

```bash
# 抓取全部 / 只抓未更新的
python3 <skill>/scripts/fetch_icon_library.py
python3 <skill>/scripts/fetch_icon_library.py --new

# 只抓指定 App（slug 见 index.json）
python3 <skill>/scripts/fetch_icon_library.py --slug wechat douyin

# 重建 catalog.md 与 viewer.html
python3 <skill>/scripts/build_icon_library.py
```

### 新增 App

1. 编辑 `index.json`，在对应 `categories[].apps` 中加入：

   ```json
   {"slug": "xxx", "search": "搜索关键词", "vendor": "厂商", "name": "显示名"}
   ```

2. 运行 `fetch_icon_library.py --new`
3. 运行 `build_icon_library.py`

### 避免搜索错配

iTunes 关键词搜索会把同名/近似 App 排前面（例如「ChatGPT」可能返回 DeepSeek、「CapCut」在国区返回剪映）。对此类 App，在脚本的 `BUNDLE_OVERRIDE` 中配置精确 `bundleId`，或在 app 上加 `"country": "us"` 指定区。

### 限流处理

脚本对 HTTP 429 自动重试（退避 2s/4s/6s），无需人工干预。

---

## 数据来源与合规

- 来源：Apple App Store 官方接口（iTunes Search API）的 `artworkUrl512` 字段
- 尺寸：统一缩放至 180×180 PNG
- 用途：**设计研究参考**，不构成对任何商标的使用授权

---

## 相关文件

- `SKILL.md` — 技能主说明（工作流、风格、自检）
- `references/export-sizes.md` — 平台尺寸与导出规范
- `scripts/fetch_icon_library.py` — 抓取脚本
- `scripts/build_icon_library.py` — 目录生成脚本
