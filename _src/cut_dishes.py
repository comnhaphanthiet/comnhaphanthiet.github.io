"""Cắt ảnh món từ trang menu -> img/mon/<slug>.webp (lớn) + <slug>-s.webp (nhỏ, vuông)."""
import os, re, unicodedata, numpy as np
from PIL import Image
SRC = r"D:\anhpnh\Menu Com Nha Phan Thiet\menu-comnhaphanthiet"
DST = r"D:\anhpnh\Menu Com Nha Phan Thiet\comnhaphanthiet.github.io\img\mon"
os.makedirs(DST, exist_ok=True)
BOX = {
 3: [(131, 214, 595, 594), (1091, 521, 1556, 872), (141, 823, 605, 1165), (1084, 1126, 1541, 1504), (88, 1381, 1030, 2335)],
 4: [(151, 199, 577, 600), (1144, 520, 1561, 930), (123, 857, 565, 1251), (1148, 1227, 1650, 1641), (164, 1561, 916, 2268)],
 5: [(142, 271, 630, 560), (1097, 545, 1519, 887), (132, 880, 592, 1248), (1089, 1202, 1565, 1592), (131, 1551, 965, 2257)],
 6: [(139, 229, 605, 593), (1094, 542, 1533, 890), (132, 842, 637, 1231), (1093, 1224, 1559, 1604), (120, 1577, 935, 2237)],
 7: [(174, 246, 588, 574), (1101, 527, 1521, 848), (162, 843, 595, 1193), (1113, 1202, 1536, 1538), (118, 1524, 1011, 2265)],
 8: [(152, 238, 616, 648), (1136, 553, 1529, 963), (99, 900, 615, 1228), (1127, 1184, 1540, 1583), (68, 1557, 1007, 2309)],
 9: [(161, 127, 795, 680), (896, 672, 1501, 1066), (119, 1069, 733, 1488), (905, 1519, 1497, 1905), (77, 1876, 727, 2286)],
}
ERASE = {3: [(480, 1330, 1070, 1400), (560, 1400, 1070, 1440)],
         9: [(600, 100, 830, 300), (600, 1840, 830, 1905), (880, 1500, 935, 1600), (880, 1900, 1320, 1965)]}
# trang -> (mã danh mục, thứ tự món trong MENU cho từng ảnh trên trang)
PAGE = {3: ("goi", [0, 1, 2, 3, 4]), 4: ("canh", [0, 1, 2, 3, 4]), 5: ("thit", [0, 1, 2, 3, 4]),
        6: ("rau", [0, 1, 2, 3, 4]), 7: ("xao", [0, 1, None, 2, 3]), 8: ("ca", [0, 1, 2, 3, 4]),
        9: ("lau", [1, 2, 0, 3, 4])}
import sys, time
def save(img, path, q):  # file có thể bị khoá tạm (server/antivirus) -> thử lại
    for k in range(10):
        try: return img.save(path, quality=q, method=6)
        except OSError: time.sleep(0.5)
    print("  ! bo qua (dang bi mo):", path)
sys.path.insert(0, r"D:\anhpnh\Menu Com Nha Phan Thiet\comnhaphanthiet.github.io\_src")
from build import MENU, dish_slug
CAT = {c[0]: c[3] for c in MENU}
for pg, boxes in BOX.items():
    im = Image.open(f"{SRC}\\page-{pg:02d}.webp").convert("RGB")
    bg = tuple(int(v) for v in np.median(np.asarray(im).reshape(-1, 3), 0))
    # xoá chữ menu lấn vào khung ảnh: dán miếng giấy nền (góc trên-trái trang) đè lên
    paper = im.crop((0, 0, 140, 140))
    for (a0, b0, a1, b1) in ERASE.get(pg, []):
        for yy in range(b0, b1, 140):
            for xx in range(a0, a1, 140):
                im.paste(paper.crop((0, 0, min(140, a1 - xx), min(140, b1 - yy))), (xx, yy))
    cid, order = PAGE[pg]
    for (x0, y0, x1, y1), idx in zip(boxes, order):
        if idx is None: continue  # món đã ngưng bán (vẫn còn trên menu hình)
        name = CAT[cid][idx][0]
        slug = dish_slug(name)
        pad = 18
        crop = im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))
        big = crop.copy(); big.thumbnail((900, 900), Image.LANCZOS)
        save(big, f"{DST}\\{slug}.webp", 82)
        s = max(crop.size); sq = Image.new("RGB", (s, s), bg)
        sq.paste(crop, ((s - crop.width) // 2, (s - crop.height) // 2))
        sq = sq.resize((176, 176), Image.LANCZOS)
        save(sq, f"{DST}\\{slug}-s.webp", 80)
        print(pg, cid, idx, name, slug, big.size)
