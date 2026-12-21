# 在中国如何购买 Claude Code 和 Codex · 整理报告

![报告预览](preview.png)

把 [Garden Lab 的公开文章《在中国如何购买 Claude Code 和 Codex 详细指南》](https://ffffhx.github.io/garden-lab/post/claude-code/) 整理成的一份可查阅、可核对的报告库。

- **原文作者**：ffffhx / Garden Lab
- **原文发布**：2026-04-14 11:24:39
- **页面构建**：2026-10-20 17:14（commit `67fbd66`）
- **本报告整理**：2026-12-21（北京时间）

> **先看边界**：原文是作者的个人实操记录。作者声明文中提到的平台都是自己实际用过的，不是广告也不是推广。本仓库只是对公开文章的摘要整理，**不是官方购买指南，也不构成推荐或担保**；平台、价格和风控政策都可能变化，请以官方条款与最新信息为准。

## 报告入口

- **在线报告（GitHub Pages）**：<https://yixiangye43-afk.github.io/claude-code-codex-cn-guide/>
- **完整报告（离线）**：[index.html](index.html) —— 自包含单页 HTML，双击可离线打开
- **本文件**：一分钟速览版

## 一分钟看懂

| 环节 | 原文说法 |
|---|---|
| 账号 | 用 Google 邮箱注册；手机号验证用接码平台（hero-sms），美国号约 0.5 美元/次，最低充值 3 美元 |
| 付费 | 买美区 Apple ID（作者用 nf.video），再买美区 Apple 礼品卡（支付宝把地点改旧金山）；Pro 20 / Max 5x 100 / Max 20x 200 美元 |
| 订阅 | App Store 登录美区 Apple ID → 兑换礼品卡 → 下载 Claude by Anthropic → 应用内订阅并用礼品卡余额支付 |
| 代理 | **只有 Claude Code 需要**：作者在 lisahost 买美国 VPS（88 元档），让 AI 用 Xray-core 搭代理，客户端用 V2RayU |
| Codex | 复用同一套美区 Apple ID、礼品卡和应用内订阅流程，**不需要搭代理** |

## 路线图

```
注册 Google 邮箱 → 手机号接码验证 → 美区 Apple ID → Apple 礼品卡 → App Store 订阅 Claude
                                                        │
                  ┌─────────────────────────────────────┴──────────────────────────┐
              Claude Code                                                   Codex
        美国 VPS 自建代理（Xray-core + V2RayU）                        复用同一套，无需代理
```

## 原文里值得注意的提醒

- **不推荐买第三方售卖的「官方礼品卡」**：作者认为来源不明、可能是黑卡，被官方发现存在封号风险（原文方案 A）。
- **作者推荐美区 Apple 账号订阅**（原文方案 B，也是本仓库整理的路线）。
- **作者自建代理的理由**：Claude 封控严格，IP 不纯净、多人共享或频繁跳地区容易被封号。
- **小坑**：美区 Apple ID 买后及时改密码；终端可能也要配代理；Mac 上 V2RayU 图标可能被右上角其他图标挡住；V2RayXS 作者试了不行。
- **原文未写**：美区 Apple ID 价格、Codex 的独立步骤与截图、中转站与其他工具的价格/评测。

完整内容（五个步骤、代理三步骤、费用表、风险表、核对清单）见 [index.html](index.html)。

## 仓库结构

```
claude-code-codex-cn-guide/
├─ index.html        完整报告（由 build_report.py 生成，自包含）
├─ preview.png       报告首页预览图
├─ build_report.py   报告生成脚本（依赖本机共用报告外壳）
├─ README.md         本文件
├─ SOURCE.md         原文出处、版本与整理记录
└─ .gitignore
```

重新生成报告：

```powershell
python build_report.py
```

脚本默认读取 `E:\tools_DSH\methods\01-类目调研9步法\工具-报告外壳`，可用环境变量 `REPORT_SHELL_DIR` 覆盖。

## 原文与版权

原文链接：<https://ffffhx.github.io/garden-lab/post/claude-code/>

本仓库是摘要整理，不是全文转载；原文的封面图与 6 张操作截图未收录，查看截图或原文细节请访问原文。原文版权归原作者所有；如原作者认为本整理有不妥之处，请联系删除。
