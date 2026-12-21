# -*- coding: utf-8 -*-
"""生成《在中国如何购买 Claude Code 和 Codex》整理报告 index.html。

用法：python build_report.py
依赖：E:\\tools_DSH\\methods\\01-类目调研9步法\\工具-报告外壳（共用报告外壳）
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SHELL_DIR = os.environ.get(
    "REPORT_SHELL_DIR", r"E:\tools_DSH\methods\01-类目调研9步法\工具-报告外壳"
)
sys.path.insert(0, SHELL_DIR)
from report_shell import Report  # noqa: E402
import report_charts as rc  # noqa: E402

SRC = "https://ffffhx.github.io/garden-lab/post/claude-code/"
SRC_REPO = "https://github.com/ffffhx/garden-lab"
COMMIT = "https://github.com/ffffhx/garden-lab/commit/67fbd66d7ab6f4462e4df77ae2e850e2d3aa7671"

EXTRA_CSS = """
a{color:var(--acc)}
.flow{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0}
.flow .fstep{flex:1 1 150px;background:var(--panel);border:1px solid var(--line);
 border-radius:10px;padding:11px 13px}
.flow .fno{font-size:11px;color:var(--acc);letter-spacing:.08em;font-weight:650}
.flow .ftitle{font-weight:650;color:#fff;font-size:14px;margin:2px 0 3px}
.flow .fdesc{font-size:12px;color:var(--fg2);line-height:1.55}
.branch{display:flex;flex-wrap:wrap;gap:12px;margin:14px 0}
.branch .bcol{flex:1 1 280px;background:var(--panel);border:1px solid var(--line);
 border-radius:12px;padding:14px 16px}
.branch .bcol .bt{font-weight:650;color:#fff;margin-bottom:4px}
.branch .bcol .bd{font-size:13px;color:var(--fg2);line-height:1.7}
.pill{display:inline-block;border-radius:999px;padding:1px 10px;font-size:12px;font-weight:650;
 margin-right:6px;vertical-align:1px}
.pill.blue{background:var(--acc);color:#0f1115}
.pill.green{background:var(--acc2);color:#0f1115}
.pill.warn{background:var(--warn);color:#0f1115}
.pill.grey{background:var(--panel2);color:var(--fg2);border:1px solid var(--line)}
.steps{display:grid;gap:12px;margin:16px 0}
.step{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.step h3{margin:0 0 8px;font-size:16px;color:#fff}
.step .badge{display:inline-block;font-size:11.5px;color:#0f1115;background:var(--acc);
 border-radius:999px;padding:1px 9px;font-weight:650;margin-right:8px;vertical-align:2px}
.step p{margin:7px 0;font-size:14px}
.step ul,.step ol{margin:6px 0;padding-left:22px;font-size:14px;color:#d3d9e4}
.step li{margin:3px 0}
.step .sourcetag{font-size:12px;color:var(--fg3);margin-top:6px}
.checks{list-style:none;padding-left:0;margin:12px 0}
.checks li{padding:6px 0 6px 30px;position:relative;border-bottom:1px dashed #232833;color:#d3d9e4;font-size:14px}
.checks li:before{content:"";position:absolute;left:2px;top:11px;width:14px;height:14px;
 border:1.5px solid var(--fg3);border-radius:4px}
.checks li:last-child{border-bottom:0}
.warnbox{background:var(--panel);border:1px solid #4a3a1c;border-left:3px solid var(--warn);
 border-radius:0 8px 8px 0;padding:12px 16px;margin:14px 0;color:var(--fg2);font-size:13.5px}
.prose h3{font-size:16px;margin:22px 0 8px}
.prose p{font-size:14px}
"""


def li(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def step(no, title, body):
    return (
        f'<div class="step"><h3><span class="badge">{no}</span>{title}</h3>{body}</div>'
    )


def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def build():
    rc.enable_utf8_stdout()
    r = Report(
        "在中国如何购买 Claude Code 和 Codex · 指南整理报告",
        lede="把 Garden Lab 的一篇个人实操记录，整理成一张从注册到订阅的路线图，附费用、风险与核对清单。",
        meta="原文：Garden Lab · ffffhx · 2026-04-14 ｜ 页面构建：2026-10-20（commit 67fbd66）｜ 整理：2026-12-21（北京时间）",
        extra_css=EXTRA_CSS,
        fig_only=False,
    )

    # ── 篇一：先看结论 ──────────────────────────────────────────────
    r.part("p1", "篇一　先看结论", "三十秒版本：两条路线只差一步——代理。")

    flow = (
        '<div class="flow">'
        '<div class="fstep"><div class="fno">STEP 01</div><div class="ftitle">注册 Google 邮箱</div><div class="fdesc">用 Google 邮箱注册 Claude 账号</div></div>'
        '<div class="fstep"><div class="fno">STEP 02</div><div class="ftitle">手机号验证</div><div class="fdesc">接码平台收验证码</div></div>'
        '<div class="fstep"><div class="fno">STEP 03</div><div class="ftitle">美区 Apple ID</div><div class="fdesc">购买后及时改密码</div></div>'
        '<div class="fstep"><div class="fno">STEP 04</div><div class="ftitle">Apple 礼品卡</div><div class="fdesc">支付宝改地区购买</div></div>'
        '<div class="fstep"><div class="fno">STEP 05</div><div class="ftitle">App Store 订阅</div><div class="fdesc">兑换礼品卡 → 应用内付费</div></div>'
        "</div>"
    )
    branches = (
        '<div class="branch">'
        '<div class="bcol"><div class="bt"><span class="pill blue">Claude Code</span>再加一步：自建代理</div>'
        '<div class="bd">买美国 VPS（lisahost，作者用 88 元档）→ 让 AI 用 Xray-core 搭代理 → 客户端用 V2RayU 导入配置。终端可能也要配代理。</div></div>'
        '<div class="bcol"><div class="bt"><span class="pill green">Codex</span>不用搭代理</div>'
        '<div class="bd">直接复用同一套美区 Apple ID、Apple 礼品卡与应用内订阅流程。原文没有给出 Codex 的独立步骤或截图。</div></div>'
        "</div>"
    )

    r.section(
        "s1", "1. 这份报告整理了什么",
        rc.cards_html([
            ("覆盖产品", "2 个", "Claude Code + Codex"),
            ("共用付费方式", "1 套", "美区 Apple ID + Apple 礼品卡"),
            ("关键差异", "仅 Claude Code", "需要自建代理"),
            ("作者声明", "非广告", "平台均为作者自述实际用过"),
        ]),
        rc.kpt("三十秒路线", "注册 Google 邮箱 → 接码验证 → 美区 Apple ID + 礼品卡 → App Store 订阅 Claude。Claude Code 另加一步美国 VPS 自建代理；Codex 复用同一套买法，不搭代理。"),
        r.note("原文是个人实操记录，作者声明不是广告或推广。以下所有做法、价格和判断都来自原文，本报告没有独立验证，也不是官方购买指引。"),
        r.prose(flow + branches),
    )

    r.section(
        "s2", "2. 原文覆盖范围",
        r.prose(r.table(
            columns=["内容", "原文是否展开", "说明"],
            rows=[
                ["Claude Code 账号注册", "展开", "Google 邮箱 + 手机接码验证"],
                ["Claude Code 订阅", "展开", "美区 Apple ID + Apple 礼品卡 + App Store 应用内订阅"],
                ["Claude Code 代理", "展开", "美国 VPS + Xray-core + V2RayU 客户端"],
                ["Codex 订阅", "只给结论", "复用 Claude Code 的 Apple ID、礼品卡和订阅流程，无需代理；未另给步骤或截图"],
            ],
        )),
    )

    # ── 篇二：Claude 订阅五步 ───────────────────────────────────────
    r.part("p2", "篇二　照着做：五步走通 Claude 订阅", "原文第一部分第 1–2 节：注册账号、订阅 Claude Code。")

    s_google = step(
        "STEP 01", "注册 Google 邮箱",
        "<p>原文只给一句话：<strong>打开 Google 邮箱注册页面，填写相关信息创建新邮箱。</strong></p>"
        '<div class="sourcetag">原文没有展开注册细节，本报告不补写。</div>',
    )
    s_sms = step(
        "STEP 02", "手机号验证：接码平台",
        "<p>原文推荐的接码平台：<code>hero-sms.com/cn</code>。操作步骤：</p>"
        + "<ol>"
          "<li>选择一个接码平台并注册账号；</li>"
          "<li>充值平台余额（作者提醒：一次最少充 3 美元）；</li>"
          "<li>选择美国手机号码（作者称同事用波兰、英国的号码也成功，作者为稳健选美国）；</li>"
          "<li>复制手机号码，用于 Claude Code 注册；</li>"
          "<li>接收验证码并完成验证。</li>"
          "</ol>"
          "<p>原文给出的费用：美国号码接一次验证码约 <strong>0.5 美元</strong>。</p>",
    )
    s_apple_id = step(
        "STEP 03", "准备美区 Apple ID",
        "<p>原文给出的购买渠道：<code>nf.video</code>。</p>"
        "<p>原文注意事项：<strong>购买后及时修改密码。</strong></p>"
        '<div class="sourcetag">原文没有写 Apple ID 的价格。</div>',
    )
    s_gift = step(
        "STEP 04", "购买 Apple 礼品卡",
        "<ol>"
        "<li>打开支付宝，把左上角的<strong>地点调到旧金山</strong>；</li>"
        "<li>点击「礼品卡」，找到苹果礼品卡（样式见原文截图），或者直接搜索 <code>apple</code>；</li>"
        "<li>选择面额：<strong>Pro 一般 20 美元；Max 5x 为 100 美元；Max 20x 为 200 美元</strong>；这里可以直接用支付宝付款；</li>"
        "<li>完成支付；</li>"
        "<li>获取礼品卡代码。</li>"
        "</ol>"
        '<div class="sourcetag">原文提到支付宝付款，未提汇率或手续费。</div>',
    )
    s_sub = step(
        "STEP 05", "下载 Claude 并订阅",
        "<ol>"
        "<li>打开 App Store，登录你购买的美区 Apple ID；</li>"
        "<li>点击「兑换充值卡或代码」；</li>"
        "<li>搜索 <code>Claude</code>，找到 <strong>Claude by Anthropic</strong>；</li>"
        "<li>下载、打开应用并登录账号；</li>"
        "<li>进入订阅页面，选择订阅方案；</li>"
        "<li>使用礼品卡代码进行支付。</li>"
        "</ol>",
    )
    r.section(
        "s3", "3. 账号注册与订阅：五个步骤",
        r.prose('<div class="steps">' + s_google + s_sms + s_apple_id + s_gift + s_sub + "</div>"),
        r.note("原文给订阅列了两个方案：<strong>方案 A</strong> 是直接购买第三方平台售卖的「Claude Code 官方礼品卡」——作者<strong>不推荐</strong>，认为来源不明、可能是黑卡，被官方发现会有封号风险；<strong>方案 B</strong> 是美区 Apple 账号订阅——作者推荐，也是本报告上面整理的路线。"),
    )

    # ── 篇三：Claude Code 代理 ──────────────────────────────────────
    r.part("p3", "篇三　Claude Code 的额外一步：自己搭代理", "原文第一部分第 3 节。")

    r.section(
        "s4", "4. 为什么作者要自己搭代理",
        r.prose(
            "<p>作者的原话大意：Claude <strong>封控极其严格</strong>，如果 IP 不纯净、很多人共享，或者 IP 不稳定（一会儿美国一会儿日本），<strong>非常容易被封号</strong>；所以作者选择买一个<strong>美国住址 IP 的 VPS</strong>，自己搭建代理。</p>"
            '<div class="sourcetag">这是作者的个人判断，不是官方说法；本报告未独立验证。</div>'
        ),
    )

    s_vps = step(
        "STEP 01", "购买美国 VPS 服务器",
        "<p>原文推荐服务商：<code>lisahost.com</code>。</p>"
        "<p>作者买的 <strong>88 元版本</strong>；实测<strong>晚上会有些慢，其他正常</strong>。</p>",
    )
    s_build = step(
        "STEP 02", "让 AI 帮你搭代理",
        "<ol>"
        "<li>打开 Claude Code（原文说也可以先用中转站 Claude Code，例如 <code>api.mcxhm.cn</code>），或者其他能操作本地环境的 AI 工具（原文举例「龙虾」）；</li>"
        "<li>输入 prompt：<code>使用 https://github.com/XTLS/Xray-core，帮我在这台美国 VPS 上搭建一个代理服务器</code>；</li>"
        "<li>Claude Code 会给你一个链接，并推荐几个客户端，可以直接让它帮你下载并安装（作者用的是 <strong>V2RayU</strong>）；</li>"
        "<li>打开 V2RayU，复制链接、导入服务器配置、配置客户端连接信息。</li>"
        "</ol>",
    )
    s_client = step(
        "STEP 03", "客户端与终端的注意事项",
        "<ul>"
        "<li>作者用的客户端是 <strong>V2RayU</strong>；V2RayXS 试过不行；</li>"
        "<li>可能需要<strong>给终端也配置代理</strong>，具体怎么配可以直接问 AI；</li>"
        "<li>作者提醒（Mac）：V2RayU 在屏幕右上角，右上角图标太多时可能被遮挡、找不到进程图标。</li>"
        "</ul>",
    )
    r.section(
        "s5", "5. 代理搭建的三个步骤",
        r.prose('<div class="steps">' + s_vps + s_build + s_client + "</div>"),
        r.note("原文提到的中转站（api.mcxhm.cn）与其他 AI 工具只是作为搭建代理的入口被提到；原文没有评测它们，本报告也不作推荐。"),
    )

    # ── 篇四：Codex ────────────────────────────────────────────────
    r.part("p4", "篇四　Codex：复用同一套，不用代理", "原文第二部分。")

    r.section(
        "s6", "6. 原文关于 Codex 的全部内容",
        rc.kpt("原文结论", "「不用搭建代理，其他跟 Claude Code 的购买方式完全相同就可以了。」直接复用第一部分准备好的<strong>美区 Apple ID、Apple 礼品卡和应用内订阅流程</strong>，不需要再额外折腾一套代理环境。"),
        r.prose(
            r.table(
                columns=["项目", "Claude Code", "Codex"],
                rows=[
                    ["Google 邮箱注册", "需要（原文步骤）", "复用同一套买法"],
                    ["手机号接码验证", "需要（原文步骤）", "复用同一套买法"],
                    ["美区 Apple ID + 礼品卡", "需要（原文步骤）", "直接复用"],
                    ["应用内订阅 Claude", "需要（原文步骤）", "直接复用"],
                    ["自建代理", "需要（原文第 3 节）", "不需要"],
                ],
            )
            + "<p>原文没有给出 Codex 的独立操作步骤、截图或价格；上表右列是对原文一句话的展开，不是原文另列的步骤。</p>"
        ),
    )

    # ── 篇五：费用、风险与清单 ──────────────────────────────────────
    r.part("p5", "篇五　费用、风险与核对清单", "照做之前，先把钱和风险看清楚。")

    r.section(
        "s7", "7. 费用速查（原文 2026-04 时点自述）",
        r.prose(r.table(
            columns=["项目", "原文说法", "备注"],
            rows=[
                ["接码平台充值", "一次最少充 3 美元", "美国号码约 0.5 美元/次"],
                ["Apple 礼品卡面额", "Pro 20 美元；Max 5x 100 美元；Max 20x 200 美元", "原文只给了这三档"],
                ["美国 VPS", "88 元档", "作者在 lisahost 购买；晚上有点慢"],
                ["美区 Apple ID", "原文未写价格", "渠道：nf.video"],
                ["中转站 / 其他 AI 工具", "原文未写价格", "仅在代理搭建入口处被提到"],
            ],
        )),
        r.note("以上不是官方报价，本报告没有独立核价。汇率、手续费、平台定价与可用性都可能变化。"),
    )

    r.section(
        "s8", "8. 原文提示的风险与边界",
        r.prose(r.table(
            columns=["事项", "原文怎么说", "性质"],
            rows=[
                ["第三方售卖的「官方礼品卡」", "来源不明、可能是黑卡，被官方发现账号有被封风险；作者不推荐方案 A", "作者判断"],
                ["IP 不纯净 / 多人共享 / 不稳定", "Claude 封控严格，容易封号；作者因此选择美国 VPS 自建代理", "作者判断"],
                ["美区 Apple ID", "购买后及时修改密码", "作者提醒"],
                ["中转站 / 其他 AI 工具", "仅作为可选的搭建入口被提到，原文未评测", "原文未展开"],
            ],
        )),
        '<div class="warnbox"><strong>边界声明：</strong>本报告是对公开博客的摘要整理，不是官方购买指南，也不构成购买、支付或网络配置建议。请自行核对各平台最新服务条款、价格与所在地法律法规；涉及账号、支付和网络配置的操作，风险由操作者自行承担。</div>',
    )

    r.section(
        "s9", "9. 照着做时的核对清单",
        rc.kpt("General · Claude 与 Codex 共用", checks([
            "Google 邮箱已注册",
            "接码验证已完成",
            "美区 Apple ID 已准备并修改密码",
            "Apple 礼品卡已购买并拿到代码",
            "App Store 已登录美区 Apple ID 并兑换礼品卡",
            "已下载 Claude by Anthropic 并完成登录",
            "已选订阅方案并用礼品卡余额支付",
        ])),
        rc.kpt("仅 Claude Code 需要", checks([
            "美国 VPS 已购买",
            "已按原文 prompt 搭建 Xray-core 代理",
            "客户端 V2RayU 已导入服务器配置",
            "终端代理已确认（如需要）",
        ])),
        rc.kpt("Codex", checks([
            "直接复用上面的美区 Apple ID、礼品卡与应用内订阅流程（原文未给独立步骤）",
        ])),
    )

    r.section(
        "s10", "10. 原文与整理信息",
        r.prose(r.table(
            columns=["项", "内容"],
            rows=[
                ["原文标题", "在中国如何购买 Claude Code 和 Codex 详细指南"],
                ["作者 / 站点", "ffffhx / Garden Lab"],
                ["原文发布日期", "2026-04-14 11:24:39"],
                ["页面构建版本", "2026-10-20 17:14（commit 67fbd66）"],
                ["原文链接", f'<a href="{SRC}" target="_blank" rel="noopener">{SRC}</a>'],
                ["原文仓库", f'<a href="{SRC_REPO}" target="_blank" rel="noopener">{SRC_REPO}</a>'],
                ["本报告整理日期", "2026-12-21（北京时间）"],
                ["整理方式", "依据原文页面与原文 Markdown 做摘要和结构化；原文的封面图与 6 张操作截图未收录，查看请访问原文链接"],
            ],
        )),
        r.note("本报告是摘要整理，不是全文转载。原文版权归原作者所有；如原作者认为本整理有不妥之处，请联系删除。"),
    )

    out = os.path.join(HERE, "index.html")
    code = r.write(out, validate=True)
    return 0 if code in (0, None) else 1


if __name__ == "__main__":
    sys.exit(build())
