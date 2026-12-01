# -*- coding: utf-8 -*-
"""Blog tiếng Việt cho comnhaphanthiet.vn — được build.py gọi tự động.

Thêm bài mới: thêm 1 dict vào POSTS (slug, title, desc, date, img, body HTML) rồi chạy:
    py _src/build.py
Nguyên tắc nội dung: chỉ viết thông tin có thật (thực đơn, giá, địa chỉ, kiến thức chung),
không bịa câu chuyện / con số về quán.
"""
import json, os

# True = đang cho xem trước: trang có noindex, không vào sitemap, trang chủ chưa có link. Duyệt xong đổi thành False.
PREVIEW = True

POSTS = [
dict(
    slug="lau-tha-phan-thiet",
    title="Lẩu thả Phan Thiết là gì? Cách ăn lẩu thả đúng kiểu",
    h1="Lẩu thả Phan Thiết – món lẩu “cuốn rồi thả” đặc trưng xứ biển",
    desc="Lẩu thả Phan Thiết gồm những gì, ăn thế nào cho đúng và ăn lẩu thả ở đâu tại Phan Thiết. Giải thích dễ hiểu cho người lần đầu thưởng thức.",
    date="2026-12-01",
    img="lau-tha",
    img_alt="Lẩu thả Phan Thiết bày trên mâm tròn cùng rau sống và nồi nước lẩu",
    body="""
<p>Nhắc đến đặc sản Phan Thiết, nhiều người nghĩ ngay đến <strong>lẩu thả</strong>. Đây là món lẩu rất khác với lẩu thông thường: thay vì nhúng từng món vào nồi, người ăn <em>cuốn</em> nguyên liệu bằng bánh tráng hoặc gắp vào chén rồi <em>thả</em> nước lẩu nóng lên – vì vậy mới có tên “lẩu thả”.</p>

<h2>Lẩu thả gồm những gì?</h2>
<p>Lẩu thả thường được bày trên một chiếc mâm tròn lớn, các nguyên liệu xếp thành từng lớp nhiều màu như một bông hoa. Tùy mỗi nhà, mâm lẩu thả thường có:</p>
<ul>
  <li><strong>Cá</strong>: cá mai hoặc cá trích đã làm sạch, trộn chua nhẹ.</li>
  <li><strong>Thịt heo luộc</strong> thái mỏng, <strong>tôm</strong>, đôi khi có mực.</li>
  <li><strong>Trứng</strong> tráng mỏng rồi thái sợi.</li>
  <li><strong>Xoài xanh, cà rốt</strong> bào sợi, <strong>đậu phộng rang</strong>, hành phi.</li>
  <li><strong>Rau thơm</strong> các loại, <strong>bún</strong> và <strong>bánh tráng</strong>.</li>
</ul>
<p>Đi kèm là một nồi <strong>nước lẩu</strong> nóng, nêm vị thanh, và chén nước chấm.</p>

<h2>Ăn lẩu thả thế nào cho đúng?</h2>
<ol>
  <li>Lấy một ít bún, rau và các nguyên liệu trên mâm cho vào chén (hoặc cuốn trong bánh tráng).</li>
  <li>Chan nước lẩu đang sôi lên trên – nhiệt làm chín tái phần cá và dậy mùi rau thơm.</li>
  <li>Thêm nước chấm, đậu phộng tùy khẩu vị rồi thưởng thức ngay khi còn nóng.</li>
</ol>
<p>Lẩu thả hợp nhất khi đi nhóm hoặc gia đình: cả bàn cùng cuốn, cùng chan, vừa ăn vừa trò chuyện.</p>

<h2>Ăn lẩu thả ở đâu tại Phan Thiết?</h2>
<p>Tại <strong>Cơm Nhà Phan Thiết</strong> (F45 Tôn Thất Tùng, P. Phú Thủy), món <strong>Lẩu thả Phan Thiết phiên bản gia đình</strong> có 3 cỡ:</p>
{lau_prices}
<p>Thành phần có thể thay đổi theo nguyên liệu trong ngày – bạn cứ hỏi nhân viên khi gọi món. Ngoài lẩu thả, quán còn có lẩu cá bớp lá giang, lẩu hải sản chua cay, lẩu gà lá é và lẩu riêu cua bắp bò.</p>
""",
),
dict(
    slug="goi-ca-mai-phan-thiet",
    title="Gỏi cá mai Phan Thiết: món gỏi cuốn bánh tráng nổi tiếng xứ biển",
    h1="Gỏi cá mai Phan Thiết – tươi, chua nhẹ, cuốn bánh tráng",
    desc="Gỏi cá mai là gì, làm từ cá gì, ăn kèm gì và ăn gỏi cá mai ở đâu tại Phan Thiết. Hướng dẫn cách cuốn và chấm cho người lần đầu thử.",
    date="2026-12-01",
    img="goi-ca-mai",
    img_alt="Gỏi cá mai Phan Thiết với xoài xanh, rau thơm, bánh tráng mè và chén nước chấm",
    body="""
<p><strong>Gỏi cá mai</strong> là một trong những món đặc sản được nhắc đến nhiều nhất khi đến Phan Thiết. Món gỏi có vị chua nhẹ, thơm mùi thính và rau, ăn cuốn bánh tráng chấm nước sốt đậm đà.</p>

<h2>Cá mai là cá gì?</h2>
<p>Cá mai là loại cá biển nhỏ, thân dẹt, thịt trắng và ít tanh, phổ biến ở vùng biển miền Trung – Nam Trung Bộ. Vì cá nhỏ và thịt mềm nên rất hợp để làm gỏi.</p>

<h2>Gỏi cá mai được làm thế nào?</h2>
<p>Cá được làm sạch, lóc lấy phần thịt rồi “làm chín” bằng vị chua (chanh hoặc giấm) cho đến khi thịt chuyển màu trắng đục. Sau đó cá được trộn với <strong>thính</strong> (bột gạo rang), hành, ớt và rau thơm.</p>

<h2>Ăn kèm và cách cuốn</h2>
<ul>
  <li><strong>Bánh tráng</strong> (thường có thêm bánh tráng nướng mè để ăn giòn).</li>
  <li><strong>Rau sống</strong>, rau thơm và <strong>xoài xanh</strong> bào sợi.</li>
  <li><strong>Nước chấm</strong> sệt, béo vị đậu phộng – linh hồn của món gỏi.</li>
</ul>
<p>Cách ăn: trải bánh tráng, xếp rau, xoài và một ít gỏi cá, cuộn lại rồi chấm ngập nước sốt.</p>

<h2>Ăn gỏi cá mai ở đâu tại Phan Thiết?</h2>
<p>Tại <strong>Cơm Nhà Phan Thiết</strong>, món <strong>Gỏi cá mai Phan Thiết cuốn bánh tráng</strong> có giá <strong>{goi_price}</strong>, gồm cá mai trộn thính và rau thơm, ăn kèm bánh tráng và nước chấm của quán. Món hợp làm khai vị cho cả bàn trước khi ăn cơm hoặc lẩu.</p>
""",
),
dict(
    slug="an-gi-o-phan-thiet",
    title="Ăn gì ở Phan Thiết? Gợi ý các món đặc sản nên thử",
    h1="Ăn gì ở Phan Thiết? Những món đặc sản nên thử",
    desc="Gợi ý món ngon Phan Thiết cho khách du lịch: lẩu thả, gỏi cá mai, bánh căn, bánh canh chả cá, hải sản… và nơi ăn cơm gia đình ngay trung tâm Phan Thiết.",
    date="2026-12-01",
    img="ca-chim",
    img_alt="Cá chim biển chiên giòn ăn kèm xoài xanh và rau thơm",
    body="""
<p>Phan Thiết không chỉ có biển và đồi cát – ẩm thực nơi đây gắn liền với <strong>cá, hải sản và nước mắm</strong>. Dưới đây là những món bạn nên thử khi ghé thành phố biển này.</p>

<h2>1. Lẩu thả</h2>
<p>Món lẩu “cuốn rồi chan” với cá, thịt, trứng thái sợi, xoài xanh, rau thơm và bánh tráng. Xem thêm: <a href="/blog/lau-tha-phan-thiet/">Lẩu thả Phan Thiết là gì?</a></p>

<h2>2. Gỏi cá mai</h2>
<p>Cá mai trộn chua nhẹ với thính và rau, cuốn bánh tráng chấm nước sốt đậu phộng. Xem thêm: <a href="/blog/goi-ca-mai-phan-thiet/">Gỏi cá mai Phan Thiết</a>.</p>

<h2>3. Bánh căn</h2>
<p>Bánh nhỏ đổ trong khuôn đất, ăn với nước mắm hoặc nước chấm cá, thường bán vào buổi sáng và chiều tối.</p>

<h2>4. Bánh canh chả cá</h2>
<p>Sợi bánh canh dai, nước dùng ngọt từ cá và chả cá chiên – món ăn sáng quen thuộc của người Phan Thiết.</p>

<h2>5. Hải sản và cá khô</h2>
<p>Mực, tôm, cá chim, cá khô… là những thứ dễ tìm ở Phan Thiết, có thể ăn tại chỗ hoặc mua làm quà.</p>

<h2>Muốn ăn cơm nhà, món Phan Thiết – ghé đâu?</h2>
<p>Nếu bạn muốn một bữa cơm kiểu gia đình với món Phan Thiết, <strong>Cơm Nhà Phan Thiết</strong> (F45 Tôn Thất Tùng, P. Phú Thủy) có:</p>
<ul>
  <li>Lẩu thả Phan Thiết phiên bản gia đình – {lau_from}</li>
  <li>Gỏi cá mai Phan Thiết cuốn bánh tráng – {goi_price}</li>
  <li>Cá chim biển chiên mắm xoài – {cachim_price}</li>
  <li>Món theo ngày như mắm chưng, cá khô đổng chiên, mẹt chả cuốn cá trích (tùy nguyên liệu trong ngày, vui lòng hỏi nhân viên).</li>
</ul>
<p>Quán phục vụ món mặn, canh, gỏi, lẩu ăn kèm cơm thố – mức chi khoảng 100.000–200.000 VNĐ/người.</p>
<p><em>Lưu ý: bánh căn và bánh canh chả cá là món đường phố Phan Thiết, không có trong thực đơn của quán.</em></p>
""",
),
dict(
    slug="com-gia-dinh-phan-thiet",
    title="Cơm gia đình ở Phan Thiết: gợi ý thực đơn cho 2, 4 người",
    h1="Cơm gia đình Phan Thiết – gợi ý gọi món cho 2 và 4 người",
    desc="Gợi ý gọi món cơm gia đình tại Cơm Nhà Phan Thiết: thực đơn mẫu cho 2 người và 4 người kèm giá, món mặn, canh, rau ăn với cơm thố.",
    date="2026-12-01",
    img="suon-ram",
    img_alt="Sườn non ram mặn tỏi ớt – món mặn ăn với cơm",
    body="""
<p>Đi du lịch nhiều ngày, nhiều người lại thèm một bữa <strong>cơm nhà</strong>: có món mặn, có canh, có rau, ăn với cơm nóng. Đó cũng là tinh thần của <strong>Cơm Nhà Phan Thiết</strong> – món ăn gia đình kiểu Việt, dùng chung cho cả bàn, ăn kèm cơm thố.</p>

<h2>Gọi món thế nào cho đủ?</h2>
<p>Một bữa cơm gia đình thường có đủ 4 phần: <strong>món mặn</strong> (kho, ram, chiên), <strong>canh</strong>, <strong>rau</strong> và có thể thêm <strong>gỏi</strong> làm khai vị. Mỗi món đều là phần dùng chung cho cả bàn.</p>

<h2>Gợi ý cho 2 người</h2>
{set2}

<h2>Gợi ý cho 4 người</h2>
{set4}

<p>Giá trên chưa gồm thức uống. Bạn có thể đổi bất kỳ món nào theo khẩu vị – xem <a href="/#menu">thực đơn đầy đủ</a>. Món theo ngày thay đổi tùy nguyên liệu, nhân viên sẽ tư vấn khi bạn gọi món.</p>

<h2>Đi nhóm đông?</h2>
<p>Với nhóm từ 4–6 người trở lên, một nồi <a href="/blog/lau-tha-phan-thiet/">lẩu thả Phan Thiết</a> cỡ vừa hoặc lớn kết hợp vài món mặn là lựa chọn được nhiều gia đình ưa thích. Nên gọi điện đặt bàn trước vào cuối tuần.</p>
""",
),
]


def _menu_lookup(g):
    d = {}
    for cid, emo, cnames, items in g["MENU"]:
        for it in items:
            d[it[0]] = it[6]
    return d


def _set_table(g, menu, names):
    price = g["price"]; e = g["e"]
    rows, total = [], 0
    for n in names:
        p = menu[n]
        total += p
        rows.append(f"<tr><td>{e(n)}</td><td>{price(p, 'vi')}</td></tr>")
    return (f'<table class="pset"><tbody>{"".join(rows)}</tbody>'
            f'<tfoot><tr><td>Tổng cộng</td><td>{price(total, "vi")}</td></tr></tfoot></table>')


def _fill(g, body):
    price = g["price"]
    m = _menu_lookup(g)
    lau = m["Lẩu thả Phan Thiết phiên bản gia đình"]
    sizes = g["UI"]["vi"]["sizes"]
    lau_prices = "<ul>" + "".join(f"<li>{sizes[k]}: <strong>{price(v, 'vi')}</strong></li>" for k, v in enumerate(lau)) + "</ul>"
    return body.format(
        lau_prices=lau_prices,
        lau_from="từ " + price(lau[0], "vi"),
        goi_price=price(m["Gỏi cá mai Phan Thiết cuốn bánh tráng"], "vi"),
        cachim_price=price(m["Cá chim biển chiên mắm xoài"], "vi"),
        set2=_set_table(g, m, ["Sườn non ram mặn tỏi ớt", "Canh bí đỏ nấu tôm đất", "Rau muống xào tỏi chảo nóng"]),
        set4=_set_table(g, m, ["Gỏi cá mai Phan Thiết cuốn bánh tráng", "Thịt ba chỉ kho nước dừa trứng vịt",
                               "Cá nục kho thơm ớt xiêm", "Canh chua cá bớp lá me non", "Bông bí xào tỏi"]),
    )


def _page(g, *, title, desc, canonical, og_type, img, ld, main, extra_head=""):
    e = g["e"]; SITE = g["SITE"]
    head_font, body_font, head_fam, body_fam = g["FONTS"]["vi"]
    fonts = (f"https://fonts.googleapis.com/css2?family={head_font}&family={body_font}"
             "&display=swap&subset=vietnamese")
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#8e1b1b">
{'<meta name="robots" content="noindex">' if PREVIEW else ""}
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{img}">
<meta property="og:url" content="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Cơm Nhà Phan Thiết">
<meta property="og:locale" content="vi_VN">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="/img/icon-192.png">
<link rel="icon" type="image/png" sizes="96x96" href="/img/icon-96.png">
<link rel="apple-touch-icon" href="/img/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts}">
<link rel="stylesheet" href="/assets/site.css">
<style>:root{{--fh:{head_fam},Georgia,serif;--fb:{body_fam},system-ui,sans-serif}}body{{padding-bottom:0}}</style>
{extra_head}<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body class="policy-page blog-page">
<div class="topbar">{g["XMAS_LIGHTS"]}<div class="wrap tb">
  <a class="brand{g["XMAS_CLS"]}" href="/" aria-label="Cơm Nhà Phan Thiết">{g["LOGO_IMG"]}</a>
  <a class="btn primary blogcall" href="tel:{g["TEL"]}">{g["ICON"]["phone"]}<span>Đặt bàn</span></a>
</div></div>
{main}
<footer><div class="wrap">
  <img class="flogo" src="/img/logo-stack.png" alt="Cơm Nhà Phan Thiết" width="180" height="128" loading="lazy">
  <p class="ftag">{e(g["UI"]["vi"]["tagline"])}</p>
  <p>{e(g["ADDRESS"])} · <a href="tel:{g["TEL"]}">{g["TEL_TXT"]}</a></p>
  <p><a href="/">Trang chủ</a> · <a href="/#menu">Thực đơn</a> · <a href="/blog/">Blog</a></p>
</div></footer>
</body>
</html>
"""


def _date_vi(d):
    y, m, dd = d.split("-")
    return f"{int(dd)}/{int(m)}/{y}"


def build_blog(g):
    """Ghi /blog/ và /blog/<slug>/; trả về danh sách đường dẫn để đưa vào sitemap."""
    e = g["e"]; SITE = g["SITE"]; ROOT = g["ROOT"]
    org = {"@type": "Organization", "name": "Cơm Nhà Phan Thiết", "url": SITE + "/",
           "logo": SITE + "/img/icon-512.png"}
    paths = ["/blog/"]

    cta = (f'<div class="cta"><p><strong>Cơm Nhà Phan Thiết</strong><br>{e(g["ADDRESS"])}<br>'
           f'{e(g["UI"]["vi"]["hours"])}</p><div class="acts">'
           f'<a class="btn primary" href="tel:{g["TEL"]}">{g["ICON"]["phone"]}<span>Gọi đặt bàn<small>{g["TEL_TXT"]}</small></span></a>'
           f'<a class="btn ghost" href="{g["MAPS"]}" target="_blank" rel="noopener">{g["ICON"]["pin"]}<span>Chỉ đường</span></a>'
           f'<a class="btn ghost" href="/#menu">{g["ICON"]["menu"]}<span>Xem thực đơn</span></a></div></div>')

    for p in POSTS:
        url = f"{SITE}/blog/{p['slug']}/"
        img = f"{SITE}/img/{p['img']}.webp"
        body = _fill(g, p["body"])
        others = "".join(f'<li><a href="/blog/{q["slug"]}/">{e(q["title"])}</a></li>' for q in POSTS if q is not p)
        ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"],
               "description": p["desc"], "image": [img], "datePublished": p["date"], "dateModified": p["date"],
               "author": org, "publisher": org, "mainEntityOfPage": url, "inLanguage": "vi"},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": SITE + "/"},
                  {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"},
                  {"@type": "ListItem", "position": 3, "name": p["title"], "item": url}]}]
        main = (f'<main class="wrap policy post"><nav class="crumbs"><a href="/">Trang chủ</a> › <a href="/blog/">Blog</a></nav>'
                f'<article><h1>{e(p["h1"])}</h1><p class="upd">Cơm Nhà Phan Thiết · {_date_vi(p["date"])}</p>'
                f'<figure class="hero"><img src="/img/{p["img"]}.webp" alt="{e(p["img_alt"])}" width="900" height="680"></figure>'
                f'{body}</article>{cta}'
                f'<aside class="more"><h2>Bài viết khác</h2><ul>{others}</ul></aside></main>')
        html_ = _page(g, title=p["title"] + " | Cơm Nhà Phan Thiết", desc=p["desc"], canonical=url,
                      og_type="article", img=img, ld=ld, main=main,
                      extra_head=f'<meta property="article:published_time" content="{p["date"]}">\n')
        d = os.path.join(ROOT, "blog", p["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(html_)
        paths.append(f"/blog/{p['slug']}/")

    cards = "".join(
        f'<a class="feat" href="/blog/{p["slug"]}/"><div class="ph"><img src="/img/{p["img"]}.webp" alt="{e(p["img_alt"])}"'
        f' loading="lazy" width="900" height="680"></div><div class="fb"><strong>{e(p["title"])}</strong>'
        f'<span class="sec">{e(p["desc"])}</span></div></a>' for p in POSTS)
    desc = "Blog ẩm thực Phan Thiết của Cơm Nhà Phan Thiết: lẩu thả, gỏi cá mai, món ngon nên thử và gợi ý gọi món cơm gia đình."
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Blog Cơm Nhà Phan Thiết",
          "url": SITE + "/blog/", "publisher": org, "inLanguage": "vi",
          "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f"{SITE}/blog/{p['slug']}/",
                        "datePublished": p["date"]} for p in POSTS]}
    main = (f'<main class="wrap bloglist"><nav class="crumbs"><a href="/">Trang chủ</a> › Blog</nav>'
            f'<h1>Blog ẩm thực Phan Thiết</h1><p class="lead">Món ngon xứ biển, cách ăn đặc sản và gợi ý gọi món từ Cơm Nhà Phan Thiết.</p>'
            f'<div class="fgrid blogs">{cards}</div></main>')
    html_ = _page(g, title="Blog ẩm thực Phan Thiết | Cơm Nhà Phan Thiết", desc=desc, canonical=SITE + "/blog/",
                  og_type="website", img=SITE + "/img/og.jpg", ld=ld, main=main)
    os.makedirs(os.path.join(ROOT, "blog"), exist_ok=True)
    with open(os.path.join(ROOT, "blog", "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(html_)
    print("ok blog", len(POSTS), "(PREVIEW - noindex)" if PREVIEW else "")
    return [] if PREVIEW else paths
