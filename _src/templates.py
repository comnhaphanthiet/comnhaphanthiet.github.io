# -*- coding: utf-8 -*-
"""Tạo các MẪU GIAO DIỆN để chọn (tiếng Việt, ảnh minh họa).

Chạy:  py _src/templates.py   ->  /mau/ (danh sách) và /mau/b/ … /mau/e/
Các trang mẫu có noindex nên không ảnh hưởng tới Google.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # dùng chung dữ liệu menu / giá

ROOT = B.ROOT
e = B.e
CATS = {c[0]: c for c in B.MENU}
U = B.UI["vi"]
SAMPLE_CATS = ["lau", "ca", "goi"]

PHOTOS = [("lau-tha", "lau", 0, "Đặc sản"), ("goi-ca-mai", "goi", 4, "Đặc sản"),
          ("ca-chim", "ca", 4, ""), ("suon-ram", "thit", 4, "")]

TEMPLATES = [
    dict(slug="", code="A", name="Giấy kraft cổ điển (đang dùng)",
         desc="Nền giấy kraft ấm, chữ có chân, ảnh lẩu lớn bên cạnh tiêu đề. Đây là giao diện đang chạy trên trang chính.",
         swatch=["#f4ede1", "#9b1c1c", "#33241b", "#c8963e"]),
    dict(slug="b", code="B", name="Đêm sang trọng",
         desc="Nền tối nâu đen, điểm vàng đồng, ảnh món tràn màn hình. Hợp với không khí ăn tối, tiếp khách, khách du lịch.",
         swatch=["#17110d", "#c9a05a", "#f3e7d3", "#8e1b1b"]),
    dict(slug="c", code="C", name="Tươi sáng hiện đại",
         desc="Nền trắng, màu xanh lá và cam san hô, chữ tròn thân thiện, giống ứng dụng gọi món. Nhấn mạnh hải sản tươi, sạch sẽ.",
         swatch=["#ffffff", "#1f7a5a", "#ff6b4a", "#f2f7f4"]),
    dict(slug="d", code="D", name="Ảnh lớn kiểu Instagram",
         desc="Ảnh món chiếm phần lớn màn hình, vuốt ngang xem món, ít chữ. Cần ảnh chụp đẹp, nhiều ảnh.",
         swatch=["#fbf8f3", "#b4232a", "#1b1b1b", "#e9e2d6"]),
    dict(slug="e", code="E", name="Hoài cổ gạch bông",
         desc="Họa tiết gạch bông xưa, màu xanh ngọc và đỏ gạch, thực đơn đóng khung như bảng menu quán cũ. Gợi cảm giác cơm nhà, ký ức.",
         swatch=["#f3ead7", "#1d5c63", "#b23a2b", "#e6d3a8"]),
]

FONT = {
    "b": ("Cormorant+Garamond:wght@500;600;700", "Be+Vietnam+Pro:wght@300;400;500;600"),
    "c": ("Nunito:wght@700;800;900", "Nunito:wght@400;600;700"),
    "d": ("Lora:ital,wght@0,600;0,700;1,500", "Be+Vietnam+Pro:wght@400;500;600"),
    "e": ("Playfair+Display:wght@700;800", "Be+Vietnam+Pro:wght@400;500;600"),
}

ICON = B.ICON


def items_html(cid, hot_class="hot"):
    rows = []
    for it in CATS[cid][3]:
        pr = it[6]
        if isinstance(pr, tuple):
            p = "".join(f'<span class="sz"><em>{U["sizes"][k]}</em>{B.price(v, "vi")}</span>' for k, v in enumerate(pr))
            rows.append(f'<li class="it {hot_class}"><div><b>{e(it[0])}</b><small>{e(it[1])}</small></div><div class="pr">{p}</div></li>')
        else:
            rows.append(f'<li class="it"><div><b>{e(it[0])}</b><small>{e(it[1])}</small></div><div class="pr">{B.price(pr, "vi")}</div></li>')
    return "".join(rows)


def menu_html(chips=True):
    chip = "".join(f'<a href="#m-{c}" class="chip">{CATS[c][1]} {e(CATS[c][2][0])}</a>' for c in SAMPLE_CATS)
    blocks = "".join(
        f'<section class="cat" id="m-{c}"><h3><span>{CATS[c][1]}</span>{e(CATS[c][2][0])}</h3><ul>{items_html(c)}</ul></section>'
        for c in SAMPLE_CATS)
    return (f'<nav class="chips">{chip}<span class="chip ghost">+ 7 nhóm món khác</span></nav>' if chips else "") + blocks


def feat_html():
    out = []
    for img, cid, idx, tag in PHOTOS:
        it = CATS[cid][3][idx]
        pr = it[6]
        p = ("từ " + B.price(pr[0], "vi")) if isinstance(pr, tuple) else B.price(pr, "vi")
        t = f'<span class="tag">{tag}</span>' if tag else ""
        out.append(f'<article class="fc"><div class="ph"><img src="/img/{img}.webp" alt="{e(it[0])}" loading="lazy">{t}</div>'
                   f'<div class="fx"><b>{e(it[0])}</b><span class="fp">{p}</span></div></article>')
    return "".join(out)


def bar_html():
    return (f'<nav class="bar"><a class="b1" href="tel:{B.TEL}">{ICON["phone"]}Gọi</a>'
            f'<a class="b2" href="{B.MAPS}" target="_blank" rel="noopener">{ICON["pin"]}Chỉ đường</a>'
            f'<a class="b3" href="{B.ZALO}">{ICON["chat"]}Zalo</a></nav>')


def info_html():
    return (f'<div class="info"><div>{ICON["pin"]}<span><b>Địa chỉ</b>{e(B.ADDRESS)}</span></div>'
            f'<div>{ICON["clock"]}<span><b>Giờ mở cửa</b>Từ 10:00 · xem chi tiết trên Google Maps</span></div>'
            f'<div>{ICON["phone"]}<span><b>Đặt bàn</b>{B.TEL_TXT} · Zalo</span></div></div>')


def ribbon(t):
    return (f'<div class="ribbon"><span>Mẫu {t["code"]} · {e(t["name"])}</span>'
            f'<a href="/mau/">← Xem các mẫu khác</a></div>')


def page(t, css, body):
    head_f, body_f = FONT[t["slug"]]
    fam = f"family={head_f}" + (f"&family={body_f}" if body_f != head_f else "")
    return f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, nofollow">
<title>Mẫu {t["code"]} – {e(t["name"])} · Cơm Nhà Phan Thiết</title>
<link rel="icon" type="image/png" href="/img/icon-32.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fam}&display=swap">
<style>
*{{box-sizing:border-box;margin:0;padding:0}} img{{display:block;max-width:100%}} a{{color:inherit}}
svg{{width:19px;height:19px;fill:currentColor;flex:none}}
.ribbon{{position:sticky;top:0;z-index:99;display:flex;justify-content:space-between;gap:10px;align-items:center;
 padding:7px 14px;font:600 12.5px/1.3 system-ui,sans-serif;background:#111;color:#fff}}
.ribbon a{{color:#ffd27a;text-decoration:none;white-space:nowrap}}
.bar{{position:fixed;left:0;right:0;bottom:0;z-index:50;display:flex;gap:8px;padding:10px}}
.bar a{{flex:1;display:flex;gap:6px;align-items:center;justify-content:center;padding:12px 4px;font-weight:700;font-size:14.5px;text-decoration:none;white-space:nowrap}}
@media(min-width:900px){{.bar{{max-width:560px;margin:0 auto}}}}
.it{{display:flex;justify-content:space-between;gap:12px}} .it small{{display:block}} .pr{{white-space:nowrap}}
.it.hot{{flex-direction:column}} .it.hot .pr{{display:flex;gap:6px;flex-wrap:wrap}}
.sz{{display:inline-flex;flex-direction:column;align-items:center}} .sz em{{font-style:normal}}
{css}
</style></head>
<body>{ribbon(t)}
{body}
{bar_html()}
</body></html>"""


# ------------------------------------------------------------- B. Đêm sang trọng
def tpl_b(t):
    css = """
body{background:#17110d;color:#efe3cf;font-family:'Be Vietnam Pro',sans-serif;padding-bottom:84px;font-weight:300}
h1,h2,h3{font-family:'Cormorant Garamond',serif;font-weight:600}
.wrap{max-width:1040px;margin:0 auto;padding:0 22px}
.top{position:absolute;left:0;right:0;z-index:5;padding:18px 0}.top img{height:42px;width:auto}
.hero{position:relative;min-height:92vh;display:flex;align-items:flex-end;padding:120px 0 56px;
 background:linear-gradient(180deg,rgba(23,17,13,.35),rgba(23,17,13,.55) 45%,#17110d 96%),url(/img/lau-tha.webp) center/cover}
.hero .k{letter-spacing:.35em;font-size:12px;color:#c9a05a;text-transform:uppercase}
.hero h1{font-size:clamp(46px,8vw,88px);line-height:1;margin:10px 0 8px;color:#f8eedd}
.hero p.t{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:24px;color:#d9c49f}
.hero p.l{max-width:520px;margin:14px 0 24px;color:#d8cbb6}
.cta{display:flex;gap:12px;flex-wrap:wrap}.cta a{display:inline-flex;gap:9px;align-items:center;padding:14px 24px;text-decoration:none;font-weight:500;letter-spacing:.04em}
.cta .p{background:#c9a05a;color:#17110d}.cta .g{border:1px solid #c9a05a;color:#c9a05a}
.line{height:1px;background:linear-gradient(90deg,transparent,#c9a05a,transparent);margin:56px 0}
h2{font-size:clamp(34px,4.5vw,46px);color:#f3e7d3;text-align:center}
.sub{text-align:center;color:#a8987f;margin:6px 0 28px;font-size:15px}
.fg{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.fc .ph{position:relative;aspect-ratio:3/4;overflow:hidden}.fc img{width:100%;height:100%;object-fit:cover;filter:saturate(1.05) brightness(.92);transition:transform .6s}
.fc:hover img{transform:scale(1.06)}
.tag{position:absolute;top:12px;left:12px;font-size:11px;letter-spacing:.15em;text-transform:uppercase;background:#17110dcc;color:#c9a05a;padding:4px 10px;border:1px solid #c9a05a}
.fx{padding:14px 2px}.fx b{display:block;font-family:'Cormorant Garamond',serif;font-size:21px;font-weight:600;color:#f3e7d3;line-height:1.2}.fp{color:#c9a05a;font-size:14px}
.chips{display:flex;gap:22px;justify-content:center;flex-wrap:wrap;margin-bottom:10px}.chip{color:#c9a05a;text-decoration:none;font-size:14px;letter-spacing:.12em;text-transform:uppercase;padding-bottom:4px;border-bottom:1px solid transparent}.chip:hover{border-color:#c9a05a}.chip.ghost{color:#7d6f5c}
.cat{max-width:760px;margin:40px auto 0}.cat h3{text-align:center;font-size:34px;color:#c9a05a;margin-bottom:18px}.cat h3 span{display:none}
.cat ul{list-style:none}.it{padding:14px 0;border-bottom:1px dotted #4a3b2e}.it b{font-weight:500;color:#f3e7d3;font-size:16.5px}.it small{color:#8f826e;font-size:13px}
.pr{color:#c9a05a}.sz{border:1px solid #4a3b2e;padding:4px 10px;font-size:13px}.sz em{font-size:10.5px;letter-spacing:.12em;color:#8f826e;text-transform:uppercase}
.info{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:#3a2e24;margin:60px 0 30px}.info>div{background:#1e1712;padding:22px;display:flex;gap:12px}.info svg{color:#c9a05a}.info b{display:block;color:#c9a05a;font-weight:500;letter-spacing:.1em;font-size:12px;text-transform:uppercase}
footer{text-align:center;padding:30px 0 40px;color:#7d6f5c}footer img{width:150px;margin:0 auto 10px}
.bar{background:rgba(23,17,13,.94);border-top:1px solid #3a2e24}.b1{background:#c9a05a;color:#17110d}.b2{border:1px solid #c9a05a;color:#c9a05a}.b3{background:#0068ff;color:#fff}
@media(max-width:820px){.fg{grid-template-columns:1fr 1fr}.info{grid-template-columns:1fr}}
"""
    body = f"""
<div class="top"><div class="wrap"><img src="/img/logo-cream.png" alt="Cơm Nhà Phan Thiết"></div></div>
<header class="hero"><div class="wrap">
  <div class="k">Phú Thủy · Phan Thiết</div>
  <h1>Cơm Nhà<br>Phan Thiết</h1>
  <p class="t">{e(U["tagline"])}</p>
  <p class="l">{e(U["lead"])}</p>
  <div class="cta"><a class="p" href="tel:{B.TEL}">{ICON["phone"]}Đặt bàn {B.TEL_TXT}</a><a class="g" href="#menu">Xem thực đơn</a></div>
</div></header>
<main class="wrap">
  <h2>Món nổi bật</h2><p class="sub">Lẩu thả và gỏi cá mai – hương vị biển Phan Thiết</p>
  <div class="fg">{feat_html()}</div>
  <div class="line"></div>
  <h2 id="menu">Thực đơn</h2><p class="sub">Món dùng chung cho cả bàn, đã kèm cơm thố</p>
  {menu_html()}
  {info_html()}
</main>
<footer><img src="/img/logo-stack-cream.png" alt=""><p>{e(B.ADDRESS)}</p></footer>"""
    return page(t, css, body)


# ------------------------------------------------------------- C. Tươi sáng hiện đại
def tpl_c(t):
    css = """
body{background:#f2f7f4;color:#1d2b25;font-family:'Nunito',sans-serif;padding-bottom:84px}
.wrap{max-width:1040px;margin:0 auto;padding:0 18px}
.top{background:#fff;box-shadow:0 2px 14px rgba(0,0,0,.05)}.top .wrap{display:flex;align-items:center;justify-content:space-between;height:62px}.top img{height:38px;width:auto}
.top .open{background:#e3f4ec;color:#1f7a5a;font-weight:800;font-size:13px;padding:6px 12px;border-radius:999px}
.hero{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:center;padding:34px 0}
.hero h1{font-size:clamp(34px,5.5vw,54px);font-weight:900;line-height:1.08;letter-spacing:-.02em}.hero h1 em{font-style:normal;color:#1f7a5a}
.hero p{font-size:17px;color:#4a5d55;margin:12px 0 18px}
.pills{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:20px}.pills span{background:#fff;border-radius:12px;padding:8px 12px;font-weight:700;font-size:13.5px;box-shadow:0 2px 8px rgba(0,0,0,.05)}
.cta{display:flex;gap:10px;flex-wrap:wrap}.cta a{display:inline-flex;gap:8px;align-items:center;padding:14px 22px;border-radius:16px;font-weight:800;text-decoration:none}
.cta .p{background:#ff6b4a;color:#fff;box-shadow:0 10px 20px -8px #ff6b4a}.cta .g{background:#fff;color:#1f7a5a}
.hp{border-radius:28px;overflow:hidden;box-shadow:0 20px 40px -18px rgba(31,122,90,.45)}.hp img{width:100%;height:auto}
h2{font-size:28px;font-weight:900;margin:34px 0 4px}.sub{color:#6b7d75;margin-bottom:16px}
.fg{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.fc{background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 6px 18px -10px rgba(0,0,0,.25);transition:transform .2s}.fc:hover{transform:translateY(-4px)}
.fc .ph{position:relative;aspect-ratio:16/11}.fc img{width:100%;height:100%;object-fit:cover}
.tag{position:absolute;top:10px;left:10px;background:#1f7a5a;color:#fff;font-weight:800;font-size:12px;padding:4px 10px;border-radius:999px}
.fx{padding:12px 14px 14px}.fx b{display:block;font-weight:800;line-height:1.3}.fp{display:inline-block;margin-top:8px;background:#fff1ec;color:#e2543a;font-weight:800;padding:3px 10px;border-radius:999px;font-size:14px}
.chips{position:sticky;top:33px;z-index:20;display:flex;gap:8px;overflow-x:auto;padding:12px 0;background:#f2f7f4}
.chip{background:#fff;border-radius:14px;padding:10px 16px;font-weight:800;text-decoration:none;white-space:nowrap;box-shadow:0 2px 8px rgba(0,0,0,.05)}.chip:first-child{background:#1f7a5a;color:#fff}.chip.ghost{background:transparent;box-shadow:none;color:#8aa096}
.cat h3{font-size:22px;font-weight:900;margin:22px 0 10px;display:flex;gap:8px}
.cat ul{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:10px}
.it{background:#fff;border-radius:18px;padding:14px 16px;box-shadow:0 2px 10px rgba(0,0,0,.04)}.it b{font-weight:800}.it small{color:#7a8c84;font-size:13px}
.pr{color:#e2543a;font-weight:800}.it.hot{grid-column:1/-1}.sz{background:#fff1ec;border-radius:12px;padding:5px 12px}.sz em{font-size:11px;color:#9a7d74;font-weight:800}
.info{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:34px 0}.info>div{background:#fff;border-radius:18px;padding:16px;display:flex;gap:10px}.info svg{color:#1f7a5a}.info b{display:block}
.bar{background:#fff;box-shadow:0 -6px 20px rgba(0,0,0,.08)}.bar a{border-radius:16px}.b1{background:#ff6b4a;color:#fff}.b2{background:#e3f4ec;color:#1f7a5a}.b3{background:#0068ff;color:#fff}
@media(max-width:820px){.hero{grid-template-columns:1fr}.hp{order:-1}.fg{grid-template-columns:1fr 1fr}.cat ul,.info{grid-template-columns:1fr}}
"""
    body = f"""
<div class="top"><div class="wrap"><img src="/img/logo.png" alt="Cơm Nhà Phan Thiết"><span class="open">● Mở cửa từ 10:00</span></div></div>
<main class="wrap">
<section class="hero"><div>
  <h1>Cơm nhà ngon,<br><em>hải sản tươi</em> mỗi ngày</h1>
  <p>{e(U["lead"])}</p>
  <div class="pills"><span>⭐ 4,8 Google</span><span>🍚 Kèm cơm thố</span><span>💰 100–200k/người</span></div>
  <div class="cta"><a class="p" href="tel:{B.TEL}">{ICON["phone"]}Gọi đặt bàn</a><a class="g" href="{B.MAPS}">{ICON["pin"]}Chỉ đường</a></div>
</div><div class="hp"><img src="/img/goi-ca-mai.webp" alt=""></div></section>
<h2>Món được gọi nhiều</h2><p class="sub">Đặc sản Phan Thiết và món nhà làm</p>
<div class="fg">{feat_html()}</div>
<h2 id="menu">Thực đơn</h2><p class="sub">Món dùng chung, đã kèm cơm thố</p>
{menu_html()}
{info_html()}
</main>"""
    return page(t, css, body)


# ------------------------------------------------------------- D. Ảnh lớn kiểu Instagram
def tpl_d(t):
    css = """
body{background:#fbf8f3;color:#1b1b1b;font-family:'Be Vietnam Pro',sans-serif;padding-bottom:84px}
h1,h2,h3{font-family:'Lora',serif}
.wrap{max-width:1100px;margin:0 auto;padding:0 18px}
.hero{position:relative;height:88vh;min-height:520px;overflow:hidden}
.hero img.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.05) 40%,rgba(0,0,0,.72))}
.hero .tx{position:absolute;left:0;right:0;bottom:36px;z-index:2;color:#fff}
.hero .lg{position:absolute;top:16px;left:18px;z-index:2;background:rgba(255,255,255,.92);padding:6px 12px;border-radius:12px}.hero .lg img{height:34px;width:auto}
.hero h1{font-size:clamp(40px,7vw,72px);line-height:1.02}.hero p{font-family:'Lora',serif;font-style:italic;font-size:21px;opacity:.92;margin:6px 0 18px}
.cta a{display:inline-flex;gap:8px;align-items:center;background:#fff;color:#b4232a;font-weight:700;padding:13px 22px;border-radius:999px;text-decoration:none;margin-right:8px}
.cta a.p{background:#b4232a;color:#fff}
h2{font-size:30px;margin:38px 0 4px}.sub{color:#7a7468;margin-bottom:14px}
.reel{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px;margin:0 -18px;padding-left:18px;padding-right:18px}
.reel .fc{flex:0 0 78%;max-width:380px;scroll-snap-align:start;position:relative;border-radius:22px;overflow:hidden}
.reel .ph{aspect-ratio:4/5}.reel img{width:100%;height:100%;object-fit:cover}
.reel .fx{position:absolute;left:0;right:0;bottom:0;padding:40px 16px 16px;color:#fff;background:linear-gradient(transparent,rgba(0,0,0,.75))}
.reel .fx b{display:block;font-family:'Lora',serif;font-size:20px;line-height:1.2}.fp{font-weight:600;color:#ffd7a8}
.tag{position:absolute;top:12px;left:12px;background:#b4232a;color:#fff;font-size:12px;font-weight:700;padding:4px 10px;border-radius:999px}
.hint{font-size:13px;color:#9a9385;margin-top:6px}
.chips{display:flex;gap:8px;overflow-x:auto;padding:10px 0}.chip{border:1px solid #1b1b1b;border-radius:999px;padding:8px 15px;text-decoration:none;font-weight:600;white-space:nowrap;font-size:14px}.chip:first-child{background:#1b1b1b;color:#fff}.chip.ghost{border-color:transparent;color:#9a9385}
.cat h3{font-size:24px;margin:24px 0 6px}.cat h3 span{margin-right:8px}
.cat ul{list-style:none}.it{padding:13px 0;border-bottom:1px solid #e9e2d6}.it b{font-weight:600}.it small{color:#8b8579;font-size:13px}.pr{font-weight:700;color:#b4232a}
.sz{background:#f3ece1;border-radius:10px;padding:4px 10px;font-size:13.5px}.sz em{font-size:10.5px;color:#8b8579;font-weight:700}
.info{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:36px 0}.info>div{display:flex;gap:10px}.info svg{color:#b4232a}.info b{display:block}
.bar{background:rgba(251,248,243,.95);border-top:1px solid #e9e2d6}.bar a{border-radius:999px}.b1{background:#b4232a;color:#fff}.b2{border:1.5px solid #1b1b1b;color:#1b1b1b}.b3{background:#0068ff;color:#fff}
@media(min-width:900px){.reel .fc{flex-basis:30%}}
@media(max-width:820px){.info{grid-template-columns:1fr}}
"""
    body = f"""
<header class="hero"><img class="bg" src="/img/ca-chim.webp" alt="">
  <div class="lg"><img src="/img/logo.png" alt="Cơm Nhà Phan Thiết"></div>
  <div class="tx"><div class="wrap"><h1>Cơm Nhà<br>Phan Thiết</h1><p>{e(U["tagline"])}</p>
  <div class="cta"><a class="p" href="tel:{B.TEL}">{ICON["phone"]}Đặt bàn</a><a href="#menu">Xem món</a></div></div></div>
</header>
<main class="wrap">
  <h2>Hôm nay ăn gì?</h2><p class="sub">Vuốt ngang để xem món →</p>
  <div class="reel">{feat_html()}</div>
  <h2 id="menu">Thực đơn</h2><p class="sub">Món dùng chung, đã kèm cơm thố · 100–200k/người</p>
  {menu_html()}
  {info_html()}
</main>"""
    return page(t, css, body)


# ------------------------------------------------------------- E. Hoài cổ gạch bông
def tpl_e(t):
    css = """
body{color:#2a211a;font-family:'Be Vietnam Pro',sans-serif;padding-bottom:84px;background-color:#f3ead7;
 background-image:radial-gradient(circle at 50% 50%,transparent 9px,#e6d3a8 10px,#e6d3a8 11px,transparent 12px),
 conic-gradient(from 45deg,#f3ead7 25%,#efe2c6 0 50%,#f3ead7 0 75%,#efe2c6 0);background-size:44px 44px,44px 44px}
h1,h2,h3{font-family:'Playfair Display',serif}
.wrap{max-width:1000px;margin:0 auto;padding:0 18px}
.top{background:#1d5c63;color:#f3ead7}.top .wrap{display:flex;justify-content:center;padding:10px 18px;font-size:13px;letter-spacing:.1em}
.board{background:#fbf6ea;border:3px double #1d5c63;outline:8px solid #fbf6ea;margin:26px auto;padding:30px 26px;box-shadow:0 18px 40px -20px rgba(29,92,99,.5)}
.head{text-align:center}.head img.logo{width:min(320px,80%);margin:0 auto}
.head .t{font-family:'Playfair Display',serif;font-style:italic;font-size:20px;color:#b23a2b;margin:10px 0}
.orn{display:flex;align-items:center;gap:10px;justify-content:center;color:#1d5c63;margin:14px 0}.orn::before,.orn::after{content:"";height:2px;width:70px;background:#1d5c63}
.hp{border:6px solid #fff;box-shadow:0 8px 20px -10px rgba(0,0,0,.35);margin:18px auto;max-width:620px;transform:rotate(-1.2deg)}.hp img{width:100%}
.cta{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}.cta a{display:inline-flex;gap:8px;align-items:center;padding:13px 22px;font-weight:700;text-decoration:none;border:2px solid #1d5c63}
.cta .p{background:#b23a2b;border-color:#b23a2b;color:#fff}.cta .g{color:#1d5c63}
h2{text-align:center;font-size:32px;color:#1d5c63;margin-top:8px}.sub{text-align:center;color:#7b6b58;margin:4px 0 18px}
.fg{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}.fc{background:#fff;padding:8px 8px 12px;box-shadow:0 6px 14px -8px rgba(0,0,0,.35)}.fc:nth-child(odd){transform:rotate(-1.5deg)}.fc:nth-child(even){transform:rotate(1.2deg)}
.fc .ph{position:relative;aspect-ratio:1}.fc img{width:100%;height:100%;object-fit:cover}
.tag{position:absolute;top:8px;left:8px;background:#b23a2b;color:#fff;font-size:11.5px;font-weight:700;padding:3px 8px}
.fx{text-align:center;padding-top:8px}.fx b{display:block;font-family:'Playfair Display',serif;font-size:16.5px;line-height:1.25}.fp{color:#b23a2b;font-weight:700;font-size:14px}
.chips{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin:6px 0 4px}.chip{border:2px solid #1d5c63;color:#1d5c63;padding:7px 14px;text-decoration:none;font-weight:700;font-size:14px}.chip:first-child{background:#1d5c63;color:#fff}.chip.ghost{border-style:dashed;opacity:.7}
.cat{margin-top:26px}.cat h3{text-align:center;color:#b23a2b;font-size:26px;margin-bottom:10px}.cat h3 span{margin-right:8px}
.cat ul{list-style:none;columns:2;column-gap:36px}.it{break-inside:avoid;padding:9px 0;border-bottom:1px dashed #cdb98f}.it b{font-weight:600}.it small{color:#8a7a64;font-size:12.5px}.pr{color:#b23a2b;font-weight:700}
.it.hot{column-span:none}.sz{border:1px solid #cdb98f;padding:3px 9px;font-size:13px;background:#fff}.sz em{font-size:10.5px;color:#8a7a64;font-weight:700}
.info{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:26px}.info>div{display:flex;gap:10px;border-top:3px solid #1d5c63;padding-top:12px}.info svg{color:#b23a2b}.info b{display:block;color:#1d5c63}
.bar{background:#1d5c63}.b1{background:#b23a2b;color:#fff}.b2{background:#f3ead7;color:#1d5c63}.b3{background:#0068ff;color:#fff}
@media(max-width:820px){.fg{grid-template-columns:1fr 1fr}.cat ul{columns:1}.info{grid-template-columns:1fr}.board{padding:22px 16px}}
"""
    body = f"""
<div class="top"><div class="wrap">PHÚ THỦY · PHAN THIẾT · TỪ 10:00</div></div>
<main class="wrap"><div class="board">
  <div class="head"><img class="logo" src="/img/logo.png" alt="Cơm Nhà Phan Thiết">
  <p class="t">“{e(U["tagline"])}”</p></div>
  <div class="hp"><img src="/img/lau-tha.webp" alt=""></div>
  <div class="cta"><a class="p" href="tel:{B.TEL}">{ICON["phone"]}Gọi đặt bàn</a><a class="g" href="{B.MAPS}">{ICON["pin"]}Chỉ đường</a></div>
  <div class="orn">✦</div>
  <h2>Món ngon nhà làm</h2><p class="sub">Đặc sản Phan Thiết · kèm cơm thố</p>
  <div class="fg">{feat_html()}</div>
  <div class="orn">✦</div>
  <h2 id="menu">Thực đơn</h2><p class="sub">100.000–200.000 VNĐ/người</p>
  {menu_html()}
  {info_html()}
</div></main>"""
    return page(t, css, body)


def index_page():
    cards = []
    for t in TEMPLATES:
        href = "/" if not t["slug"] else f"/mau/{t['slug']}/"
        sw = "".join(f'<i style="background:{c}"></i>' for c in t["swatch"])
        cards.append(f'<a class="card" href="{href}"><div class="code">{t["code"]}</div><div><h2>{e(t["name"])}</h2>'
                     f'<p>{e(t["desc"])}</p><div class="sw">{sw}</div><span class="go">Xem mẫu →</span></div></a>')
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0"><meta name="robots" content="noindex, nofollow">
<title>Chọn mẫu giao diện – Cơm Nhà Phan Thiết</title><link rel="icon" type="image/png" href="/img/icon-32.png">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:system-ui,-apple-system,'Segoe UI',sans-serif;background:#f5f1ea;color:#2b211a;padding:28px 16px 40px}}
.w{{max-width:760px;margin:0 auto}}h1{{font-size:26px;margin-bottom:6px}}.lead{{color:#6f6253;margin-bottom:8px}}
.note{{background:#fff7e0;border:1px solid #ecd18f;border-radius:12px;padding:10px 14px;font-size:14px;margin:12px 0 20px}}
.card{{display:flex;gap:16px;background:#fff;border-radius:18px;padding:18px;margin-bottom:14px;text-decoration:none;color:inherit;box-shadow:0 6px 18px -12px rgba(0,0,0,.3);transition:transform .15s}}
.card:hover{{transform:translateY(-2px)}}.code{{flex:none;width:52px;height:52px;border-radius:14px;background:#9b1c1c;color:#fff;font:800 24px/52px system-ui;text-align:center}}
.card h2{{font-size:18px}}.card p{{color:#6f6253;font-size:14.5px;margin:4px 0 10px}}.sw{{display:flex;gap:6px;margin-bottom:8px}}.sw i{{width:26px;height:26px;border-radius:8px;border:1px solid #0002}}
.go{{color:#9b1c1c;font-weight:700;font-size:14px}}
</style></head><body><div class="w">
<h1>Chọn mẫu giao diện</h1>
<p class="lead">Cơm Nhà Phan Thiết · 5 mẫu để chọn. Mở từng mẫu trên điện thoại, xem kiểu nào hợp với quán.</p>
<div class="note">📸 Ảnh trong các mẫu chỉ là <b>ảnh minh họa tạm</b> (cắt từ menu). Sau khi chọn được mẫu, mình sẽ thay bằng ảnh thật phù hợp với kiểu giao diện đó. Mỗi mẫu chỉ hiện 3 nhóm món để xem thử.</div>
{"".join(cards)}
</div></body></html>"""


def main():
    builders = {"b": tpl_b, "c": tpl_c, "d": tpl_d, "e": tpl_e}
    base = os.path.join(ROOT, "mau")
    os.makedirs(base, exist_ok=True)
    with open(os.path.join(base, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(index_page())
    for t in TEMPLATES:
        if not t["slug"]:
            continue
        d = os.path.join(base, t["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(builders[t["slug"]](t))
        print("ok", t["slug"])


if __name__ == "__main__":
    main()
