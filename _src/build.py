# -*- coding: utf-8 -*-
"""Tạo các trang thực đơn đa ngôn ngữ cho comnhaphanthiet.github.io.

Sửa giá / món trong MENU bên dưới rồi chạy:  py _src/build.py
Kết quả: index.html (vi), en/, zh/, ru/, ja/, ko/
"""
import datetime
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.comnhaphanthiet.vn"

# Hiệu ứng Giáng sinh trên logo: True = bật, False = tắt (nhớ tắt sau Tết Dương lịch)
XMAS = False
# Tết Tây 2027: pháo hoa nổ trong vùng logo, logo ẩn đi, hiện "Happy New Year 2027" rồi logo trở lại.
# True = bật, False = tắt (khi XMAS = True thì bản Giáng sinh được ưu tiên)
NEWYEAR = True
from blog import PREVIEW as BLOG_PREVIEW, BUI, blog_path, combo_path, CUI  # bật/tắt trong _src/blog.py
XMAS_CLS = " xmas" if XMAS else " ny" if NEWYEAR else ""
XMAS_LIGHTS = '<div class="xlights" aria-hidden="true"><i></i><i></i></div>' if XMAS else ""
LOGO_IMG = ('<img class="logo-full" src="/img/logo-xmas.webp" alt="Cơm Nhà Phan Thiết" width="179" height="55">'
            + '<span class="snow" aria-hidden="true">' + "<i></i>" * 8 + "</span>") if XMAS else            '<img class="logo-full" src="/img/logo.png" alt="Cơm Nhà Phan Thiết" width="179" height="48">'
NY_TXT = {"vi": "Chúc Mừng Năm Mới", "en": "Happy New Year", "zh": "新年快乐",
          "ru": "С Новым годом!", "ja": "謹賀新年", "ko": "새해 복 많이 받으세요"}


def logo_img(lang):
    """Logo trên thanh đầu trang; khi bật NEWYEAR thì kèm pháo hoa + lời chúc theo ngôn ngữ."""
    if XMAS or not NEWYEAR:
        return LOGO_IMG
    return ('<canvas class="ny-fw" aria-hidden="true"></canvas>' + LOGO_IMG
            + f'<span class="ny-txt" aria-hidden="true">{NY_TXT[lang]}<b>2027</b></span>')


PHOTO_MENU = SITE + "/menu-comnhaphanthiet/"
GEO = (10.93805, 108.12387)
SAME_AS = ["https://www.facebook.com/profile.php?id=61578522723072",
           "https://www.instagram.com/comnhaphanthiet/",
           "https://www.tiktok.com/@comnhaphanthiet"]
OG_LOCALE = {"vi": "vi_VN", "en": "en_US", "zh": "zh_CN", "ru": "ru_RU", "ja": "ja_JP", "ko": "ko_KR"}
PRIV_DESC = {
    "vi": "Chính sách bảo mật của website Cơm Nhà Phan Thiết: dữ liệu nào được thu thập, cách sử dụng và cách liên hệ.",
    "en": "Privacy policy of the Cơm Nhà Phan Thiết website: what data is collected, how it is used and how to contact us.",
    "zh": "Cơm Nhà Phan Thiết 网站隐私政策：收集哪些数据、如何使用以及联系方式。",
    "ru": "Политика конфиденциальности сайта Cơm Nhà Phan Thiết: какие данные собираются, как используются и как с нами связаться.",
    "ja": "Cơm Nhà Phan Thiết ウェブサイトのプライバシーポリシー：収集するデータ、利用方法、お問い合わせ先。",
    "ko": "Cơm Nhà Phan Thiết 웹사이트 개인정보 처리방침: 수집하는 데이터, 이용 방법 및 문의처.",
}
TEL = "+84866461221"
TEL_TXT = "0866 461 221"
ZALO = "https://zalo.me/0866461221"
WHATSAPP = "https://wa.me/84866461221"
MAPS = ("https://www.google.com/maps/search/?api=1&query="
        "C%C6%A1m+Nh%C3%A0+Phan+Thi%E1%BA%BFt+F45+T%C3%B4n+Th%E1%BA%A5t+T%C3%B9ng")
MAP_EMBED = ("https://www.google.com/maps/embed?pb=!1m16!1m12!1m3!1d582.315324849087!2d108.1238683696113"
             "!3d10.93805085327984!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!2m1!1zY8ahbSBuaMOgIHBoYW4gdGhp4bq_dA"
             "!5e0!3m2!1svi!2svn!4v1796016331048!5m2!1svi!2svn")
ADDRESS = "F45 Tôn Thất Tùng, P. Phú Thủy, tỉnh Lâm Đồng"
# Địa chỉ cũ (trước sáp nhập) – chỉ hiện ở ô "Địa chỉ" trang chủ. Muốn bỏ: đổi SHOW_OLD_ADDR = False rồi build lại.
SHOW_OLD_ADDR = False
OLD_ADDR = {"vi": "(TP. Phan Thiết, Bình Thuận cũ)", "en": "(formerly Phan Thiet City, Binh Thuan)",
            "zh": "（原平顺省藩切市）", "ru": "(бывш. г. Фантьет, пров. Биньтхуан)",
            "ja": "（旧ビントゥアン省ファンティエット市）", "ko": "(구 빈투언성 판티엣시)"}


def old_addr(lang):
    return f' <span class="oldaddr">{html.escape(OLD_ADDR[lang])}</span>' if SHOW_OLD_ADDR else ""

LANGS = ["vi", "en", "zh", "ru", "ja", "ko"]
LANG_LABEL = {"vi": "Tiếng Việt", "en": "English", "zh": "中文", "ru": "Русский",
              "ja": "日本語", "ko": "한국어"}
LANG_SHORT = {"vi": "VI", "en": "EN", "zh": "ZH", "ru": "RU", "ja": "JA", "ko": "KO"}
HTML_LANG = {"vi": "vi", "en": "en", "zh": "zh-Hans", "ru": "ru", "ja": "ja", "ko": "ko"}

FONTS = {
    "vi": ("Playfair+Display:wght@600;700", "Be+Vietnam+Pro:wght@400;500;600;700",
           "'Playfair Display'", "'Be Vietnam Pro'"),
    "en": ("Playfair+Display:wght@600;700", "Be+Vietnam+Pro:wght@400;500;600;700",
           "'Playfair Display'", "'Be Vietnam Pro'"),
    "ru": ("Playfair+Display:wght@600;700", "Noto+Sans:wght@400;500;600;700",
           "'Playfair Display'", "'Noto Sans'"),
    "zh": ("Noto+Serif+SC:wght@600;700", "Noto+Sans+SC:wght@400;500;700",
           "'Noto Serif SC'", "'Noto Sans SC'"),
    "ja": ("Noto+Serif+JP:wght@600;700", "Noto+Sans+JP:wght@400;500;700",
           "'Noto Serif JP'", "'Noto Sans JP'"),
    "ko": ("Noto+Serif+KR:wght@600;700", "Noto+Sans+KR:wght@400;500;700",
           "'Noto Serif KR'", "'Noto Sans KR'"),
}


def price(n, lang):
    """n = giá theo nghìn đồng. Tiếng Việt ghi VNĐ, các tiếng khác ghi mã quốc tế VND."""
    v = n * 1000
    if lang == "vi":
        return f"{v:,}".replace(",", ".") + " VNĐ"
    if lang == "ru":
        return f"{v:,}".replace(",", " ") + " VND"
    return f"{v:,} VND"


# ---------------------------------------------------------------- UI text
UI = {
"vi": dict(
    title="Cơm Nhà Phan Thiết – Cơm thố, Lẩu thả & Đặc sản Phan Thiết",
    desc="Cơm thố, món gia đình, lẩu thả & hải sản tươi ở Phú Thủy, Phan Thiết. 100–200k/người. Mở cửa 10:00–21:00. F45 Tôn Thất Tùng · Đặt bàn 0866 461 221.",
    eyebrow="Phú Thủy · Phan Thiết",
    tagline="Ăn là nhớ, nhớ là thương",
    lead="Cơm thố & món ăn gia đình kiểu Việt, lẩu và đặc sản Phan Thiết. Hải sản, rau xanh chọn tươi theo ngày.",
    badges=["4,8 ★ trên Google Maps", "Món ăn kèm cơm thố", "100.000–200.000 VNĐ/người"],
    call="Gọi đặt bàn", dir="Chỉ đường", see_menu="Xem thực đơn",
    addr_l="Địa chỉ", hours_l="Giờ mở cửa", book_l="Đặt bàn",
    hours="Mở cửa 10:00–21:00 mỗi ngày", hours_link="Xem trên Google Maps",
    feat_h="Món nổi bật & đặc sản Phan Thiết",
    feat_sub="Lẩu thả và gỏi cá mai là hai món đặc trưng của Phan Thiết",
    tag="Đặc sản Phan Thiết", from_tpl="từ {p}",
    menu_h="Thực đơn",
    menu_sub="Món dùng chung cho cả bàn, đã kèm cơm thố. Gọi thêm cơm tính riêng.",
    photo="Xem menu bằng hình ảnh",
    sizes=["Nhỏ", "Vừa", "Lớn"],
    note="Món theo ngày tùy nguyên liệu, vui lòng hỏi nhân viên.",
    space_h="Không gian quán", space_sub="Ấm cúng kiểu nhà Việt – bàn trong nhà, ngoài trời và góc vui chơi cho trẻ em",
    cap_in="Bên trong quán", cap_out="Mặt tiền quán buổi tối – tìm biển hiệu đèn vàng", hero_alt="Không gian bên trong Cơm Nhà Phan Thiết",
    map_h="Đường đến quán", map_sub="F45 Tôn Thất Tùng, P. Phú Thủy – gần đường Hùng Vương",
    privacy="Chính sách bảo mật", bar=["Gọi", "Chỉ đường", "Zalo", "WhatsApp"],
    switch="Xem trang này bằng tiếng Việt",
),
"en": dict(
    title="Cơm Nhà Phan Thiết – Vietnamese Home Cooking in Phan Thiet",
    desc="Family-style Vietnamese restaurant in Phu Thuy, Phan Thiet: pot rice, home-style dishes, fresh seafood & 'lẩu thả' hotpot. 100k–200k VND/person. English menu.",
    eyebrow="Phu Thuy · Phan Thiet · Vietnam",
    tagline="Taste it once, remember it always",
    lead="Vietnamese home-style dishes served with pot rice, hotpots and Phan Thiet specialties. Seafood and greens bought fresh every day.",
    badges=["4.8 ★ on Google Maps", "Every dish comes with pot rice", "100,000–200,000 VND per person"],
    call="Call to book", dir="Directions", see_menu="See the menu",
    addr_l="Address", hours_l="Opening hours", book_l="Reservations",
    hours="Open daily 10:00–21:00", hours_link="View on Google Maps",
    feat_h="Signature dishes & Phan Thiet specialties",
    feat_sub="“Lẩu thả” hotpot and raw “mai” fish salad are Phan Thiet’s signature dishes",
    tag="Phan Thiet specialty", from_tpl="from {p}",
    menu_h="Menu",
    menu_sub="Dishes are shared for the table and served with rice in a ceramic pot (cơm thố). Extra rice is charged separately.",
    photo="View the photo menu",
    sizes=["Small", "Medium", "Large"],
    note="Daily specials depend on the catch of the day – please ask our staff.",
    space_h="Our space", space_sub="A cosy Vietnamese home feel – indoor and outdoor tables, plus a kids' play corner",
    cap_in="Inside the restaurant", cap_out="Our front in the evening – look for the yellow sign", hero_alt="Inside Cơm Nhà Phan Thiết",
    map_h="How to get here", map_sub="F45 Tôn Thất Tùng, Phú Thủy – near Hùng Vương Street",
    privacy="Privacy policy", bar=["Call", "Directions", "Zalo", "WhatsApp"],
    switch="View this page in English",
),
"zh": dict(
    title="Cơm Nhà Phan Thiết – 藩切越南家常菜·瓦盅饭·火锅",
    desc="位于藩切富水坊的越南家常菜餐厅：瓦盅米饭、家常菜、新鲜海鲜和藩切特色“撒料火锅”。人均10万–20万越南盾，提供中文菜单。",
    eyebrow="富水坊 · 藩切 · 越南",
    tagline="吃过难忘，念念不忘",
    lead="越南家常菜配瓦盅米饭、火锅及藩切特色菜。海鲜和蔬菜每日新鲜采购。",
    badges=["Google 地图 4.8 ★", "每道菜均配瓦盅米饭", "人均 100,000–200,000 VND"],
    call="电话订座", dir="导航", see_menu="查看菜单",
    addr_l="地址", hours_l="营业时间", book_l="订座",
    hours="每天 10:00–21:00 营业", hours_link="在 Google 地图查看",
    feat_h="招牌菜与藩切特色",
    feat_sub="撒料火锅和生鱼沙拉是藩切最具代表性的美食",
    tag="藩切特色", from_tpl="{p}起",
    menu_h="菜单",
    menu_sub="菜品适合多人分享，均配瓦盅米饭（cơm thố）。加饭另收费。",
    photo="查看图片菜单",
    sizes=["小", "中", "大"],
    note="每日特色菜视当天食材而定，请咨询服务员。",
    space_h="用餐环境", space_sub="温馨的越南家居风格 – 室内及户外座位，还有儿童游乐角",
    cap_in="店内环境", cap_out="傍晚的店面 – 认准黄色灯牌", hero_alt="Cơm Nhà Phan Thiết 店内环境",
    map_h="如何到达", map_sub="F45 Tôn Thất Tùng, 富水坊 (Phú Thủy) – 靠近雄王路 (Hùng Vương)",
    privacy="隐私政策", bar=["电话", "导航", "Zalo", "WhatsApp"],
    switch="查看中文版",
),
"ru": dict(
    title="Cơm Nhà Phan Thiết – вьетнамская кухня в Фантьете",
    desc="Вьетнамская домашняя кухня в Фу Тхюи, Фантьет: рис в горшочке, морепродукты, хого «лау тха». 100–200 тыс. донгов на человека. Меню на русском.",
    eyebrow="Фу Тхюи · Фантьет · Вьетнам",
    tagline="Попробуешь — запомнишь, запомнишь — полюбишь",
    lead="Вьетнамские домашние блюда с рисом в горшочке, хого и фирменные блюда Фантьета. Морепродукты и зелень — свежие каждый день.",
    badges=["4,8 ★ в Google Картах", "Все блюда подаются с рисом в горшочке", "100 000–200 000 VND на человека"],
    call="Позвонить", dir="Маршрут", see_menu="Смотреть меню",
    addr_l="Адрес", hours_l="Часы работы", book_l="Бронирование",
    hours="Ежедневно 10:00–21:00", hours_link="Открыть в Google Картах",
    feat_h="Фирменные блюда и специалитеты Фантьета",
    feat_sub="Хого «лау тха» и салат из сырой рыбы «май» — визитная карточка Фантьета",
    tag="Специалитет Фантьета", from_tpl="от {p}",
    menu_h="Меню",
    menu_sub="Блюда подаются на общий стол вместе с рисом в керамическом горшочке (cơm thố). Дополнительный рис — за отдельную плату.",
    photo="Меню с фотографиями",
    sizes=["Малый", "Средний", "Большой"],
    note="Блюда дня зависят от свежего улова — уточняйте у персонала.",
    space_h="Наш интерьер", space_sub="Уютная атмосфера вьетнамского дома – столики внутри и на улице и детский уголок",
    cap_in="В зале", cap_out="Вход вечером – ищите жёлтую вывеску", hero_alt="Интерьер Cơm Nhà Phan Thiết",
    map_h="Как добраться", map_sub="F45 Tôn Thất Tùng, Phú Thủy – рядом с улицей Hùng Vương",
    privacy="Политика конфиденциальности", bar=["Позвонить", "Маршрут", "Zalo", "WhatsApp"],
    switch="Открыть на русском",
),
"ja": dict(
    title="Cơm Nhà Phan Thiết – ファンティエットのベトナム家庭料理",
    desc="ファンティエット・フートゥイ地区のベトナム家庭料理店。土鍋ご飯、煮物、新鮮な海鮮、名物「ラウター鍋」。お一人様10万〜20万ドン。日本語メニューあり。",
    eyebrow="フートゥイ · ファンティエット · ベトナム",
    tagline="一度食べたら忘れられない味",
    lead="土鍋ご飯と一緒に楽しむベトナムの家庭料理、鍋料理、ファンティエット名物。海鮮と野菜は毎日新鮮に仕入れています。",
    badges=["Googleマップ 4.8 ★", "全料理に土鍋ご飯付き", "お一人様 100,000〜200,000 VND"],
    call="電話で予約", dir="道順", see_menu="メニューを見る",
    addr_l="住所", hours_l="営業時間", book_l="ご予約",
    hours="毎日 10:00–21:00 営業", hours_link="Googleマップで見る",
    feat_h="おすすめ料理とファンティエット名物",
    feat_sub="ラウター鍋と生魚サラダ（ゴイ・カーマイ）はファンティエットを代表する料理です",
    tag="ファンティエット名物", from_tpl="{p}〜",
    menu_h="メニュー",
    menu_sub="料理はテーブルでシェアするスタイルで、土鍋ご飯（cơm thố）付きです。ご飯の追加は別料金です。",
    photo="写真付きメニューを見る",
    sizes=["小", "中", "大"],
    note="本日のおすすめは仕入れにより変わります。スタッフにお尋ねください。",
    space_h="店内の雰囲気", space_sub="ベトナムの家庭のような温かい空間 – 店内席・テラス席・キッズコーナー",
    cap_in="店内", cap_out="夕方の外観 – 黄色い看板が目印", hero_alt="Cơm Nhà Phan Thiết の店内",
    map_h="アクセス", map_sub="F45 Tôn Thất Tùng, Phú Thủy – Hùng Vương通りの近く",
    privacy="プライバシーポリシー", bar=["電話", "道順", "Zalo", "WhatsApp"],
    switch="日本語で見る",
),
"ko": dict(
    title="Cơm Nhà Phan Thiết – 판티엣 베트남 가정식 맛집",
    desc="판티엣 푸투이에 있는 베트남 가정식 식당. 뚝배기 밥, 조림 요리, 신선한 해산물과 판티엣 명물 '러우타' 전골. 1인 10만~20만 동. 한국어 메뉴.",
    eyebrow="푸투이 · 판티엣 · 베트남",
    tagline="한 번 맛보면 잊을 수 없는 맛",
    lead="뚝배기 밥과 함께 즐기는 베트남 가정식, 전골, 판티엣 명물 요리. 해산물과 채소는 매일 신선하게 준비합니다.",
    badges=["구글 지도 4.8 ★", "모든 요리에 뚝배기 밥 포함", "1인 100,000~200,000 VND"],
    call="전화 예약", dir="길찾기", see_menu="메뉴 보기",
    addr_l="주소", hours_l="영업시간", book_l="예약",
    hours="매일 10:00–21:00 영업", hours_link="구글 지도에서 보기",
    feat_h="대표 메뉴 & 판티엣 명물",
    feat_sub="러우타 전골과 생선회 샐러드는 판티엣을 대표하는 음식입니다",
    tag="판티엣 명물", from_tpl="{p}부터",
    menu_h="메뉴",
    menu_sub="요리는 함께 나눠 먹는 스타일이며 뚝배기 밥(cơm thố)이 함께 나옵니다. 밥 추가는 별도 요금입니다.",
    photo="사진 메뉴 보기",
    sizes=["소", "중", "대"],
    note="오늘의 특선은 재료 상황에 따라 달라집니다. 직원에게 문의해 주세요.",
    space_h="매장 분위기", space_sub="베트남 가정집 같은 아늑한 공간 – 실내석, 야외석, 어린이 놀이 코너",
    cap_in="매장 내부", cap_out="저녁의 매장 외관 – 노란 간판을 찾아주세요", hero_alt="Cơm Nhà Phan Thiết 매장 내부",
    map_h="오시는 길", map_sub="F45 Tôn Thất Tùng, Phú Thủy – Hùng Vương 거리 근처",
    privacy="개인정보 처리방침", bar=["전화", "길찾기", "Zalo", "WhatsApp"],
    switch="한국어로 보기",
),
}

# ---------------------------------------------------------------- MENU
# mỗi món: (vi, en, zh, ru, ja, ko, giá nghìn đồng | (nhỏ, vừa, lớn))
MENU = [
 ("goi", "🥗", ("Gỏi", "Salads & starters", "凉拌沙拉", "Салаты и закуски", "サラダ・前菜", "샐러드·전채"), [
  ("Gỏi xoài xanh tôm sú nướng", "Grilled tiger prawn & green mango salad", "青芒果烤虎虾沙拉", "Салат из зелёного манго с тигровыми креветками на гриле", "青マンゴーと焼きブラックタイガーのサラダ", "그린망고 구운 타이거새우 샐러드", 159),
  ("Gỏi sứa dưa leo hành tây", "Crispy jellyfish & cucumber salad", "黄瓜洋葱拌海蜇", "Салат из медузы с огурцом и луком", "クラゲときゅうりのサラダ", "해파리 오이 양파 샐러드", 149),
  ("Gỏi gà ta bắp chuối rau răm", "Free-range chicken & banana blossom salad", "香蓼芭蕉花拌土鸡", "Салат из домашней курицы с цветком банана", "地鶏とバナナの花のサラダ", "토종닭 바나나꽃 샐러드", 149),
  ("Gỏi bắp bò rau càng cua mắm me", "Beef shank & paddy herb salad, tamarind dressing", "罗望子酱拌牛腱", "Салат из говяжьей голяшки с тамариндовой заправкой", "牛すね肉とハーブのタマリンドサラダ", "소 사태 허브 샐러드(타마린드 소스)", 149),
  ("Gỏi cá mai Phan Thiết cuốn bánh tráng", "Phan Thiet raw “mai” fish salad with rice paper", "藩切生鱼沙拉配米纸卷", "Салат из сырой рыбы «май» по-фантьетски с рисовой бумагой", "ファンティエット名物 生魚サラダ ライスペーパー包み", "판티엣식 생선회 샐러드 라이스페이퍼 쌈", 169),
 ]),
 ("canh", "🍲", ("Canh", "Soups", "汤", "Супы", "スープ", "국·수프"), [
  ("Canh chua cá bớp lá me non", "Cobia sour soup with young tamarind leaves", "嫩罗望子叶军曹鱼酸汤", "Кислый суп с кобией и молодыми листьями тамаринда", "スギ（魚）と若いタマリンド葉の酸味スープ", "코비아 새콤한 국(어린 타마린드 잎)", 149),
  ("Canh sườn non củ sen cà rốt", "Pork rib soup with lotus root & carrot", "莲藕胡萝卜排骨汤", "Суп из свиных рёбрышек с корнем лотоса", "豚スペアリブと蓮根のスープ", "돼지갈비 연근 당근국", 139),
  ("Canh bí đỏ nấu tôm đất", "Pumpkin & river shrimp soup", "南瓜河虾汤", "Тыквенный суп с речными креветками", "かぼちゃと川エビのスープ", "단호박 민물새우국", 109),
  ("Canh hến nấu khế chua thì là", "Baby clam, starfruit & dill soup", "杨桃莳萝蚬子汤", "Суп из мелких моллюсков с карамболой и укропом", "シジミとスターフルーツ、ディルのスープ", "재첩 스타프루트 딜 국", 119),
  ("Canh cua rau đay mồng tơi mướp hương", "Field crab soup with jute leaves & luffa", "田蟹野菜丝瓜汤", "Суп из полевого краба с джутовыми листьями и люффой", "田ガニと青菜、ヘチマのスープ", "논게 채소 수세미국", 119),
 ]),
 ("thit", "🍖", ("Món mặn về thịt", "Meat dishes", "肉类菜", "Мясные блюда", "肉料理", "고기 요리"), [
  ("Thịt ba chỉ kho nước dừa trứng vịt", "Pork belly braised in coconut water with duck eggs", "椰汁卤五花肉配鸭蛋", "Свиная грудинка, тушённая в кокосовой воде, с утиными яйцами", "豚バラと鴨卵のココナッツ煮", "코코넛 워터 삼겹살 오리알 조림", 149),
  ("Gà ta kho gừng tiêu xanh", "Free-range chicken braised with ginger & green peppercorns", "姜丝青胡椒焖土鸡", "Домашняя курица, тушённая с имбирём и зелёным перцем", "地鶏の生姜と青胡椒煮", "토종닭 생강 청후추 조림", 179),
  ("Ba rọi cháy cạnh mắm ruốc sả", "Crispy pork belly with lemongrass & shrimp paste", "香茅虾酱煎五花肉", "Хрустящая свиная грудинка с лемонграссом и креветочной пастой", "カリカリ豚バラのレモングラス・エビ味噌炒め", "바삭한 삼겹살 레몬그라스 새우젓 볶음", 159),
  ("Bò kho sả nghệ", "Beef braised with lemongrass & turmeric", "香茅姜黄焖牛肉", "Говядина, тушённая с лемонграссом и куркумой", "牛肉のレモングラスとターメリック煮", "소고기 레몬그라스 강황 조림", 199),
  ("Sườn non ram mặn tỏi ớt", "Caramelised pork ribs with garlic & chilli", "蒜辣焦糖排骨", "Карамелизованные свиные рёбрышки с чесноком и чили", "豚スペアリブのにんにく唐辛子甘辛煮", "마늘 고추 돼지갈비 조림", 169),
 ]),
 ("ca", "🐟", ("Món mặn về cá", "Fish dishes", "鱼类菜", "Рыбные блюда", "魚料理", "생선 요리"), [
  ("Cá bớp kho tộ tiêu xanh", "Clay-pot braised cobia with green peppercorns", "青胡椒砂锅焖军曹鱼", "Кобия, тушённая в глиняном горшке с зелёным перцем", "スギ（魚）の土鍋煮 青胡椒風味", "코비아 뚝배기 조림(청후추)", 199),
  ("Cá nục kho thơm ớt xiêm", "Round scad braised with pineapple & bird’s eye chilli", "菠萝辣椒焖鲹鱼", "Ставрида, тушённая с ананасом и острым перцем", "ムロアジのパイナップル唐辛子煮", "전갱이 파인애플 고추 조림", 149),
  ("Cá thu sốt cà chua hành thì là", "Mackerel in tomato & dill sauce", "番茄莳萝汁马鲛鱼", "Скумбрия в томатном соусе с укропом", "サワラのトマト・ディルソース", "삼치 토마토 딜 소스", 189),
  ("Cá lóc kho nghệ", "Snakehead fish braised with turmeric", "姜黄焖黑鱼", "Змееголов, тушённый с куркумой", "雷魚のターメリック煮", "가물치 강황 조림", 169),
  ("Cá chim biển chiên mắm xoài", "Crispy pomfret with green mango fish sauce", "青芒鱼露炸鲳鱼", "Хрустящий морской помфрет с соусом из зелёного манго", "マナガツオの揚げ物 青マンゴーソース", "바삭한 병어 튀김 그린망고 소스", 229),
 ]),
 ("xao", "🦐", ("Thịt / Hải sản xào", "Wok-fried meat & seafood", "小炒肉类·海鲜", "Жареное мясо и морепродукты", "肉・海鮮の炒め物", "고기·해산물 볶음"), [
  ("Mực lá xào sa tế cần tây", "Squid stir-fried with sate & celery", "沙爹西芹炒鱿鱼", "Кальмар, жаренный с сате и сельдереем", "イカのサテー炒め セロリ添え", "오징어 사테 셀러리 볶음", 189),
  ("Bò xào lá lốt hành tây", "Beef stir-fried with lolot leaves & onion", "假蒟叶洋葱炒牛肉", "Говядина, жаренная с листьями лолот и луком", "牛肉とロロット葉、玉ねぎの炒め物", "소고기 롯잎 양파 볶음", 199),
  ("Ba chỉ heo xào dưa chua", "Pork belly with pickled mustard greens", "酸菜炒五花肉", "Свиная грудинка с квашеной горчичной зеленью", "豚バラと高菜漬けの炒め物", "삼겹살 갓절임 볶음", 149),
  ("Tôm sú xào bông thiên lý", "Tiger prawns with tonkin jasmine flowers", "夜来香花炒虎虾", "Тигровые креветки с цветами телосмы", "ブラックタイガーとテロスマの花炒め", "타이거새우 텔로스마꽃 볶음", 209),
 ]),
 ("rau", "🥬", ("Rau xào", "Stir-fried vegetables", "炒时蔬", "Жареные овощи", "野菜炒め", "채소 볶음"), [
  ("Bông bí xào tỏi", "Pumpkin blossoms with garlic", "蒜炒南瓜花", "Цветы тыквы с чесноком", "かぼちゃの花のにんにく炒め", "호박꽃 마늘 볶음", 89),
  ("Rau muống xào tỏi chảo nóng", "Water spinach with garlic", "蒜蓉炒空心菜", "Водяной шпинат с чесноком", "空芯菜のにんにく炒め", "공심채 마늘 볶음", 79),
  ("Cải thìa nấm đông cô xào dầu hào", "Bok choy & shiitake in oyster sauce", "蚝油香菇炒小白菜", "Бок-чой и шиитаке в устричном соусе", "チンゲン菜と椎茸のオイスターソース炒め", "청경채 표고버섯 굴소스 볶음", 99),
  ("Đậu bắp xào chao sa tế nhẹ", "Okra with fermented bean curd & sate", "腐乳沙爹炒秋葵", "Бамия с ферментированным тофу и сате", "オクラの腐乳サテー炒め", "오크라 삭힌 두부 사테 볶음", 89),
  ("Bông cải xanh xào tỏi ớt khô", "Broccoli with garlic & dried chilli", "干辣椒蒜炒西兰花", "Брокколи с чесноком и сушёным чили", "ブロッコリーのにんにく唐辛子炒め", "브로콜리 마늘 건고추 볶음", 99),
 ]),
 ("lau", "🔥", ("Lẩu", "Hotpot", "火锅", "Хого (суп-фондю)", "鍋料理", "전골"), [
  ("Lẩu thả Phan Thiết phiên bản gia đình", "Phan Thiet “lẩu thả” heritage hotpot (family style)", "藩切特色撒料火锅（家庭版）", "Фантьетский хого «лау тха» (семейный)", "ファンティエット名物「ラウター」鍋（ファミリー版）", "판티엣 전통 '러우타' 전골(가족용)", (259, 379, 469)),
  ("Lẩu cá bớp lá giang", "Cobia hotpot with sour giang leaves", "酸藤叶军曹鱼火锅", "Хого с кобией и кислыми листьями жианг", "スギ（魚）と酸味の葉の鍋", "코비아 새콤한 잎 전골", (249, 369, 469)),
  ("Lẩu hải sản chua cay", "Spicy & sour seafood hotpot", "酸辣海鲜火锅", "Кисло-острый хого с морепродуктами", "海鮮の酸辣鍋", "새콤 매콤 해산물 전골", (279, 369, 469)),
  ("Lẩu gà lá é", "Chicken hotpot with lemon basil", "柠檬罗勒鸡肉火锅", "Хого с курицей и лимонным базиликом", "鶏肉とレモンバジルの鍋", "닭고기 레몬바질 전골", (229, 319, 419)),
  ("Lẩu riêu cua bắp bò", "Crab paste & beef shank hotpot", "蟹膏牛腱火锅", "Хого с крабовой пастой и говяжьей голяшкой", "カニ味噌と牛すね肉の鍋", "게살 소 사태 전골", (259, 349, 439)),
 ]),
 ("dacbiet", "⭐", ("Món theo ngày", "Today’s specials", "每日特色菜", "Блюда дня", "本日のおすすめ", "오늘의 특선"), [
  ("Tôm nướng muối ớt", "Grilled shrimp with chilli salt", "椒盐烤虾", "Креветки на гриле с солью и чили", "エビの塩唐辛子焼き", "새우 소금고추 구이", 139),
  ("Rau củ luộc kho quẹt", "Boiled vegetables with caramelised fish sauce dip", "水煮时蔬配焦糖鱼露酱", "Отварные овощи с карамелизованным рыбным соусом", "茹で野菜 甘辛魚醤だれ添え", "데친 채소와 캐러멜 피시소스 딥", 99),
  ("Mực lá nướng sa tế", "Grilled squid with satay sauce", "沙爹烤鱿鱼", "Кальмар на гриле с соусом сате", "イカのサテー焼き", "오징어 사테 구이", 249),
  ("Vịt tiềm", "Herbal braised duck", "药膳炖鸭", "Утка, тушённая с травами", "鴨の薬膳煮込み", "한방 오리찜", 259),
  ("Canh bầu nấu tôm", "Bottle gourd soup with shrimp", "葫芦瓜鲜虾汤", "Суп из бутылочной тыквы с креветками", "夕顔とエビのスープ", "박 새우국", 109),
  ("Canh sườn non cải chua", "Pork rib soup with pickled mustard greens", "酸菜排骨汤", "Суп из свиных рёбрышек с квашеной горчичной зеленью", "豚スペアリブと高菜漬けのスープ", "돼지갈비 갓절임국", 139),
  ("Cá khô đổng chiên", "Fried dried threadfin bream", "炸金线鱼干", "Жареная вяленая рыба нитепёр", "イトヨリダイの干物揚げ", "실꼬리돔 건어물 튀김", 189),
  ("Chả cá chiên", "Fried fish cakes", "炸鱼饼", "Жареные рыбные котлеты", "揚げさつま揚げ", "생선전 튀김", 119),
  ("Mẹt chả cuốn cá trích", "Herring fish roll platter", "鲱鱼卷拼盘", "Сет рулетов с сельдью", "ニシンの包み料理プレート", "청어 쌈 플래터", 219),
  ("Mẹt cá chim nướng", "Grilled pomfret platter", "烤鲳鱼拼盘", "Помфрет на гриле (сет)", "マナガツオの焼き物プレート", "병어 구이 플래터", 229),
  ("Mực lá hấp gừng", "Steamed squid with ginger", "姜蒸鱿鱼", "Кальмар на пару с имбирём", "イカの生姜蒸し", "오징어 생강찜", 249),
  ("Mắm chưng", "Steamed fermented fish custard", "蒸鱼酱蛋羹", "Паровой омлет с ферментированной рыбой", "発酵魚の蒸し卵", "발효 생선 계란찜", 49),
 ]),
 ("trangmieng", "🍮", ("Tráng miệng", "Desserts", "甜品", "Десерты", "デザート", "디저트"), [
  ("Sữa chua nhà làm", "Homemade yogurt", "自制酸奶", "Домашний йогурт", "自家製ヨーグルト", "수제 요거트", 12),
  ("Sữa bắp nhà làm", "Homemade corn milk", "自制玉米奶", "Домашнее кукурузное молоко", "自家製コーンミルク", "수제 옥수수 우유", 15),
  ("Chè dưỡng nhan", "Herbal sweet soup", "养颜甜汤", "Травяной сладкий суп «че»", "美容薬膳チェー", "한방 디저트 수프(쩨)", 25),
  ("Bánh flan nhà làm", "Homemade palm sugar flan", "自制椰糖布丁", "Домашний флан с пальмовым сахаром", "自家製パームシュガープリン", "수제 팜슈거 푸딩", 25),
 ]),
 ("uong", "🥤", ("Thức uống", "Drinks", "饮品", "Напитки", "ドリンク", "음료"), [
  ("Chanh muối · Sương sáo hạt chia · Trà tắc", "Salted lime · Grass jelly & chia · Kumquat iced tea", "咸柠檬汁 · 仙草奇亚籽 · 金桔冰茶", "Солёный лайм · Травяное желе с чиа · Чай с кумкватом", "塩レモン・仙草チアシード・金柑アイスティー", "소금 라임 · 선초 젤리 치아씨드 · 금귤 아이스티", 20),
  ("Đá me", "Tamarind iced drink", "罗望子冰饮", "Тамариндовый напиток со льдом", "タマリンドドリンク", "타마린드 음료", 35),
  ("Nước ép dưa hấu · Nước ép thơm", "Watermelon juice · Pineapple juice", "西瓜汁 · 菠萝汁", "Арбузный сок · Ананасовый сок", "スイカジュース・パイナップルジュース", "수박 주스 · 파인애플 주스", 30),
  ("Dừa xiêm tươi", "Fresh coconut", "新鲜椰子", "Свежий кокос", "フレッシュココナッツ", "생 코코넛", 20),
  ("Coke · Coke Light · Sprite · 7up", "Coke · Coke Light · Sprite · 7up", "可乐 · 轻怡可乐 · 雪碧 · 七喜", "Coca-Cola · Coca-Cola Light · Sprite · 7Up", "コーラ・コーラライト・スプライト・セブンアップ", "콜라 · 콜라 라이트 · 스프라이트 · 세븐업", 15),
  ("Trà bình · Nước khoáng", "Iced tea (pot) · Mineral water", "冰茶（壶）· 矿泉水", "Чай со льдом (чайник) · Минеральная вода", "アイスティー（ポット）・ミネラルウォーター", "아이스티(주전자) · 생수", 10),
  ("Tiger bạc 250ml", "Tiger Crystal beer 250ml", "老虎水晶啤酒 250ml", "Пиво Tiger Crystal 250 мл", "タイガークリスタル（ビール）250ml", "타이거 크리스탈 맥주 250ml", 19),
  ("Heineken 250ml", "Heineken beer 250ml", "喜力啤酒 250ml", "Пиво Heineken 250 мл", "ハイネケン 250ml", "하이네켄 250ml", 22),
 ]),
]

# ảnh nổi bật: bản -xs (360px) cho điện thoại, -sm (560px) nếu có, bản gốc cho màn hình nét
# Bộ ảnh "Không gian quán" theo nhóm (tab). Ảnh: img/kg/<slug>-sm.webp (600x400, lưới) + <slug>.webp (lớn, slide).
# "cap_in"/"cap_out" = 2 ảnh cũ ở img/ dùng chú thích trong UI. Tên nhóm & chú thích theo thứ tự LANGS.
KG_GROUPS = [
 (('Trong nhà', 'Indoors', '室内', 'В зале', '店内', '실내'), [
  ("/img/khong-gian-2", "cap_in"),
  ("/img/kg/phong-dong-khach", ('Phòng ăn đông khách buổi trưa', 'A busy dining room at lunchtime', '午间热闹的用餐区', 'Зал в обеденное время', 'にぎわうランチタイムの店内', '점심시간의 붐비는 홀')),
  ("/img/kg/phong-an", ('Phòng ăn nhiều cây xanh', 'Dining room with plenty of greenery', '绿植环绕的用餐区', 'Зал с зеленью', '緑あふれる客席', '초록 식물이 가득한 홀')),
  ("/img/kg/ban-bay-san", ('Bàn ăn bày chén sứ hoa lam', 'Tables laid with blue-and-white porcelain', '摆着青花瓷碗的餐桌', 'Столы с бело-синим фарфором', '青花磁器が並ぶテーブル', '청화 자기가 놓인 테이블')),
  ("/img/kg/goc-trong-nha", ('Góc phòng ăn nhiều cây xanh và ánh nắng', 'A sunny, leafy corner of the dining room', '阳光与绿植环绕的用餐角', 'Солнечный уголок зала с растениями', '日差しと緑の客席コーナー', '햇살과 식물이 가득한 홀 한쪽')),
  ("/img/kg/dan-guitar", ('Tường bản đồ hoa đỏ và đàn guitar', 'Red-flower map wall and live guitar', '红花地图墙与吉他弹唱', 'Стена-карта из красных цветов и гитара', '赤い花の地図の壁とギター演奏', '붉은 꽃 지도 벽과 기타 연주')),
  ("/img/kg/tranh-den-non", ('Tranh đồng lúa và đèn nón lá', 'Rice-field painting and conical-hat lamps', '稻田画与斗笠吊灯', 'Картина с рисовым полем и лампы-шляпы', '田んぼの絵とノンラーのランプ', '논 풍경화와 삿갓 조명')),
  ("/img/kg/phong-rieng", ('Phòng tường xanh với tranh biển', 'Green room with a seaside painting', '挂着海景画的绿色包间', 'Зелёный зал с морской картиной', '海の絵が飾られた緑の部屋', '바다 그림이 걸린 초록 방')),
 ]),
 (('Ngoài trời', 'Outdoors', '户外', 'На улице', 'テラス・外観', '야외'), [
  ("/img/mat-tien", "cap_out"),
  ("/img/kg/mat-tien-den", ('Mặt tiền rực đèn với biển hiệu', 'Our lit-up front and sign', '灯光点亮的店面招牌', 'Фасад с вывеской в огнях', 'ライトアップされた外観と看板', '불 밝힌 매장 외관과 간판')),
  ("/img/kg/ban-ngoai-troi", ('Bàn ngoài trời dưới tán cây', 'Outdoor tables under the tree', '树荫下的户外餐桌', 'Столики на улице под деревом', '木の下のテラス席', '나무 아래 야외 테이블')),
  ("/img/kg/an-ngoai-troi", ('Gia đình dùng bữa ngoài trời', 'A family dining outdoors', '一家人在户外用餐', 'Семья обедает на улице', 'テラス席で食事する家族', '야외에서 식사하는 가족')),
  ("/img/kg/co-tuong", ('Đánh cờ tướng bên bàn ngoài trời', 'Chinese chess at an outdoor table', '户外桌边下象棋', 'Китайские шахматы на улице', 'テラス席でシャンチー（中国将棋）', '야외 테이블에서 장기')),
  ("/img/kg/co-tuong-tra", ('Bàn cờ tướng, trà và món nhắm', 'Chess board, tea and snacks', '象棋、茶与小菜', 'Шахматы, чай и закуски', '将棋盤とお茶とおつまみ', '장기판과 차, 안주')),
  ("/img/kg/san-buoi-toi", ('Sân ngoài trời buổi tối', 'Outdoor patio in the evening', '傍晚的户外座位', 'Летняя веранда вечером', '夕暮れのテラス席', '저녁의 야외 테라스')),
 ]),
 (('Góc trẻ em', "Kids' corner", '儿童角', 'Детский уголок', 'キッズコーナー', '키즈 코너'), [
  ("/img/kg/goc-tre-em", ('Góc vui chơi cho trẻ em', "Kids' play corner", '儿童游乐角', 'Детский игровой уголок', 'キッズコーナー', '어린이 놀이 코너')),
  ("/img/kg/tre-em-ban", ('Bàn ghế gỗ nhỏ cho bé', 'Small wooden tables and chairs for kids', '儿童专用小木桌椅', 'Детские деревянные столики и стулья', '子ども用の木のテーブルと椅子', '아이용 작은 나무 테이블과 의자')),
  ("/img/kg/tre-em-co-vua", ('Cờ vua, tháp gỗ và quả địa cầu', 'Chess, stacking blocks and a globe', '国际象棋、叠叠乐和地球仪', 'Шахматы, башня из брусков и глобус', 'チェス、積み木タワー、地球儀', '체스, 젠가, 지구본')),
  ("/img/kg/do-choi-go", ('Đồ chơi gỗ và quả địa cầu', 'Wooden toys and a globe', '木制玩具和地球仪', 'Деревянные игрушки и глобус', '木のおもちゃと地球儀', '나무 장난감과 지구본')),
  ("/img/kg/tre-em-thap-go", ('Tháp gỗ và sách cho bé', 'Wooden block tower and books for kids', '叠叠乐和儿童读物', 'Башня из брусков и детские книги', '積み木と子ども向けの本', '젠가와 어린이 책')),
  ("/img/kg/be-long-den", ('Các bé chơi lồng đèn', 'Children playing with lanterns', '孩子们在玩灯笼', 'Дети играют с фонариками', 'ちょうちんで遊ぶ子どもたち', '등불을 가지고 노는 아이들')),
  ("/img/kg/be-gai-long-den", ('Bé gái với lồng đèn ngôi sao', 'A little girl with a star lantern', '手拿星星灯笼的小女孩', 'Девочка со звёздным фонариком', '星のちょうちんを持つ女の子', '별 등불을 든 여자아이')),
  ("/img/kg/be-ve-mat", ('Bé vẽ mặt vui vẻ', 'Face painting fun', '开心的面部彩绘', 'Аквагрим для детей', 'フェイスペイントを楽しむ子ども', '페이스 페인팅을 즐기는 아이')),
 ]),
 (('Tiệc & sinh nhật', 'Parties & birthdays', '派对与生日', 'Праздники', 'パーティー・誕生日', '파티 & 생일'), [
  ("/img/kg/tiec-ban-hoa", ('Bàn tiệc trang trí hoa', 'Party table decorated with flowers', '鲜花装饰的宴会桌', 'Праздничный стол с цветами', '花で飾ったパーティーテーブル', '꽃으로 장식한 파티 테이블')),
  ("/img/kg/tiec-ban-dai", ('Bàn tiệc dài bày sẵn chén sứ', 'Long party table set with porcelain', '摆好瓷器的长宴会桌', 'Длинный банкетный стол', '器が並ぶ長いパーティーテーブル', '도자기가 놓인 긴 파티 테이블')),
  ("/img/kg/tiec-sinh-nhat", ('Trang trí tiệc sinh nhật', 'Birthday party decorations', '生日派对布置', 'Оформление дня рождения', '誕生日パーティーの飾り付け', '생일 파티 장식')),
  ("/img/kg/tiec-hoa-giay", ('Hoa giấy và bóng bay trang trí tiệc', 'Paper flowers and balloons for parties', '派对用纸花和气球', 'Бумажные цветы и шары для праздника', 'パーティー用のペーパーフラワーと風船', '파티용 종이꽃과 풍선')),
 ]),
 (('Góc check-in', 'Photo spots', '打卡角', 'Фотозоны', 'フォトスポット', '포토존'), [
  ("/img/kg/checkin-ban-do", ('Tường bản đồ Việt Nam bằng hoa đỏ', 'Vietnam map wall of red flowers', '红花拼成的越南地图墙', 'Карта Вьетнама из красных цветов', '赤い花のベトナム地図の壁', '붉은 꽃으로 만든 베트남 지도 벽')),
  ("/img/kg/checkin-xe-hoa", ('Xe đạp chở hoa trước quán', 'Flower bicycle at the entrance', '门前载满鲜花的自行车', 'Велосипед с цветами у входа', '店先の花の自転車', '입구의 꽃 자전거')),
  ("/img/kg/checkin-bi-ngo", ('Góc trang trí bí ngô', 'Pumpkin decoration corner', '南瓜装饰角', 'Уголок с тыквами', 'かぼちゃの飾りコーナー', '호박 장식 코너')),
  ("/img/kg/checkin-doc-sach", ('Đọc sách bên bàn hoa hướng dương', 'Reading by the sunflower table', '向日葵桌旁读书', 'Чтение у столика с подсолнухами', 'ひまわりのテーブルで読書', '해바라기 테이블에서 독서')),
  ("/img/kg/checkin-tuong-non", ('Chụp ảnh bên tường nón lá', 'Photo by the conical-hat wall', '斗笠墙前留影', 'Фото у стены из шляп нон-ла', 'ノンラーの壁の前で記念写真', '논라 벽 앞에서 사진')),
  ("/img/kg/checkin-non-la", ('Góc nón lá và hoa', 'Conical hats and flowers', '斗笠与花', 'Шляпы нон-ла и цветы', 'ノンラーと花', '논라와 꽃')),
  ("/img/kg/bien-ve-an-com", ('Biển gỗ “Về ăn cơm!”', '“Come home for dinner!” wooden sign', '“回家吃饭！”木牌', 'Табличка «Домой обедать!»', '「ごはんに帰ろう！」の木の看板', '‘밥 먹으러 와요!’ 나무 팻말')),
 ]),
 (('Chi tiết nhỏ', 'Little details', '细节', 'Детали', 'こだわり', '디테일'), [
  ("/img/kg/am-tra-mon-kem", ('Ấm trà và các món ăn kèm', 'Teapots and side dishes', '茶壶和小菜', 'Чайники и закуски', '急須と小鉢', '찻주전자와 곁들임 반찬')),
  ("/img/kg/chen-su", ('Chén sứ và tách trà trên khay tre', 'Porcelain bowl and tea cup on a bamboo tray', '竹托盘上的瓷碗和茶杯', 'Фарфоровая пиала и чашка на бамбуковом подносе', '竹のトレーに磁器の器と湯のみ', '대나무 쟁반 위 도자기 그릇과 찻잔')),
  ("/img/kg/tra-hoa-ly", ('Ấm trà và hoa ly trên bàn', 'Teapot and lilies on the table', '桌上的茶壶和百合', 'Чайник и лилии на столе', 'テーブルのティーポットとユリ', '테이블 위 찻주전자와 백합')),
  ("/img/kg/mam-com", ('Mâm cơm gia đình', 'A family-style spread', '家常菜一桌', 'Семейный стол', '家庭料理の食卓', '가정식 한 상')),
  ("/img/kg/phuc-vu", ('Nhân viên mang nước ra bàn', 'Staff serving a drink', '服务员送上饮品', 'Официант приносит напиток', 'ドリンクを運ぶスタッフ', '음료를 서빙하는 직원')),
  ("/img/kg/trai-cay", ('Góc trái cây tươi: dừa, dưa hấu, thơm', 'Fresh fruit corner: coconuts, watermelon, pineapple', '新鲜水果角：椰子、西瓜、菠萝', 'Свежие фрукты: кокосы, арбуз, ананас', '新鮮なフルーツ：ココナッツ、スイカ、パイナップル', '신선한 과일: 코코넛, 수박, 파인애플')),
  ("/img/kg/bang-anh", ('Bảng ảnh kỷ niệm của khách', "Wall of guests' photo memories", '顾客的照片留念墙', 'Стена с фотографиями гостей', 'お客さまの思い出写真ボード', '손님들의 추억 사진 보드')),
 ]),
]

FEAT_W = {"lau-tha": (630, False), "goi-ca-mai": (900, True), "ca-chim": (900, True), "suon-ram": (850, True)}


def srcset_feat(img):
    full, has_sm = FEAT_W[img]
    parts = [f"/img/{img}-xs.webp 360w"] + ([f"/img/{img}-sm.webp 560w"] if has_sm else []) + [f"/img/{img}.webp {full}w"]
    return f' srcset="{", ".join(parts)}" sizes="(max-width:720px) 46vw, 270px"'




def kg_gallery(lang):
    """Mục không gian: tab theo nhóm + lưới ảnh; bấm ảnh = slide trong nhóm (lightbox không chú thích)."""
    t = UI[lang]; i = LANGS.index(lang)
    tabs = "".join(f'<button type="button" class="kgtab{" on" if k == 0 else ""}" data-k="{k}">{e(name[i])}</button>'
                   for k, (name, _) in enumerate(KG_GROUPS))
    sets = []
    for k, (_, items) in enumerate(KG_GROUPS):
        cells = "".join(
            f'<button type="button" class="zoom" data-full="{src}.webp" aria-label="{e(t[cap] if isinstance(cap, str) else cap[i])}">'
            f'<img src="{src}-sm.webp" alt="{e(t[cap] if isinstance(cap, str) else cap[i])}" width="600" height="400" loading="lazy"></button>'
            for src, cap in items)
        sets.append(f'<div class="sgrid kgset" data-k="{k}"{"" if k == 0 else " hidden"}>{cells}</div>')
    return f'<div class="kgtabs">{tabs}</div>' + "".join(sets)


def dish_slug(vi_name):
    """'Gỏi cá mai Phan Thiết' -> 'goi-ca-mai-phan-thiet' (tên file ảnh trong img/mon/)."""
    import unicodedata
    s = unicodedata.normalize("NFD", vi_name.replace("đ", "d").replace("Đ", "D"))
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn").lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def dish_img(vi_name):
    """Ảnh món (cắt từ menu) nếu có: img/mon/<slug>-s.webp (nhỏ) + <slug>.webp (lớn)."""
    slug = dish_slug(vi_name)
    return slug if os.path.exists(os.path.join(ROOT, "img", "mon", slug + "-s.webp")) else None


# món nổi bật có ảnh: (ảnh, mã danh mục, chỉ số món, là đặc sản?)
FEATURED = [("lau-tha", "lau", 0, True), ("goi-ca-mai", "goi", 4, True),
            ("ca-chim", "ca", 4, False), ("suon-ram", "thit", 4, False)]

ICON = {
 "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "chat": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H8l-4 4V6a2 2 0 0 1 2-2z"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm1 10.4 3.2 1.9-.8 1.3L11 13V7h2z"/></svg>',
 "menu": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16v2H4zm0 5h16v2H4zm0 5h10v2H4z"/></svg>',
}

LI = LANGS.index


def e(s):
    return html.escape(s, quote=True)



GLOBE = ('<svg class="globe" viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.8">'
         '<circle cx="12" cy="12" r="9.2"/><path d="M2.8 12h18.4M12 2.8c2.6 2.6 3.9 5.6 3.9 9.2s-1.3 6.6-3.9 9.2'
         'M12 2.8C9.4 5.4 8.1 8.4 8.1 12s1.3 6.6 3.9 9.2"/></svg>')


def lang_menu(lang, items):
    """Nút chọn ngôn ngữ dạng thả xuống (bấm mới sổ ra)."""
    return (f'<details class="langsel"><summary aria-label="Language / Ngôn ngữ">{GLOBE}'
            f'<span class="ll">{LANG_LABEL[lang]}</span><span class="ls">{LANG_SHORT[lang]}</span>'
            f'<svg class="caret" viewBox="0 0 12 12" width="10" height="10"><path d="M2 4l4 4 4-4" fill="none" '
            f'stroke="currentColor" stroke-width="1.8"/></svg></summary>'
            f'<nav class="langs" aria-label="Language">{items}</nav></details>')

def page_url(lang):
    return SITE + ("/" if lang == "vi" else f"/{lang}/")


def home_path(lang):
    return "/" if lang == "vi" else f"/{lang}/"


def privacy_path(lang):
    return "/chinh-sach-bao-mat/" if lang == "vi" else f"/{lang}/privacy/"


# ---------------------------------------------------------------- PRIVACY
# mỗi mục: (tiêu đề, [đoạn văn | ("tên", "nội dung")])
GPOL = "https://policies.google.com/privacy?hl="
PRIVACY = {
"vi": dict(h="Chính sách bảo mật", upd="Cập nhật: 30/11/2026", back="← Về trang Cơm Nhà Phan Thiết",
  gp="Chính sách quyền riêng tư của Google", contact="Mọi câu hỏi về chính sách này, vui lòng liên hệ:",
  s=[("1. Thông tin chúng tôi thu thập trên website",
      ["Website này chỉ hiển thị thực đơn và thông tin liên hệ của quán. Chúng tôi không yêu cầu bạn đăng ký tài khoản, không có biểu mẫu nhập thông tin và không bán hàng trực tuyến."]),
     ("2. Dịch vụ bên thứ ba",
      [("Google Maps", "bản đồ nhúng do Google cung cấp và tuân theo {gp}."),
       ("Google Ads", "khi bạn đến từ quảng cáo của quán, Google có thể ghi nhận lượt nhấp theo chính sách của Google."),
       ("Zalo / điện thoại", "khi bạn bấm nút Gọi hoặc Zalo, cuộc trò chuyện diễn ra trực tiếp trên ứng dụng tương ứng.")]),
     ("3. Ứng dụng báo cáo nội bộ",
      ["Cơm Nhà Phan Thiết sử dụng một ứng dụng nội bộ (\"CNPT Ads Report\") để đọc số liệu quảng cáo từ chính tài khoản Google Ads của quán, phục vụ việc báo cáo và tối ưu quảng cáo. Ứng dụng chỉ truy cập dữ liệu của tài khoản thuộc sở hữu của quán, không thu thập dữ liệu của khách hàng và không chia sẻ dữ liệu cho bên thứ ba."]),
     ("4. Liên hệ", None)]),
"en": dict(h="Privacy policy", upd="Last updated: 30 November 2026", back="← Back to Cơm Nhà Phan Thiết",
  gp="Google Privacy Policy", contact="If you have any questions about this policy, please contact us:",
  s=[("1. Information we collect on this website",
      ["This website only shows our menu and contact details. We do not ask you to create an account, there are no forms to fill in, and we do not sell anything online."]),
     ("2. Third-party services",
      [("Google Maps", "the embedded map is provided by Google and is subject to the {gp}."),
       ("Google Ads", "when you arrive from one of our ads, Google may record the click under its own policies."),
       ("Zalo / phone", "when you tap Call or Zalo, the conversation takes place directly in that app.")]),
     ("3. Internal reporting app",
      ["Cơm Nhà Phan Thiết uses an internal app (\"CNPT Ads Report\") to read advertising statistics from the restaurant’s own Google Ads account for reporting and optimisation. The app only accesses the account owned by the restaurant, collects no customer data and shares no data with third parties."]),
     ("4. Contact", None)]),
"zh": dict(h="隐私政策", upd="更新日期：2026年11月30日", back="← 返回 Cơm Nhà Phan Thiết",
  gp="《Google 隐私权政策》", contact="如对本政策有任何疑问，请联系：",
  s=[("1. 本网站收集的信息",
      ["本网站仅展示本店的菜单和联系方式。我们不要求您注册账户，没有需要填写的表单，也不进行在线销售。"]),
     ("2. 第三方服务",
      [("Google 地图", "嵌入的地图由 Google 提供，适用{gp}。"),
       ("Google Ads", "当您通过本店广告访问时，Google 可能会依据其政策记录点击。"),
       ("Zalo / 电话", "当您点击“电话”或“Zalo”时，沟通将直接在相应的应用中进行。")]),
     ("3. 内部报告应用",
      ["Cơm Nhà Phan Thiết 使用一款内部应用（“CNPT Ads Report”）读取本店自有 Google Ads 账户的广告数据，用于报告和优化广告。该应用仅访问本店拥有的账户，不收集任何顾客数据，也不向第三方共享数据。"]),
     ("4. 联系方式", None)]),
"ru": dict(h="Политика конфиденциальности", upd="Обновлено: 30 ноября 2026 г.", back="← Вернуться на сайт Cơm Nhà Phan Thiết",
  gp="Политикой конфиденциальности Google", contact="По вопросам, связанным с этой политикой, обращайтесь:",
  s=[("1. Какие данные собирает сайт",
      ["Сайт только показывает меню и контактные данные ресторана. Мы не просим регистрироваться, на сайте нет форм для заполнения, и мы ничего не продаём онлайн."]),
     ("2. Сторонние сервисы",
      [("Google Карты", "встроенная карта предоставляется Google и регулируется {gp}."),
       ("Google Ads", "если вы перешли по нашей рекламе, Google может зафиксировать клик в соответствии со своими правилами."),
       ("Zalo / телефон", "при нажатии «Позвонить» или «Zalo» общение происходит напрямую в соответствующем приложении.")]),
     ("3. Внутреннее приложение для отчётов",
      ["Cơm Nhà Phan Thiết использует внутреннее приложение («CNPT Ads Report») для чтения рекламной статистики собственного аккаунта Google Ads ресторана в целях отчётности и оптимизации. Приложение имеет доступ только к аккаунту ресторана, не собирает данные клиентов и не передаёт данные третьим лицам."]),
     ("4. Контакты", None)]),
"ja": dict(h="プライバシーポリシー", upd="最終更新日：2026年11月30日", back="← Cơm Nhà Phan Thiết トップへ戻る",
  gp="Googleのプライバシーポリシー", contact="本ポリシーに関するお問い合わせ：",
  s=[("1. 本サイトで収集する情報",
      ["本サイトは当店のメニューと連絡先を掲載しているのみです。アカウント登録や入力フォームはなく、オンライン販売も行っていません。"]),
     ("2. 第三者サービス",
      [("Googleマップ", "埋め込み地図はGoogleが提供しており、{gp}が適用されます。"),
       ("Google広告", "当店の広告から来訪された場合、Googleが同社のポリシーに基づきクリックを記録することがあります。"),
       ("Zalo／電話", "「電話」または「Zalo」をタップすると、やり取りは各アプリ上で直接行われます。")]),
     ("3. 社内レポート用アプリ",
      ["Cơm Nhà Phan Thiếtは、当店が所有するGoogle広告アカウントの広告データを読み取り、レポート作成と広告の最適化に利用する社内アプリ（「CNPT Ads Report」）を使用しています。本アプリは当店所有のアカウントのみにアクセスし、お客様のデータを収集せず、第三者とデータを共有しません。"]),
     ("4. お問い合わせ", None)]),
"ko": dict(h="개인정보 처리방침", upd="최종 업데이트: 2026년 11월 30일", back="← Cơm Nhà Phan Thiết 홈으로",
  gp="Google 개인정보처리방침", contact="본 방침에 관한 문의:",
  s=[("1. 웹사이트에서 수집하는 정보",
      ["이 웹사이트는 식당의 메뉴와 연락처만 보여 줍니다. 회원 가입이나 입력 양식이 없으며 온라인 판매도 하지 않습니다."]),
     ("2. 제3자 서비스",
      [("구글 지도", "삽입된 지도는 Google이 제공하며 {gp}이 적용됩니다."),
       ("구글 광고", "식당 광고를 통해 방문하신 경우 Google이 자체 정책에 따라 클릭을 기록할 수 있습니다."),
       ("Zalo / 전화", "'전화' 또는 'Zalo' 버튼을 누르면 대화는 해당 앱에서 직접 이루어집니다.")]),
     ("3. 내부 보고용 앱",
      ["Cơm Nhà Phan Thiết은 식당 소유의 Google Ads 계정에서 광고 데이터를 읽어 보고 및 광고 최적화에 활용하는 내부 앱(\"CNPT Ads Report\")을 사용합니다. 이 앱은 식당 소유 계정에만 접근하며, 고객 데이터를 수집하지 않고 제3자와 데이터를 공유하지 않습니다."]),
     ("4. 문의", None)]),
}
GP_HL = {"vi": "vi", "en": "en", "zh": "zh-CN", "ru": "ru", "ja": "ja", "ko": "ko"}


def render_privacy(lang):
    p = PRIVACY[lang]
    t = UI[lang]
    head_font, body_font, head_fam, body_fam = FONTS[lang]
    fonts = f"https://fonts.googleapis.com/css2?family={head_font}&family={body_font}&display=swap"
    gp = f'<a href="{GPOL}{GP_HL[lang]}" target="_blank" rel="noopener">{e(p["gp"])}</a>'
    langs = "".join(
        f'<a href="{privacy_path(l)}" hreflang="{HTML_LANG[l]}" lang="{HTML_LANG[l]}"'
        f' class="lang{" on" if l == lang else ""}" data-lang="{l}" title="{LANG_LABEL[l]}">'
        f'{LANG_LABEL[l]}</a>'
        for l in LANGS)
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{SITE}{privacy_path(l)}">' for l in LANGS)
    body = []
    for title, content in p["s"]:
        body.append(f"<h2>{e(title)}</h2>")
        if content is None:
            body.append(f'<p>{e(p["contact"])} <a href="tel:{TEL}">{TEL_TXT}</a> · {e(ADDRESS)}</p>')
        elif isinstance(content[0], tuple):
            lis = "".join(f'<li><strong>{e(n)}:</strong> {e(txt).replace("{gp}", gp)}</li>' for n, txt in content)
            body.append(f"<ul>{lis}</ul>")
        else:
            body.extend(f"<p>{e(x)}</p>" for x in content)
    return f"""<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(p["h"])} – Cơm Nhà Phan Thiết</title>
<meta name="description" content="{e(PRIV_DESC[lang])}">
<link rel="canonical" href="{SITE}{privacy_path(lang)}">
{alternates}
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="/img/icon-192.png">
<link rel="icon" type="image/png" sizes="96x96" href="/img/icon-96.png">
<link rel="apple-touch-icon" href="/img/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts}" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="{fonts}"></noscript>
<link rel="stylesheet" href="/assets/site.css">
<style>:root{{--fh:{head_fam},Georgia,serif;--fb:{body_fam},system-ui,sans-serif}}body{{padding-bottom:0}}</style>
</head>
<body data-lang="{lang}" class="policy-page">
<div class="topbar">{XMAS_LIGHTS}<div class="wrap tb">
  <a class="brand{XMAS_CLS}" href="{home_path(lang)}" aria-label="Cơm Nhà Phan Thiết">{logo_img(lang)}</a>
  {lang_menu(lang, langs)}
</div></div>
<main class="wrap policy">
  <h1>{e(p["h"])}</h1>
  <p class="upd">Cơm Nhà Phan Thiết · {e(p["upd"])}</p>
  {"".join(body)}
  <p class="backlink"><a href="{home_path(lang)}">{e(p["back"])}</a></p>
</main>
<footer><div class="wrap">
  <img class="flogo" src="/img/logo-stack.png" alt="Cơm Nhà Phan Thiết" width="180" height="128" loading="lazy">
  <p class="ftag">{e(t["tagline"])}</p>
  <p>{e(ADDRESS)} · <a href="tel:{TEL}">{TEL_TXT}</a></p>
</div></footer>
</body>
</html>
"""


def render_404():
    head_font, body_font, head_fam, body_fam = FONTS["vi"]
    fonts = f"https://fonts.googleapis.com/css2?family={head_font}&family={body_font}&display=swap&subset=vietnamese"
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Không tìm thấy trang – Cơm Nhà Phan Thiết</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="/img/icon-192.png">
<link rel="apple-touch-icon" href="/img/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts}" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="{fonts}"></noscript>
<link rel="stylesheet" href="/assets/site.css">
<style>:root{{--fh:{head_fam},Georgia,serif;--fb:{body_fam},system-ui,sans-serif}}body{{padding-bottom:0}}.nf{{text-align:center;padding-top:60px;padding-bottom:60px}}.nf .big{{font-family:var(--fh);font-size:72px;color:var(--red);line-height:1;margin:0 0 14px}}.nf .acts{{display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:24px}}</style>
</head>
<body class="policy-page">
<div class="topbar">{XMAS_LIGHTS}<div class="wrap tb">
  <a class="brand{XMAS_CLS}" href="/" aria-label="Cơm Nhà Phan Thiết">{logo_img("vi")}</a>
</div></div>
<main class="wrap policy nf">
  <p class="big">404</p>
  <h1>Không tìm thấy trang</h1>
  <p>Trang bạn tìm không tồn tại hoặc đã được chuyển đi.<br><span lang="en">Sorry, this page could not be found.</span></p>
  <div class="acts">
    <a class="btn primary" href="/"><span>Về trang chủ<small>Home</small></span></a>
    <a class="btn ghost" href="/#menu"><span>Xem thực đơn<small>Menu</small></span></a>
    <a class="btn ghost" href="tel:{TEL}"><span>Gọi đặt bàn<small>{TEL_TXT}</small></span></a>
  </div>
</main>
<footer><div class="wrap">
  <img class="flogo" src="/img/logo-stack.png" alt="Cơm Nhà Phan Thiết" width="180" height="128" loading="lazy">
  <p>{e(ADDRESS)} · <a href="tel:{TEL}">{TEL_TXT}</a></p>
</div></footer>
</body>
</html>
"""


SITE_CSS = open(os.path.join(ROOT, "assets", "site.css"), encoding="utf-8").read().strip()



# ---------- Khung khuyến mãi trên trang chủ (tự ẩn sau ngày "end", cả lúc build lẫn trên trình duyệt) ----------
import datetime as _dt
PROMO = dict(
    start="2026-12-10", end="2026-12-25", post="giang-sinh", more={'vi': 'Xem chi tiết', 'en': 'View details', 'zh': '查看详情', 'ru': 'Подробнее', 'ja': '詳細を見る', 'ko': '자세히 보기'}, img="/img/combo-giang-sinh", price=359,
    T={
     "vi": dict(tag="Ưu đãi Giáng sinh", h="Combo Giáng sinh cho cặp đôi",
                lead="Bữa tối ấm cúng cho hai người trong không gian yên tĩnh của Cơm Nhà.",
                items=["Gỏi bắp bò rau càng cua", "Set nướng sốt gia truyền: sườn non & hải sản", "Mẹt chả cuốn cá trích", "2 phần nước tự chọn (có thể chọn bia)"],
                per="/combo 2 khách", when="Áp dụng 10–25/12/2026 · phục vụ 16:00–21:00",
                call="Gọi đặt combo", zoom="Xem poster Combo Giáng sinh"),
     "en": dict(tag="Christmas offer", h="Christmas combo for couples",
                lead="A cosy dinner for two in the quiet, homely space of Cơm Nhà.",
                items=["Beef shank & paddy herb salad", "Grill set with house-recipe sauce: pork ribs & seafood", "Herring fish-cake rolls platter", "2 drinks of your choice (beer included)"],
                per="/combo for 2", when="10–25 Dec 2026 · served 4–9 pm",
                call="Call to book", zoom="View the Christmas combo poster"),
     "zh": dict(tag="圣诞优惠", h="圣诞情侣套餐",
                lead="在 Cơm Nhà 安静温馨的空间里，享受两个人的晚餐。",
                items=["牛腱凉拌草菜沙拉", "家传酱烧烤拼盘：猪仔排与海鲜", "鲱鱼鱼饼卷拼盘", "任选饮品 2 份（可选啤酒）"],
                per="/套（2 人）", when="2026 年 12 月 10–25 日 · 供应时间 16:00–21:00",
                call="致电预订", zoom="查看圣诞套餐海报"),
     "ru": dict(tag="Рождественское предложение", h="Рождественский сет для двоих",
                lead="Уютный ужин на двоих в тихой домашней атмосфере Cơm Nhà.",
                items=["Салат из говяжьей голяшки с травами", "Гриль-сет с фирменным соусом: свиные рёбрышки и морепродукты", "Ассорти рулетиков из рыбной котлеты (сельдь)", "2 напитка на выбор (можно пиво)"],
                per="/сет на 2 персоны", when="10–25.12.2026 · с 16:00 до 21:00",
                call="Позвонить и заказать", zoom="Открыть постер рождественского сета"),
     "ja": dict(tag="クリスマス特典", h="カップル向けクリスマスコンボ",
                lead="Cơm Nhàの静かで温かな空間で、ふたりだけのディナーを。",
                items=["牛すね肉とハーブのサラダ", "秘伝ソースのグリルセット：スペアリブ＆シーフード", "ニシンのさつま揚げ巻き盛り合わせ", "お好きなドリンク2杯（ビールも可）"],
                per="/2名様コンボ", when="2026年12月10日〜25日・16:00〜21:00",
                call="電話で予約", zoom="クリスマスコンボのポスターを見る"),
     "ko": dict(tag="크리스마스 특가", h="커플 크리스마스 콤보",
                lead="Cơm Nhà의 조용하고 아늑한 공간에서 즐기는 둘만의 저녁.",
                items=["소 정강이살 허브 샐러드", "비법 소스 그릴 세트: 돼지갈비 & 해산물", "청어 어묵 롤 모둠", "음료 2잔 선택 (맥주 가능)"],
                per="/2인 콤보", when="2026년 12월 10–25일 · 16:00–21:00",
                call="전화 예약", zoom="크리스마스 콤보 포스터 보기"),
    })


def promo(lang):
    if _dt.date.today() > _dt.date.fromisoformat(PROMO["end"]):
        return ""
    t = PROMO["T"][lang]; src = PROMO["img"]
    li = "".join(f"<li>{e(x)}</li>" for x in t["items"])
    return (f'<aside class="promo" data-until="{PROMO["end"]}">'
            f'<button type="button" class="th pposter" data-nocap data-full="{src}.webp" aria-label="{e(t["zoom"])}">'
            f'<img src="{src}-sm.webp" alt="{e(t["h"])}" width="493" height="520" loading="lazy"></button>'
            f'<div class="ptx"><span class="ptag">🎄 {e(t["tag"])}</span><h2>{e(t["h"])}</h2><p>{e(t["lead"])}</p>'
            f'<ul>{li}</ul><p class="pprice"><b>{price(PROMO["price"], lang)}</b> {e(t["per"])}</p>'
            f'<p class="pwhen">{e(t["when"])}</p>'
            f'<div class="pacts"><a class="btn primary" href="tel:{TEL}">{ICON["phone"]}<span>{e(t["call"])}<small>{TEL_TXT}</small></span></a>'
            f'<a class="btn ghost" href="{ZALO}">{ICON["chat"]}<span>Zalo</span></a>'
            f'<a class="btn link" href="{("/" if lang == "vi" else f"/{lang}/") + "combo/" + PROMO["post"] + "/"}">{e(PROMO["more"][lang])} →</a></div></div></aside>')

TOTOP = {"vi": "Lên đầu trang", "en": "Back to top", "zh": "返回顶部", "ru": "Наверх", "ja": "トップへ戻る", "ko": "맨 위로"}


def render(lang):
    t = UI[lang]
    i = LI(lang)
    head_font, body_font, head_fam, body_fam = FONTS[lang]
    fonts = (f"https://fonts.googleapis.com/css2?family={head_font}&family={body_font}"
             "&display=swap")
    if lang == "vi":
        fonts += "&subset=vietnamese"

    def names(item):
        primary = item[i]
        secondary = item[1] if lang == "vi" else item[0]
        return primary, secondary

    # language switcher
    langs = "".join(
        f'<a href="{"/" if l == "vi" else f"/{l}/"}" hreflang="{HTML_LANG[l]}" lang="{HTML_LANG[l]}"'
        f' class="lang{" on" if l == lang else ""}" data-lang="{l}" title="{LANG_LABEL[l]}">'
        f'{LANG_LABEL[l]}</a>'
        for l in LANGS)
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{page_url(l)}">' for l in LANGS
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{page_url("vi")}">'

    cats = {c[0]: c for c in MENU}

    # featured cards
    feat = []
    for img, cid, idx, special in FEATURED:
        item = cats[cid][3][idx]
        p_name, s_name = names(item)
        pr = item[6]
        ptxt = t["from_tpl"].format(p=price(pr[0], lang)) if isinstance(pr, tuple) else price(pr, lang)
        tag = f'<span class="tag">{e(t["tag"])}</span>' if special else ""
        feat.append(
            f'<a class="feat" href="#{cid}"><div class="ph"><img src="/img/{img}-xs.webp"{srcset_feat(img)} alt="{e(p_name)}"'
            f' loading="lazy" width="900" height="680">{tag}</div><div class="fb"><strong>{e(p_name)}</strong>'
            f'<span class="sec">{e(s_name)}</span><span class="fp">{ptxt}</span></div></a>')

    # menu
    chips, blocks = [], []
    for cid, emo, cnames, items in MENU:
        chips.append(f'<a href="#{cid}" class="chip" data-cat="{cid}"><span>{emo}</span>{e(cnames[i])}</a>')
        rows = []
        for it in items:
            p_name, s_name = names(it)
            pr = it[6]
            if isinstance(pr, tuple):
                ptxt = "".join(f'<span class="sz"><em>{e(t["sizes"][k])}</em>{price(v, lang)}</span>'
                               for k, v in enumerate(pr))
                cls = "item hot"
            else:
                ptxt = price(pr, lang)
                cls = "item"
            slug = dish_img(it[0])
            th = (f'<button type="button" class="th" data-full="/img/mon/{slug}.webp" aria-label="{e(p_name)}">'
                  f'<img src="/img/mon/{slug}-s.webp" alt="{e(p_name)}" width="88" height="88" loading="lazy"></button>'
                  if slug else "")
            if slug:
                cls += " has-th"
            rows.append(f'<li class="{cls}">{th}<div class="nm"><strong>{e(p_name)}</strong>'
                        f'<span class="sec">{e(s_name)}</span></div><div class="pr">{ptxt}</div></li>')
        sub = f'<small>{e(cnames[1])}</small>' if lang == "vi" else f'<small>{e(cnames[0])}</small>'
        note = f'<p class="note">{e(t["note"])}</p>' if cid == "dacbiet" else ""
        blocks.append(f'<section class="cat" id="{cid}"><h3><span class="emo">{emo}</span>{e(cnames[i])}{sub}</h3>'
                      f'<ul>{"".join(rows)}</ul>{note}</section>')

    badges = "".join(f'<span class="badge">{e(b)}</span>' for b in t["badges"])
    ld = {
        "@context": "https://schema.org", "@type": "Restaurant", "name": "Cơm Nhà Phan Thiết",
        "url": page_url(lang), "menu": page_url(lang) + "#menu", "telephone": TEL,
        "servesCuisine": ["Vietnamese"], "priceRange": "100.000–200.000 VNĐ",
        "image": [SITE + "/img/khong-gian-1.webp", SITE + "/img/mat-tien.webp", SITE + "/img/lau-tha.webp"], "inLanguage": HTML_LANG[lang],
        "address": {"@type": "PostalAddress", "streetAddress": "F45 Tôn Thất Tùng",
                    "addressLocality": "Phường Phú Thủy", "addressRegion": "Lâm Đồng",
                    "postalCode": "77120", "addressCountry": "VN"},
        "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
        "hasMap": MAPS, "logo": SITE + "/img/icon-512.png", "sameAs": SAME_AS,
        "acceptsReservations": "True",
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "10:00", "closes": "21:00"}],
    }
    og_alt = "\n".join(f'<meta property="og:locale:alternate" content="{OG_LOCALE[l]}">' for l in LANGS if l != lang)

    return f"""<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<meta name="theme-color" content="#8e1b1b">
<link rel="canonical" href="{page_url(lang)}">
{alternates}
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{page_url(lang)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Cơm Nhà Phan Thiết">
<meta property="og:locale" content="{OG_LOCALE[lang]}">
{og_alt}
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="/img/icon-192.png">
<link rel="icon" type="image/png" sizes="96x96" href="/img/icon-96.png">
<link rel="apple-touch-icon" href="/img/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts}" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="{fonts}"></noscript>
<link rel="preload" as="image" href="/img/khong-gian-1-sm.webp" imagesrcset="/img/khong-gian-1-sm.webp 700w, /img/khong-gian-1.webp 1260w" imagesizes="(max-width:720px) calc(100vw - 32px), 560px" fetchpriority="high">
<style>{SITE_CSS}</style>
<style>:root{{--fh:{head_fam},Georgia,serif;--fb:{body_fam},system-ui,sans-serif}}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body data-lang="{lang}">

<div class="topbar">{XMAS_LIGHTS}<div class="wrap tb">
  <a class="brand{XMAS_CLS}" href="{"/" if lang == "vi" else f"/{lang}/"}" aria-label="Cơm Nhà Phan Thiết">{logo_img(lang)}</a>
  {lang_menu(lang, langs)}
</div></div>

<header class="hero"><div class="wrap hg">
  <div class="htext">
    <div class="eyebrow">{e(t["eyebrow"])}</div>
    <h1>Cơm Nhà Phan Thiết</h1>
    <p class="tagline">{e(t["tagline"])}</p>
    <p class="lead">{e(t["lead"])}</p>
    <div class="badges">{badges}</div>
    <div class="cta">
      <a class="btn primary" href="tel:{TEL}">{ICON["phone"]}<span>{e(t["call"])}<small>{TEL_TXT}</small></span></a>
      <a class="btn ghost" href="{MAPS}" target="_blank" rel="noopener">{ICON["pin"]}<span>{e(t["dir"])}</span></a>
      <a class="btn link" href="#menu">{ICON["menu"]}<span>{e(t["see_menu"])}</span></a>
    </div>
  </div>
  <div class="hphoto"><img src="/img/khong-gian-1-sm.webp" srcset="/img/khong-gian-1-sm.webp 700w, /img/khong-gian-1.webp 1260w" sizes="(max-width:720px) calc(100vw - 32px), 560px" alt="{e(t["hero_alt"])}" width="630" height="430" fetchpriority="high"></div>
</div></header>

<main class="wrap">
  {promo(lang)}
  <div class="info">
    <div class="card">{ICON["pin"]}<div><p class="cl">{e(t["addr_l"])}</p><p>{e(ADDRESS)}{old_addr(lang)}</p></div></div>
    <div class="card">{ICON["clock"]}<div><p class="cl">{e(t["hours_l"])}</p><p>{e(t["hours"])}<br><a href="{MAPS}" target="_blank" rel="noopener">{e(t["hours_link"])} →</a></p></div></div>
    <div class="card">{ICON["phone"]}<div><p class="cl">{e(t["book_l"])}</p><p><a href="tel:{TEL}">{TEL_TXT}</a> · <a href="{ZALO}">Zalo</a></p></div></div>
  </div>

  <section class="featured">
    <h2>{e(t["feat_h"])}</h2>
    <p class="sub">{e(t["feat_sub"])}</p>
    <div class="fgrid">{"".join(feat)}</div>
  </section>

  <section id="menu" class="menu">
    <h2>{e(t["menu_h"])}</h2>
    <p class="sub">{e(t["menu_sub"])} <a href="{PHOTO_MENU}">{e(t["photo"])} →</a></p>
    <nav class="chips" id="chips">{"".join(chips)}</nav>
    {"".join(blocks)}
  </section>

  <section class="space" id="space">
    <h2>{e(t["space_h"])}</h2>
    <p class="sub">{e(t["space_sub"])}</p>
    {kg_gallery(lang)}
  </section>

  <section class="mapsec">
    <h2>{e(t["map_h"])}</h2>
    <p class="sub">{e(t["map_sub"])}</p>
    <iframe class="map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Map" src="{MAP_EMBED}"></iframe>
  </section>
</main>

<footer><div class="wrap">
  <img class="flogo" src="/img/logo-stack.png" alt="Cơm Nhà Phan Thiết" width="180" height="128" loading="lazy">
  <p class="ftag">{e(t["tagline"])}</p>
  <p>{e(ADDRESS)} · <a href="tel:{TEL}">{TEL_TXT}</a></p>
  <p>{'' if BLOG_PREVIEW else f'<a href="{blog_path(lang)}">{e(BUI[lang]["footer_link"])}</a> · '}<a href="{combo_path(lang)}">{e(CUI[lang]["crumb"])}</a> · <a href="{privacy_path(lang)}">{e(t["privacy"])}</a></p>
</div></footer>

<button type="button" class="totop" aria-label="{TOTOP[lang]}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5l-7 7 1.4 1.4L11 8.8V20h2V8.8l4.6 4.6L19 12z"/></svg></button>
<nav class="bar">
  <a class="b-call" href="tel:{TEL}">{ICON["phone"]}<span>{e(t["bar"][0])}</span></a>
  <a class="b-dir" href="{MAPS}" target="_blank" rel="noopener">{ICON["pin"]}<span>{e(t["bar"][1])}</span></a>
  <a class="b-zalo" href="{ZALO}">{ICON["chat"]}<span>{e(t["bar"][2])}</span></a>
  <a class="b-wa" href="{WHATSAPP}">{ICON["wa"]}<span>{e(t["bar"][3])}</span></a>
</nav>

<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def main():
    for lang in LANGS:
        out_dir = ROOT if lang == "vi" else os.path.join(ROOT, lang)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(render(lang))
        pdir = os.path.join(ROOT, privacy_path(lang).strip("/").replace("/", os.sep))
        os.makedirs(pdir, exist_ok=True)
        with open(os.path.join(pdir, "index.html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(render_privacy(lang))
        print("ok", lang)
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(render_404())
    print("ok 404")
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from blog import build_blog
    write_sitemap(build_blog(globals()))


def write_sitemap(blog_paths=()):
    today = datetime.date.today().isoformat()

    def group(path_fn, prio):
        out = []
        alts = "".join(
            f'\n    <xhtml:link rel="alternate" hreflang="{HTML_LANG[l]}" href="{SITE}{path_fn(l)}"/>'
            for l in LANGS)
        alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{path_fn("vi")}"/>'
        for l in LANGS:
            out.append(f"  <url>\n    <loc>{SITE}{path_fn(l)}</loc>\n    <lastmod>{today}</lastmod>"
                       f"\n    <priority>{prio}</priority>{alts}\n  </url>")
        return out

    urls = group(home_path, "1.0") + group(privacy_path, "0.2")
    for fn in blog_paths:
        urls += group(fn, "0.7")
    urls.append(f"  <url>\n    <loc>{PHOTO_MENU}</loc>\n    <lastmod>{today}</lastmod>\n    <priority>0.6</priority>\n  </url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write(xml)
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /mau/\n\nSitemap: {SITE}/sitemap.xml\n")
    print("ok sitemap.xml + robots.txt")


if __name__ == "__main__":
    main()
