# -*- coding: utf-8 -*-
"""Blog 6 ngôn ngữ cho comnhaphanthiet.vn — được build.py gọi tự động.

Đường dẫn: /blog/<slug>/ (tiếng Việt), /en/blog/<slug>/, /zh/blog/<slug>/ ...
Thêm bài mới: thêm 1 dict vào POSTS (slug, date, img, và T[lang] = title/h1/desc/alt/body) rồi chạy:
    py _src/build.py
Trong body dùng placeholder: {b} = đường dẫn blog của ngôn ngữ đó, {home} = trang chủ,
{n_lau} {n_goi} {n_cachim} = tên món theo ngôn ngữ, {lau_prices} {lau_from} {goi_price}
{cachim_price} {set2} {set4} = giá lấy tự động từ MENU.
Nguyên tắc nội dung: chỉ viết thông tin có thật (thực đơn, giá, địa chỉ, kiến thức chung),
không bịa câu chuyện / con số về quán.
"""
import json, os

# True = đang cho xem trước: trang có noindex, không vào sitemap, trang chủ chưa có link. Duyệt xong đổi thành False.
PREVIEW = False

# ---------------------------------------------------------------- giao diện blog theo ngôn ngữ
BUI = {
    "vi": dict(home="Trang chủ", menu="Thực đơn", blog="Blog", book="Đặt bàn", more="Bài viết khác", total="Tổng cộng",
               list_h="Blog ẩm thực Phan Thiết", list_title="Blog ẩm thực Phan Thiết",
               list_lead="Món ngon xứ biển, cách ăn đặc sản và gợi ý gọi món từ Cơm Nhà Phan Thiết.",
               list_desc="Blog ẩm thực Phan Thiết của Cơm Nhà Phan Thiết: lẩu thả, gỏi cá mai, món ngon nên thử và gợi ý gọi món cơm gia đình.",
               footer_link="Blog ẩm thực Phan Thiết"),
    "en": dict(home="Home", menu="Menu", blog="Blog", book="Book", more="More articles", total="Total",
               list_h="Phan Thiet Food Blog", list_title="Phan Thiet Food Blog",
               list_lead="Seaside specialties, how to eat them, and ordering tips from Cơm Nhà Phan Thiết.",
               list_desc="Phan Thiet food blog by Cơm Nhà Phan Thiết: lẩu thả hotpot, mai fish salad, local dishes to try and family-style ordering tips.",
               footer_link="Phan Thiet food blog"),
    "zh": dict(home="首页", menu="菜单", blog="博客", book="订座", more="更多文章", total="合计",
               list_h="藩切美食博客", list_title="藩切美食博客",
               list_lead="海滨特色美食、地道吃法，以及 Cơm Nhà Phan Thiết 的点菜建议。",
               list_desc="Cơm Nhà Phan Thiết 藩切美食博客：撒料火锅、生鱼沙拉、必吃美食推荐及家常菜点菜建议。",
               footer_link="藩切美食博客"),
    "ru": dict(home="Главная", menu="Меню", blog="Блог", book="Бронь", more="Другие статьи", total="Итого",
               list_h="Блог о кухне Фантьета", list_title="Блог о кухне Фантьета",
               list_lead="Морские деликатесы, как их правильно есть и советы по заказу от Cơm Nhà Phan Thiết.",
               list_desc="Блог о кухне Фантьета от Cơm Nhà Phan Thiết: хого «лау тха», салат из рыбы май, что попробовать и как заказать семейный обед.",
               footer_link="Блог о кухне Фантьета"),
    "ja": dict(home="ホーム", menu="メニュー", blog="ブログ", book="予約", more="ほかの記事", total="合計",
               list_h="ファンティエット グルメブログ", list_title="ファンティエット グルメブログ",
               list_lead="海辺の名物料理、その食べ方、Cơm Nhà Phan Thiết からの注文のヒント。",
               list_desc="Cơm Nhà Phan Thiết のファンティエット・グルメブログ：ラウター鍋、カーマイの和え物、おすすめ名物料理と家庭料理の頼み方。",
               footer_link="ファンティエット グルメブログ"),
    "ko": dict(home="홈", menu="메뉴", blog="블로그", book="예약", more="다른 글", total="합계",
               list_h="판티엣 맛집 블로그", list_title="판티엣 맛집 블로그",
               list_lead="바닷가 명물 요리, 먹는 법, 그리고 Cơm Nhà Phan Thiết의 주문 팁.",
               list_desc="Cơm Nhà Phan Thiết의 판티엣 음식 블로그: 러우타 전골, 까마이 생선회 무침, 꼭 먹어볼 음식과 가정식 주문 팁.",
               footer_link="판티엣 맛집 블로그"),
}

# ---------------------------------------------------------------- bài viết
POSTS = [
dict(slug="tra-chieu-ao-dai", date="2026-12-03", img="tra-chieu", T={
"vi": dict(
    title='Trà chiều áo dài ở Phan Thiết: một buổi trà chạm hồn Việt',
    h1='Một buổi trà, chạm vào hồn Việt',
    desc='Một buổi trà chiều bình yên tại Cơm Nhà Phan Thiết: tách trà nóng, bánh dân gian, tà áo dài và không gian nón lá đậm chất Việt.',
    alt='Cô gái mặc áo dài đỏ bên bàn trà chiều với ấm trà sứ và bánh dân gian, phía sau là bức tường nón lá',
    body="""
<p>Những chiều mát trời, chẳng cần đi đâu xa, chỉ cần ngồi lại bên tách trà nóng, để lòng lắng xuống giữa hương thơm của cỏ cây.</p>
<p>Một chút ngọt ngào từ những chiếc bánh dân gian, một tà áo dài thướt tha, và ánh hoàng hôn dịu dàng rớt bên hiên... Tất cả như đang phác thảo bức họa về nét đẹp Việt Nam với sự mộc mạc, thanh tao và yên bình.</p>
<p>Người Việt mình vẫn quen câu “mời nhau chén trà”. Chén trà không cầu kỳ, nhưng là cái cớ để ngồi lại gần nhau hơn: hỏi han vài câu, kể chuyện nhà, chuyện xóm, rồi im lặng một chút mà vẫn thấy ấm lòng. Một buổi trà chiều, vì thế, chưa bao giờ chỉ là chuyện uống trà.</p>
<div class="pair"><img src="/img/tra-chieu-2.webp" alt="Rót trà nóng từ ấm sứ hoa sen xanh bên bàn trà chiều" width="600" height="902" loading="lazy"><img src="/img/tra-chieu-3.webp" alt="Cô gái mặc áo dài cầm quạt nan ngồi bên bàn trà" width="600" height="902" loading="lazy"></div>
<h2>Góc trà giữa không gian nón lá</h2>
<p>Bộ ảnh được chụp ngay trong không gian của Cơm Nhà Phan Thiết: bức tường nón lá, nền xanh trầm, cành hoa hồng phấn, ấm trà sứ vẽ hoa sen xanh và những đĩa bánh nhỏ trên chiếc bàn gỗ tròn.</p>
<p>Mỗi chi tiết trong khung hình đều mang một chút ký ức:</p>
<ul>
<li><strong>Bức tường nón lá</strong> – chiếc nón quen thuộc của người phụ nữ Việt, che nắng che mưa, nay xếp thành từng vòng tròn như những mặt trăng nhỏ.</li>
<li><strong>Ấm trà sứ hoa sen xanh</strong> – sắc lam trên nền men trắng gợi nhớ những bộ ấm chén trong tủ kính nhà bà, chỉ mang ra khi có khách quý.</li>
<li><strong>Tà áo dài đỏ và chiếc quạt nan</strong> – dịu dàng mà nổi bật trên nền tường xanh trầm, như một nét chấm phá trong bức tranh xưa.</li>
<li><strong>Chiếc bàn gỗ tròn</strong> – nhỏ thôi, vừa đủ cho vài người ngồi sát lại, đặt chén trà, đĩa bánh và câu chuyện ở giữa.</li>
</ul>
<p>Không cần bày biện nhiều. Chỉ vài món đồ mộc mạc đặt cạnh nhau là đủ để thấy một góc Việt Nam rất riêng, rất gần.</p>
<h2>Chậm lại một chút</h2>
<p>Đó không chỉ là một buổi trà chiều, mà còn là khoảng thời gian để ta chậm lại, lắng nghe chính mình và yêu thêm những điều rất đỗi thân quen.</p>
<p>Giữa những ngày bận rộn, ta thường ăn vội, uống vội, nói chuyện qua màn hình nhiều hơn nhìn vào mắt nhau. Một buổi chiều ngồi lại, rót chậm một chén trà, nghe tiếng nước chảy vào chén sứ, nhìn nắng đổi màu ngoài hiên… đôi khi chính là điều ta cần để thấy lòng nhẹ đi.</p>
<h2>Gợi ý cho một bộ ảnh áo dài thật đẹp</h2>
<p>Nếu bạn đang muốn chụp một bộ ảnh áo dài mang nét hoài cổ, vài gợi ý nhỏ từ chính bộ ảnh này:</p>
<ul>
<li><strong>Chọn màu áo nổi trên nền:</strong> nền tường xanh trầm rất hợp với áo dài đỏ, trắng hoặc vàng nhạt.</li>
<li><strong>Thêm vài đạo cụ quen thuộc:</strong> quạt nan, ấm chén sứ, cành hoa – đơn giản mà có câu chuyện.</li>
<li><strong>Tận dụng ánh sáng buổi chiều:</strong> nắng xiên nhẹ giúp màu da và màu áo lên mềm mại hơn.</li>
<li><strong>Bắt khoảnh khắc tự nhiên:</strong> lúc rót trà, lúc cầm chén, lúc nghiêng đầu nhìn hoa thường đẹp hơn tư thế tạo dáng.</li>
</ul>
<p>Ngoài góc nón lá, quán còn nhiều góc check-in khác như bạn có thể xem trong phần <a href="/#space">không gian quán</a>. Nếu đi theo nhóm để chụp ảnh, bạn nên gọi trước <a href="tel:0866461221">0866 461 221</a> để hỏi giờ phù hợp.</p>
<h2>Hẹn nhau một buổi trà chiều ở Cơm Nhà</h2>
<p>Góc trà trong bộ ảnh này nằm ngay trong quán. Nếu bạn muốn hẹn bạn bè, mẹ, chị em hay người thương cùng ngồi lại cho một buổi trà chiều như thế, hãy gọi <a href="tel:0866461221">0866 461 221</a> hoặc nhắn Zalo để quán tư vấn và giữ chỗ. Một buổi chiều chậm rãi, vài chén trà, vài câu chuyện – vậy là đủ.</p>
<p>Bạn sẽ chọn ai để cùng thưởng một buổi trà chiều bình yên như thế?</p>
<p><em>Cơm Nhà Phan Thiết – ăn là nhớ, nhớ là thương.</em></p>
"""),
"en": dict(
    title='Afternoon tea in áo dài: a taste of Vietnam in Phan Thiet',
    h1='An afternoon tea that touches the Vietnamese soul',
    desc='A peaceful afternoon at Cơm Nhà Phan Thiết: hot tea, traditional Vietnamese cakes, a flowing áo dài and a wall of conical hats.',
    alt='Woman in a red áo dài at an afternoon tea table with a porcelain teapot and traditional cakes, a wall of conical hats behind',
    body="""
<p>On cool afternoons there is no need to go far – just sit down with a cup of hot tea and let your mind settle among the scent of leaves and flowers.</p>
<p>A little sweetness from traditional Vietnamese cakes, a flowing áo dài, and soft sunset light falling across the porch… Together they sketch a picture of Vietnamese beauty: simple, graceful and peaceful.</p>
<p>In Vietnam, people often say “come and have a cup of tea”. The tea itself is nothing fancy – it is simply a reason to sit closer together: to ask after each other, share family news, and enjoy a comfortable silence. So an afternoon tea has never really been just about the tea.</p>
<div class="pair"><img src="/img/tra-chieu-2.webp" alt="Hot tea poured from a blue-lotus porcelain teapot at the tea table" width="600" height="902" loading="lazy"><img src="/img/tra-chieu-3.webp" alt="Woman in áo dài holding a woven fan beside the tea table" width="600" height="902" loading="lazy"></div>
<h2>A tea corner among conical hats</h2>
<p>These photos were taken right inside Cơm Nhà Phan Thiết: a wall of conical hats (nón lá), deep green walls, pink blossom branches, a porcelain teapot painted with blue lotus, and small plates of cakes on a round wooden table.</p>
<p>Every detail in the frame carries a small memory:</p>
<ul>
<li><strong>The wall of conical hats</strong> – the familiar hat of Vietnamese women, shading them from sun and rain, here arranged in circles like little moons.</li>
<li><strong>The blue-lotus porcelain teapot</strong> – blue on white glaze, like the tea sets in grandma’s glass cabinet, brought out only for special guests.</li>
<li><strong>The red áo dài and the woven fan</strong> – soft yet striking against the deep green wall, like a brushstroke in an old painting.</li>
<li><strong>The round wooden table</strong> – just big enough for a few people to sit close, with tea, cakes and conversation in the middle.</li>
</ul>
<p>Nothing elaborate is needed. A few simple things placed side by side are enough to create a corner of Vietnam that feels personal and close.</p>
<h2>Slow down for a moment</h2>
<p>It is not just an afternoon tea, but a moment to slow down, listen to yourself and love the familiar things a little more.</p>
<p>On busy days we eat in a hurry, drink in a hurry and talk through screens more than face to face. An afternoon spent pouring a slow cup of tea, hearing it trickle into the porcelain and watching the light change outside… is sometimes exactly what we need to feel lighter.</p>
<h2>Tips for a beautiful áo dài photo shoot</h2>
<p>If you are planning a vintage-style áo dài photo shoot, here are a few ideas taken from this set:</p>
<ul>
<li><strong>Pick a colour that stands out:</strong> a deep green wall goes beautifully with a red, white or pale yellow áo dài.</li>
<li><strong>Add a few familiar props:</strong> a woven fan, porcelain cups, a flower branch – simple, but they tell a story.</li>
<li><strong>Use the afternoon light:</strong> soft, slanting sunlight makes skin tones and fabric look gentler.</li>
<li><strong>Catch natural moments:</strong> pouring tea, holding a cup or turning to look at the flowers often looks better than a posed shot.</li>
</ul>
<p>Besides the conical-hat corner, there are other photo spots you can see in the <a href="/en/#space">restaurant space</a> section. If you are coming as a group for photos, please call <a href="tel:0866461221">0866 461 221</a> first to ask about a good time.</p>
<h2>Meet for an afternoon tea at Cơm Nhà</h2>
<p>The tea corner in these photos is right inside the restaurant. If you would like to gather friends, your mother, sisters or someone special for an afternoon tea like this, call <a href="tel:0866461221">0866 461 221</a> or message us on Zalo and we will help you with the details and save you a spot. A slow afternoon, a few cups of tea, a few stories – that is enough.</p>
<p>Who would you choose to share a peaceful afternoon tea like this with?</p>
<p><em>Cơm Nhà Phan Thiết – a taste to remember, a memory to cherish.</em></p>
"""),
"zh": dict(
    title='藩切奥黛下午茶：一场触动越南灵魂的茶会',
    h1='一场茶，触动越南的灵魂',
    desc='在藩切 Cơm Nhà Phan Thiết 度过一个宁静的午后：一杯热茶、越南传统糕点、飘逸的奥黛，还有满墙斗笠的越式空间。',
    alt='身穿红色奥黛的女子坐在下午茶桌旁，桌上有瓷茶壶和越南传统糕点，背后是斗笠墙',
    body="""
<p>在凉爽的午后，不必远行，只要坐下来捧一杯热茶，让心在草木的清香中慢慢沉静。</p>
<p>一点来自越南传统糕点的甜，一袭飘逸的奥黛，还有洒落在廊前的温柔夕阳……这一切仿佛在描绘一幅越南之美的画卷：质朴、清雅、宁静。</p>
<p>越南人常说“来喝杯茶吧”。茶本身并不讲究，却是让人坐得更近的理由：互相问候几句，聊聊家常，偶尔安静片刻，心里依然温暖。所以，一场下午茶从来不只是喝茶而已。</p>
<div class="pair"><img src="/img/tra-chieu-2.webp" alt="从青花莲纹瓷壶中倒出热茶" width="600" height="902" loading="lazy"><img src="/img/tra-chieu-3.webp" alt="身穿奥黛、手持编织扇的女子坐在茶桌旁" width="600" height="902" loading="lazy"></div>
<h2>斗笠墙下的茶角</h2>
<p>这组照片就拍摄于 Cơm Nhà Phan Thiết 店内：满墙的越南斗笠（nón lá）、深绿色的墙面、粉色花枝、绘有青色莲花的瓷茶壶，以及圆木桌上的几碟小点心。</p>
<p>画面里的每一个细节，都藏着一点回忆：</p>
<ul>
<li><strong>斗笠墙</strong>——越南女性熟悉的斗笠，遮阳挡雨，如今排成一圈圈，像一个个小月亮。</li>
<li><strong>青花莲纹瓷茶壶</strong>——白釉上的青色，让人想起外婆玻璃柜里的茶具，只有贵客来时才拿出来。</li>
<li><strong>红色奥黛与编织扇</strong>——在深绿墙面前温柔而醒目，像老画里的一抹点睛之笔。</li>
<li><strong>圆木桌</strong>——不大，刚好让几个人靠近坐下，中间放着茶、点心和说不完的话。</li>
</ul>
<p>不需要太多布置，几件朴素的小物摆在一起，就足以成为一个亲切而独特的越南角落。</p>
<h2>让自己慢下来</h2>
<p>这不只是一场下午茶，更是让我们慢下来、倾听自己、更加珍惜那些熟悉事物的时光。</p>
<p>忙碌的日子里，我们常常匆匆吃饭、匆匆喝水，隔着屏幕说话多过面对面。一个午后坐下来，慢慢倒一杯茶，听茶水落入瓷杯的声音，看廊外的光线渐渐变色……有时这正是让心变轻的那一刻。</p>
<h2>拍出美美奥黛照的小建议</h2>
<p>如果你想拍一组复古风的奥黛照片，可以参考这组照片的几个小心得：</p>
<ul>
<li><strong>选与背景有对比的颜色：</strong>深绿色墙面很适合红色、白色或淡黄色的奥黛。</li>
<li><strong>加几件熟悉的道具：</strong>编织扇、瓷杯、花枝——简单却有故事感。</li>
<li><strong>利用午后光线：</strong>斜斜的柔光让肤色和衣料更显柔和。</li>
<li><strong>捕捉自然瞬间：</strong>倒茶、端杯、侧头看花的瞬间，往往比摆姿势更好看。</li>
</ul>
<p>除了斗笠墙，店里还有其他拍照角落，可在<a href="/zh/#space">店内环境</a>中查看。如果多人结伴来拍照，建议先致电 <a href="tel:0866461221">0866 461 221</a> 询问合适的时间。</p>
<h2>约在 Cơm Nhà 喝一场下午茶</h2>
<p>照片中的茶角就在店里。如果你想约上朋友、妈妈、姐妹或心上人，一起享受这样的下午茶，欢迎致电 <a href="tel:0866461221">0866 461 221</a> 或通过 Zalo 联系我们，我们会为你介绍详情并预留座位。一个慢悠悠的午后，几杯茶，几段故事——这就足够了。</p>
<p>你会选择和谁一起，享受这样一个宁静的下午茶呢？</p>
<p><em>Cơm Nhà Phan Thiết——吃过难忘，忆起是情。</em></p>
"""),
"ru": dict(
    title='Чаепитие в аозай в Фантьете: прикосновение к душе Вьетнама',
    h1='Чаепитие, которое касается души Вьетнама',
    desc='Спокойный вечер в Cơm Nhà Phan Thiết: горячий чай, традиционные вьетнамские сладости, струящееся аозай и стена из конических шляп.',
    alt='Девушка в красном аозай за столиком для чаепития с фарфоровым чайником и традиционными сладостями, позади стена из конических шляп',
    body="""
<p>В прохладный вечер не нужно никуда ехать – достаточно присесть с чашкой горячего чая и позволить мыслям успокоиться среди аромата трав и цветов.</p>
<p>Немного сладости от традиционных вьетнамских десертов, струящееся аозай и мягкий закатный свет на веранде… Всё это словно рисует картину вьетнамской красоты – простой, изящной и умиротворённой.</p>
<p>Во Вьетнаме часто говорят: «Заходи, выпьем чаю». Сам чай не важен – это просто повод сесть поближе: расспросить друг друга, поделиться семейными новостями и помолчать вместе так, что всё равно тепло. Поэтому чаепитие никогда не было только про чай.</p>
<div class="pair"><img src="/img/tra-chieu-2.webp" alt="Горячий чай из фарфорового чайника с синим лотосом" width="600" height="902" loading="lazy"><img src="/img/tra-chieu-3.webp" alt="Девушка в аозай с плетёным веером у чайного столика" width="600" height="902" loading="lazy"></div>
<h2>Чайный уголок среди конических шляп</h2>
<p>Эти фотографии сделаны прямо в Cơm Nhà Phan Thiết: стена из вьетнамских конических шляп (нон-ла), глубокие зелёные стены, ветви розовых цветов, фарфоровый чайник с синим лотосом и маленькие тарелочки со сладостями на круглом деревянном столике.</p>
<p>Каждая деталь в кадре хранит маленькое воспоминание:</p>
<ul>
<li><strong>Стена из конических шляп</strong> – привычная шляпа вьетнамских женщин, защищающая от солнца и дождя, здесь выложена кругами, как маленькие луны.</li>
<li><strong>Фарфоровый чайник с синим лотосом</strong> – синий узор на белой глазури, как чайный сервиз в бабушкином серванте, который доставали только для дорогих гостей.</li>
<li><strong>Красное аозай и плетёный веер</strong> – нежно и ярко на фоне тёмно-зелёной стены, словно мазок кисти на старинной картине.</li>
<li><strong>Круглый деревянный столик</strong> – небольшой, ровно для нескольких человек, с чаем, сладостями и разговором посередине.</li>
</ul>
<p>Не нужно ничего сложного. Несколько простых вещей рядом – и вот уже уголок Вьетнама, очень личный и близкий.</p>
<h2>Остановиться на мгновение</h2>
<p>Это не просто чаепитие, а время, чтобы замедлиться, прислушаться к себе и чуть сильнее полюбить то, что давно знакомо.</p>
<p>В суете мы едим и пьём на бегу и чаще говорим через экран, чем глядя друг другу в глаза. Вечер, когда можно неспешно налить чашку чая, услышать, как он льётся в фарфор, и смотреть, как меняется свет за окном… иногда именно это помогает почувствовать лёгкость.</p>
<h2>Советы для красивой фотосессии в аозай</h2>
<p>Если вы планируете фотосессию в аозай в винтажном стиле, вот несколько идей из этой серии:</p>
<ul>
<li><strong>Выберите цвет, контрастный фону:</strong> тёмно-зелёная стена прекрасно сочетается с красным, белым или светло-жёлтым аозай.</li>
<li><strong>Добавьте знакомые детали:</strong> плетёный веер, фарфоровые чашки, ветку цветов – просто, но с историей.</li>
<li><strong>Используйте вечерний свет:</strong> мягкий косой свет делает цвет кожи и ткани нежнее.</li>
<li><strong>Ловите естественные моменты:</strong> когда наливают чай, держат чашку или смотрят на цветы – это часто лучше постановочной позы.</li>
</ul>
<p>Кроме стены из шляп, есть и другие фотозоны – их можно посмотреть в разделе <a href="/ru/#space">интерьер ресторана</a>. Если вы придёте группой на фотосессию, лучше заранее позвонить по номеру <a href="tel:0866461221">0866 461 221</a> и уточнить удобное время.</p>
<h2>Встретимся за чаепитием в Cơm Nhà</h2>
<p>Чайный уголок с этих фотографий находится прямо в ресторане. Если хотите собраться с друзьями, мамой, сёстрами или любимым человеком на такое чаепитие, позвоните по номеру <a href="tel:0866461221">0866 461 221</a> или напишите в Zalo – мы расскажем подробности и забронируем место. Неспешный вечер, несколько чашек чая, несколько историй – этого достаточно.</p>
<p>С кем бы вы разделили такое спокойное чаепитие?</p>
<p><em>Cơm Nhà Phan Thiết – попробуешь – запомнишь, запомнишь – полюбишь.</em></p>
"""),
"ja": dict(
    title='ファンティエットでアオザイ・アフタヌーンティー',
    h1='ベトナムの心にふれる、ひとときのお茶',
    desc='Cơm Nhà Phan Thiếtで過ごす穏やかな午後。温かいお茶、ベトナムの素朴なお菓子、なびくアオザイ、ノンラー（すげ笠）の壁。',
    alt='赤いアオザイの女性がアフタヌーンティーの席に座る。磁器のティーポットと伝統菓子、背景にはノンラーの壁',
    body="""
<p>涼しい午後は、遠くへ出かけなくても大丈夫。温かいお茶を前に腰を下ろし、草花の香りの中で心を静かに落ち着かせてみてください。</p>
<p>ベトナムの素朴なお菓子のやさしい甘さ、なびくアオザイ、軒先にこぼれる夕陽……そのすべてが、素朴で上品で穏やかなベトナムの美しさを描き出しているようです。</p>
<p>ベトナムでは「お茶でもどうぞ」とよく言います。お茶そのものは特別なものではなく、近くに座るためのきっかけです。近況をたずね合い、家族の話をし、ときには黙っていても心は温かい。だからこそ、午後のお茶は単にお茶を飲むだけの時間ではないのです。</p>
<div class="pair"><img src="/img/tra-chieu-2.webp" alt="青い蓮の絵柄の磁器ポットから温かいお茶を注ぐ" width="600" height="902" loading="lazy"><img src="/img/tra-chieu-3.webp" alt="アオザイ姿で編み団扇を持ち、お茶の席に座る女性" width="600" height="902" loading="lazy"></div>
<h2>ノンラーに囲まれたお茶の席</h2>
<p>写真はすべてCơm Nhà Phan Thiếtの店内で撮影しました。ノンラー（すげ笠）を飾った壁、深い緑の壁、ピンクの花枝、青い蓮が描かれた磁器のティーポット、そして丸い木のテーブルに並ぶ小皿のお菓子。</p>
<p>写真の中の一つひとつに、小さな思い出が宿っています。</p>
<ul>
<li><strong>ノンラーの壁</strong> ― 日差しや雨からベトナムの女性を守ってきたおなじみの笠が、小さな月のように丸く並んでいます。</li>
<li><strong>青い蓮の磁器ティーポット</strong> ― 白い釉薬に映える藍色は、大切なお客様のときだけ出す祖母の茶器を思い出させます。</li>
<li><strong>赤いアオザイと編み団扇</strong> ― 深い緑の壁にやさしく、そして鮮やかに映え、古い絵画のひと筆のよう。</li>
<li><strong>丸い木のテーブル</strong> ― 数人が寄り添って座れるほどの小さな卓に、お茶とお菓子と会話が並びます。</li>
</ul>
<p>凝った飾りは要りません。素朴なものをいくつか並べるだけで、身近で特別なベトナムの一角が生まれます。</p>
<h2>少しだけ、ゆっくりと</h2>
<p>それは単なるアフタヌーンティーではなく、ゆっくりと立ち止まり、自分の心に耳を傾け、身近なものをもっと好きになるための時間です。</p>
<p>忙しい毎日、私たちは急いで食べ、急いで飲み、顔を合わせるより画面越しに話すことが多くなりました。午後にゆっくりお茶を注ぎ、磁器に落ちる音を聞き、軒先の光が移ろうのを眺める……それこそが、心を軽くしてくれる時間なのかもしれません。</p>
<h2>素敵なアオザイ写真を撮るヒント</h2>
<p>レトロな雰囲気のアオザイ撮影を考えているなら、今回の写真からいくつかヒントを：</p>
<ul>
<li><strong>背景に映える色を選ぶ：</strong>深い緑の壁には赤・白・淡い黄色のアオザイがよく合います。</li>
<li><strong>身近な小物を添える：</strong>編み団扇、磁器の茶器、花の枝 ― シンプルでも物語が生まれます。</li>
<li><strong>午後の光を活かす：</strong>斜めから差すやわらかな光で、肌も布もやさしい色に。</li>
<li><strong>自然な瞬間をとらえる：</strong>お茶を注ぐ、茶碗を持つ、花に目を向ける瞬間は、ポーズより美しいことが多いです。</li>
</ul>
<p>ノンラーの壁のほかにも撮影スポットがあり、<a href="/ja/#space">店内の様子</a>でご覧いただけます。グループで撮影に来られる場合は、事前に <a href="tel:0866461221">0866 461 221</a> へお電話で都合のよい時間をご確認ください。</p>
<h2>Cơm Nhàでアフタヌーンティーを</h2>
<p>写真のお茶の席は店内にあります。友人やお母さん、姉妹、大切な人とこんなアフタヌーンティーを楽しみたい方は、<a href="tel:0866461221">0866 461 221</a> へお電話いただくかZaloでご連絡ください。詳細のご案内とお席のご用意をいたします。ゆったりとした午後、数杯のお茶、いくつかのおしゃべり ― それで十分です。</p>
<p>こんな穏やかなお茶の時間を、あなたは誰と過ごしたいですか？</p>
<p><em>Cơm Nhà Phan Thiết ― 食べれば忘れられない、思い出せば愛しくなる。</em></p>
"""),
"ko": dict(
    title='판티엣에서 아오자이 애프터눈 티: 베트남의 정취',
    h1='베트남의 영혼에 닿는 한 잔의 차',
    desc='Cơm Nhà Phan Thiết에서 보내는 평온한 오후: 따뜻한 차, 베트남 전통 과자, 하늘거리는 아오자이, 논라(삿갓)로 꾸민 벽.',
    alt='빨간 아오자이를 입은 여성이 도자기 찻주전자와 전통 과자가 놓인 찻상 옆에 앉아 있고, 뒤로 논라 벽이 보인다',
    body="""
<p>선선한 오후에는 멀리 갈 필요가 없습니다. 따뜻한 차 한 잔 앞에 앉아 풀과 꽃의 향기 속에서 마음을 가라앉혀 보세요.</p>
<p>베트남 전통 과자의 은은한 단맛, 하늘거리는 아오자이, 처마 끝에 내려앉는 부드러운 노을… 이 모든 것이 소박하고 우아하며 평화로운 베트남의 아름다움을 그려 내는 듯합니다.</p>
<p>베트남 사람들은 “차 한잔하고 가요”라는 말을 자주 합니다. 차 자체는 특별하지 않지만, 더 가까이 앉게 만드는 핑계가 됩니다. 안부를 묻고, 집안 이야기를 나누고, 잠시 말이 없어도 마음은 따뜻하지요. 그래서 오후의 차 한 잔은 결코 차만 마시는 시간이 아닙니다.</p>
<div class="pair"><img src="/img/tra-chieu-2.webp" alt="푸른 연꽃 무늬 도자기 주전자로 따뜻한 차를 따르는 모습" width="600" height="902" loading="lazy"><img src="/img/tra-chieu-3.webp" alt="아오자이를 입고 엮은 부채를 든 채 찻상 옆에 앉은 여성" width="600" height="902" loading="lazy"></div>
<h2>논라 벽 아래의 찻자리</h2>
<p>이 사진들은 Cơm Nhà Phan Thiết 안에서 촬영했습니다. 베트남 삿갓 논라(nón lá)로 꾸민 벽, 짙은 초록빛 벽, 분홍 꽃가지, 푸른 연꽃이 그려진 도자기 찻주전자, 그리고 둥근 나무 테이블 위의 작은 과자 접시들.</p>
<p>사진 속 작은 것 하나하나에 추억이 담겨 있습니다.</p>
<ul>
<li><strong>논라 벽</strong> – 햇볕과 비를 가려 주던 베트남 여성들의 익숙한 삿갓이 작은 달처럼 동그랗게 늘어서 있습니다.</li>
<li><strong>푸른 연꽃 도자기 찻주전자</strong> – 하얀 유약 위의 쪽빛은 귀한 손님이 올 때만 꺼내던 할머니의 찻잔 세트를 떠올리게 합니다.</li>
<li><strong>빨간 아오자이와 엮은 부채</strong> – 짙은 초록 벽 앞에서 부드럽고도 선명하게, 옛 그림 속 한 획처럼.</li>
<li><strong>둥근 나무 테이블</strong> – 몇 사람이 가까이 앉기에 딱 좋은 크기, 가운데에는 차와 과자, 그리고 이야기.</li>
</ul>
<p>화려한 장식은 필요 없습니다. 소박한 물건 몇 가지만 나란히 두어도 가깝고 특별한 베트남의 한 귀퉁이가 됩니다.</p>
<h2>잠시 천천히</h2>
<p>그것은 단순한 애프터눈 티가 아니라, 잠시 속도를 늦추고 내 마음에 귀 기울이며 익숙한 것들을 조금 더 사랑하게 되는 시간입니다.</p>
<p>바쁜 날들 속에서 우리는 급히 먹고 급히 마시며, 눈을 마주하기보다 화면 너머로 더 많이 이야기합니다. 오후에 천천히 차를 따르고, 도자기 잔에 떨어지는 소리를 듣고, 처마 밖 빛이 바뀌는 것을 바라보는 시간… 때로는 그것이 마음을 가볍게 해 주는 전부입니다.</p>
<h2>예쁜 아오자이 사진을 위한 팁</h2>
<p>레트로 감성의 아오자이 촬영을 계획하고 있다면, 이번 사진에서 얻은 몇 가지 팁을 참고하세요.</p>
<ul>
<li><strong>배경과 대비되는 색 고르기:</strong> 짙은 초록 벽에는 빨강, 하양, 연노랑 아오자이가 잘 어울립니다.</li>
<li><strong>익숙한 소품 더하기:</strong> 엮은 부채, 도자기 찻잔, 꽃가지 – 단순하지만 이야기가 생깁니다.</li>
<li><strong>오후의 빛 활용하기:</strong> 비스듬히 들어오는 부드러운 빛이 피부와 옷감을 더 은은하게 보여 줍니다.</li>
<li><strong>자연스러운 순간 담기:</strong> 차를 따르거나 잔을 들거나 꽃을 바라보는 순간이 정해진 포즈보다 예쁠 때가 많습니다.</li>
</ul>
<p>논라 벽 외에도 다른 포토존이 있으니 <a href="/ko/#space">매장 분위기</a>에서 확인해 보세요. 여러 명이 함께 촬영하러 오신다면 미리 <a href="tel:0866461221">0866 461 221</a>로 전화해 적당한 시간을 문의해 주세요.</p>
<h2>Cơm Nhà에서 오후의 차 한잔 약속을</h2>
<p>사진 속 찻자리는 매장 안에 있습니다. 친구, 어머니, 자매, 소중한 사람과 이런 애프터눈 티를 즐기고 싶다면 <a href="tel:0866461221">0866 461 221</a>로 전화하거나 Zalo로 메시지를 보내 주세요. 자세한 안내와 자리 예약을 도와드립니다. 느긋한 오후, 차 몇 잔, 이야기 몇 개 – 그것으로 충분합니다.</p>
<p>이렇게 평온한 오후의 차를 누구와 함께하고 싶으신가요?</p>
<p><em>Cơm Nhà Phan Thiết – 한 번 맛보면 잊지 못하고, 떠올리면 그리워집니다.</em></p>
"""),
}),
dict(slug="lau-tha-phan-thiet", date="2026-12-01", img="lau-tha", T={
"vi": dict(
    title="Lẩu thả Phan Thiết là gì? Cách ăn lẩu thả đúng kiểu",
    h1="Lẩu thả Phan Thiết – món lẩu “cuốn rồi thả” đặc trưng xứ biển",
    desc="Lẩu thả Phan Thiết gồm những gì, ăn thế nào cho đúng và ăn lẩu thả ở đâu tại Phan Thiết. Giải thích dễ hiểu cho người lần đầu thưởng thức.",
    alt="Lẩu thả Phan Thiết bày trên mâm tròn cùng rau sống và nồi nước lẩu",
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
<p>Tại <strong>Cơm Nhà Phan Thiết</strong> (F45 Tôn Thất Tùng, P. Phú Thủy), món <strong>{n_lau}</strong> có 3 cỡ:</p>
{lau_prices}
<p>Thành phần có thể thay đổi theo nguyên liệu trong ngày – bạn cứ hỏi nhân viên khi gọi món. Ngoài lẩu thả, quán còn có lẩu cá bớp lá giang, lẩu hải sản chua cay, lẩu gà lá é và lẩu riêu cua bắp bò.</p>
"""),
"en": dict(
    title="What is Phan Thiet “lẩu thả”? How to eat this local hotpot",
    h1="Phan Thiet “lẩu thả” – the roll-and-pour hotpot of the coast",
    desc="What goes into Phan Thiet's lẩu thả hotpot, how to eat it the local way, and where to try it in Phan Thiet. A simple guide for first-timers.",
    alt="Phan Thiet lẩu thả hotpot served on a round tray with fresh herbs and a pot of broth",
    body="""
<p>Ask anyone about Phan Thiet specialties and <strong>lẩu thả</strong> will come up. It is quite different from an ordinary hotpot: instead of dipping each ingredient into the pot, you <em>roll</em> the ingredients in rice paper or put them in your bowl, then <em>pour</em> (“thả”) the hot broth over them – hence the name.</p>
<h2>What is in lẩu thả?</h2>
<p>Lẩu thả is usually arranged on a large round tray, the ingredients laid out in colourful layers like a flower. Recipes vary from family to family, but a typical tray includes:</p>
<ul>
  <li><strong>Fish</strong>: mai fish or herring, cleaned and lightly cured with lime.</li>
  <li>Thinly sliced <strong>boiled pork</strong>, <strong>shrimp</strong>, sometimes squid.</li>
  <li>Thin <strong>omelette</strong> cut into strips.</li>
  <li>Shredded <strong>green mango and carrot</strong>, <strong>roasted peanuts</strong>, fried shallots.</li>
  <li>Assorted <strong>fresh herbs</strong>, <strong>rice vermicelli</strong> and <strong>rice paper</strong>.</li>
</ul>
<p>It comes with a pot of hot, light <strong>broth</strong> and a dipping sauce.</p>
<h2>How to eat lẩu thả</h2>
<ol>
  <li>Put some vermicelli, herbs and ingredients from the tray into your bowl (or roll them in rice paper).</li>
  <li>Pour the boiling broth over the top – the heat gently cooks the fish and releases the aroma of the herbs.</li>
  <li>Add dipping sauce and peanuts to taste, and eat while it is hot.</li>
</ol>
<p>Lẩu thả is best shared with friends or family: everyone rolls, pours and chats around the same table.</p>
<h2>Where to eat lẩu thả in Phan Thiet</h2>
<p>At <strong>Cơm Nhà Phan Thiết</strong> (F45 Tôn Thất Tùng, Phú Thủy), our <strong>{n_lau}</strong> comes in 3 sizes:</p>
{lau_prices}
<p>Ingredients may vary with the day's market – just ask our staff when ordering. Besides lẩu thả, we also serve cobia hotpot with giang leaves, spicy &amp; sour seafood hotpot, chicken hotpot with lemon basil, and crab paste &amp; beef shank hotpot.</p>
"""),
"zh": dict(
    title="藩切撒料火锅（Lẩu thả）是什么？地道吃法介绍",
    h1="藩切撒料火锅 Lẩu thả——“卷好再浇汤”的海滨特色火锅",
    desc="藩切撒料火锅有哪些食材、怎么吃才地道、在藩切哪里能吃到。写给第一次品尝的你。",
    alt="摆在圆盘上的藩切撒料火锅，配新鲜香草和一锅热汤",
    body="""
<p>说起藩切（Phan Thiết）特色美食，很多人第一个想到的就是<strong>撒料火锅（lẩu thả）</strong>。它和一般火锅很不一样：不是把食材放进锅里涮，而是先用米纸<em>卷</em>好或夹进碗里，再把滚烫的汤<em>浇</em>上去——“thả”就是“放、浇”的意思。</p>
<h2>撒料火锅有哪些食材？</h2>
<p>撒料火锅通常摆在一个大圆盘上，各种食材一层层排开，色彩缤纷，像一朵花。各家做法不同，一般包括：</p>
<ul>
  <li><strong>鱼</strong>：处理干净、用青柠略微腌过的 mai 鱼或鲱鱼。</li>
  <li>切薄片的<strong>白煮猪肉</strong>、<strong>虾</strong>，有时还有鱿鱼。</li>
  <li>煎成薄片再切丝的<strong>鸡蛋</strong>。</li>
  <li><strong>青芒果丝、胡萝卜丝</strong>、<strong>烤花生</strong>、炸红葱。</li>
  <li>各种<strong>香草</strong>、<strong>米线</strong>和<strong>米纸</strong>。</li>
</ul>
<p>另配一锅清淡的热<strong>汤底</strong>和蘸酱。</p>
<h2>怎么吃才地道？</h2>
<ol>
  <li>取一些米线、香草和盘中食材放进碗里（或用米纸卷起来）。</li>
  <li>把滚烫的汤浇在上面——热度让鱼肉微熟，香草香气四溢。</li>
  <li>按口味加蘸酱和花生，趁热享用。</li>
</ol>
<p>撒料火锅最适合朋友或家人一起吃：大家一起卷、一起浇，边吃边聊。</p>
<h2>在藩切哪里吃撒料火锅？</h2>
<p>在 <strong>Cơm Nhà Phan Thiết</strong>（F45 Tôn Thất Tùng, 富水坊），<strong>{n_lau}</strong> 有 3 种份量：</p>
{lau_prices}
<p>食材会依当天市场情况调整，点菜时可询问服务员。除撒料火锅外，本店还有 giang 叶军曹鱼火锅、酸辣海鲜火锅、柠檬罗勒鸡肉火锅和蟹膏牛腱火锅。</p>
"""),
"ru": dict(
    title="Что такое «лау тха» из Фантьета и как его правильно есть",
    h1="«Лау тха» – фантьетский хого, который заворачивают и заливают бульоном",
    desc="Из чего состоит хого «лау тха», как его едят местные и где попробовать в Фантьете. Простое объяснение для тех, кто пробует впервые.",
    alt="Фантьетский хого «лау тха» на круглом подносе со свежей зеленью и кастрюлей бульона",
    body="""
<p>Среди фирменных блюд Фантьета первым обычно вспоминают <strong>«лау тха» (lẩu thả)</strong>. Он совсем не похож на обычный хого: продукты не опускают в кастрюлю по одному, а <em>заворачивают</em> в рисовую бумагу или кладут в пиалу и <em>заливают</em> горячим бульоном – отсюда и название («thả» – «опускать, заливать»).</p>
<h2>Из чего состоит «лау тха»?</h2>
<p>Блюдо подают на большом круглом подносе, где продукты разложены разноцветными слоями, словно цветок. В каждой семье свой рецепт, но обычно там есть:</p>
<ul>
  <li><strong>Рыба</strong>: рыба май или сельдь, очищенная и слегка замаринованная в лайме.</li>
  <li>Тонко нарезанная <strong>отварная свинина</strong>, <strong>креветки</strong>, иногда кальмар.</li>
  <li>Тонкий <strong>омлет</strong>, нарезанный соломкой.</li>
  <li>Тёртые <strong>зелёное манго и морковь</strong>, <strong>жареный арахис</strong>, жареный лук-шалот.</li>
  <li>Разная <strong>зелень</strong>, <strong>рисовая вермишель</strong> и <strong>рисовая бумага</strong>.</li>
</ul>
<p>К этому подают кастрюлю горячего лёгкого <strong>бульона</strong> и соус.</p>
<h2>Как правильно есть «лау тха»</h2>
<ol>
  <li>Положите в пиалу немного вермишели, зелени и продуктов с подноса (или заверните их в рисовую бумагу).</li>
  <li>Залейте сверху кипящим бульоном – он слегка доводит рыбу до готовности и раскрывает аромат зелени.</li>
  <li>Добавьте соус и арахис по вкусу и ешьте, пока горячее.</li>
</ol>
<p>«Лау тха» лучше всего есть компанией или всей семьёй: все вместе заворачивают, заливают и общаются за одним столом.</p>
<h2>Где попробовать «лау тха» в Фантьете</h2>
<p>В <strong>Cơm Nhà Phan Thiết</strong> (F45 Tôn Thất Tùng, Фу Тхюи) блюдо <strong>{n_lau}</strong> подаётся в 3 размерах:</p>
{lau_prices}
<p>Состав может меняться в зависимости от продуктов дня – уточняйте у персонала при заказе. Кроме «лау тха», у нас есть хого из кобии с листьями жанг, острый кисло-острый хого с морепродуктами, куриный хого с лимонным базиликом и хого с крабовой пастой и говяжьей голяшкой.</p>
"""),
"ja": dict(
    title="ファンティエット名物「ラウター（Lẩu thả）」とは？正しい食べ方",
    h1="ファンティエットの「ラウター」――巻いてスープをかける海辺の名物鍋",
    desc="ファンティエット名物ラウター鍋の具材、地元流の食べ方、ファンティエットで食べられるお店をわかりやすく紹介します。",
    alt="丸い大皿に盛られたファンティエットのラウター鍋と香草、スープの鍋",
    body="""
<p>ファンティエット（Phan Thiết）の名物といえば、まず挙がるのが<strong>ラウター（lẩu thả）</strong>です。一般的な鍋とは食べ方が違い、具材を鍋に入れるのではなく、ライスペーパーで<em>巻いたり</em>お椀に取ったりして、熱々のスープを<em>かけて</em>食べます。「thả」は「入れる・かける」という意味です。</p>
<h2>ラウターの具材</h2>
<p>ラウターは大きな丸皿に盛られ、色とりどりの具材が花のように並べられます。家庭によって違いますが、一般的には次のような具材です。</p>
<ul>
  <li><strong>魚</strong>：下処理してライムで軽くしめたカーマイ（cá mai）やニシン。</li>
  <li>薄切りの<strong>ゆで豚</strong>、<strong>エビ</strong>、時にはイカ。</li>
  <li>薄焼き<strong>卵</strong>の細切り。</li>
  <li>千切りの<strong>青マンゴー・にんじん</strong>、<strong>ローストピーナッツ</strong>、揚げエシャロット。</li>
  <li>いろいろな<strong>香草</strong>、<strong>ブン（米麺）</strong>、<strong>ライスペーパー</strong>。</li>
</ul>
<p>あっさりした熱々の<strong>スープ</strong>とつけだれが付きます。</p>
<h2>ラウターの食べ方</h2>
<ol>
  <li>ブン、香草、皿の具材をお椀に取ります（またはライスペーパーで巻きます）。</li>
  <li>沸騰したスープを上からかけます。熱で魚がほどよく火が通り、香草の香りが立ちます。</li>
  <li>お好みでたれやピーナッツを加え、熱いうちにどうぞ。</li>
</ol>
<p>ラウターはグループや家族で囲むのがいちばん。みんなで巻いて、かけて、おしゃべりしながら楽しめます。</p>
<h2>ファンティエットでラウターを食べるなら</h2>
<p><strong>Cơm Nhà Phan Thiết</strong>（F45 Tôn Thất Tùng, フートゥイ）の<strong>{n_lau}</strong>は3サイズあります。</p>
{lau_prices}
<p>具材はその日の仕入れにより変わることがあります。ご注文の際にスタッフにお尋ねください。ラウターのほか、スギのザン葉鍋、海鮮の甘酸っぱ辛い鍋、鶏肉とレモンバジルの鍋、カニみそと牛すね肉の鍋もございます。</p>
"""),
"ko": dict(
    title="판티엣 ‘러우타(Lẩu thả)’란? 제대로 먹는 법",
    h1="판티엣 러우타 – 싸서 국물을 붓는 바닷가 명물 전골",
    desc="판티엣 명물 러우타 전골에는 무엇이 들어가는지, 현지식으로 먹는 법, 판티엣에서 어디서 먹을 수 있는지 처음 먹는 분을 위해 쉽게 정리했습니다.",
    alt="둥근 쟁반에 차려진 판티엣 러우타와 신선한 허브, 전골 국물",
    body="""
<p>판티엣(Phan Thiết)의 명물 요리라고 하면 많은 사람이 <strong>러우타(lẩu thả)</strong>를 떠올립니다. 일반 전골과는 먹는 방식이 다릅니다. 재료를 냄비에 넣어 익히는 대신, 라이스페이퍼에 <em>싸거나</em> 그릇에 담은 뒤 뜨거운 국물을 <em>부어</em> 먹습니다. ‘thả’는 ‘넣다, 붓다’라는 뜻입니다.</p>
<h2>러우타에는 무엇이 들어가나요?</h2>
<p>러우타는 보통 큰 원형 쟁반에 담겨 나오며, 재료들이 꽃처럼 알록달록하게 층층이 놓입니다. 집집마다 조금씩 다르지만 보통 다음과 같은 재료가 들어갑니다.</p>
<ul>
  <li><strong>생선</strong>: 손질 후 라임으로 살짝 절인 까마이(cá mai) 또는 청어.</li>
  <li>얇게 썬 <strong>삶은 돼지고기</strong>, <strong>새우</strong>, 때로는 오징어.</li>
  <li>얇게 부쳐 채 썬 <strong>달걀지단</strong>.</li>
  <li>채 썬 <strong>그린망고와 당근</strong>, <strong>볶은 땅콩</strong>, 튀긴 샬롯.</li>
  <li>여러 가지 <strong>허브</strong>, <strong>분(쌀국수면)</strong>, <strong>라이스페이퍼</strong>.</li>
</ul>
<p>여기에 담백하고 뜨거운 <strong>전골 국물</strong>과 소스가 함께 나옵니다.</p>
<h2>러우타 먹는 법</h2>
<ol>
  <li>분, 허브, 쟁반 위 재료를 그릇에 담습니다(또는 라이스페이퍼에 쌉니다).</li>
  <li>끓는 국물을 위에 붓습니다. 열기로 생선이 살짝 익고 허브 향이 살아납니다.</li>
  <li>취향에 따라 소스와 땅콩을 더해 뜨거울 때 드세요.</li>
</ol>
<p>러우타는 친구나 가족과 함께 먹을 때 가장 좋습니다. 한 상에 둘러앉아 함께 싸고, 붓고, 이야기를 나누며 즐기세요.</p>
<h2>판티엣에서 러우타를 먹으려면</h2>
<p><strong>Cơm Nhà Phan Thiết</strong>(F45 Tôn Thất Tùng, 푸투이)의 <strong>{n_lau}</strong>는 3가지 크기가 있습니다.</p>
{lau_prices}
<p>재료는 그날 시장 상황에 따라 달라질 수 있으니 주문 시 직원에게 문의해 주세요. 러우타 외에도 코비아 쟝잎 전골, 새콤매콤 해산물 전골, 레몬바질 닭고기 전골, 게장 소정강이 전골이 있습니다.</p>
"""),
}),

dict(slug="goi-ca-mai-phan-thiet", date="2026-12-01", img="goi-ca-mai", T={
"vi": dict(
    title="Gỏi cá mai Phan Thiết: món gỏi cuốn bánh tráng nổi tiếng xứ biển",
    h1="Gỏi cá mai Phan Thiết – tươi, chua nhẹ, cuốn bánh tráng",
    desc="Gỏi cá mai là gì, làm từ cá gì, ăn kèm gì và ăn gỏi cá mai ở đâu tại Phan Thiết. Hướng dẫn cách cuốn và chấm cho người lần đầu thử.",
    alt="Gỏi cá mai Phan Thiết với xoài xanh, rau thơm, bánh tráng mè và chén nước chấm",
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
<p>Tại <strong>Cơm Nhà Phan Thiết</strong>, món <strong>{n_goi}</strong> có giá <strong>{goi_price}</strong>, gồm cá mai trộn thính và rau thơm, ăn kèm bánh tráng và nước chấm của quán. Món hợp làm khai vị cho cả bàn trước khi ăn cơm hoặc lẩu.</p>
"""),
"en": dict(
    title="Gỏi cá mai: Phan Thiet’s famous mai fish rice-paper roll",
    h1="Phan Thiet “gỏi cá mai” – fresh, tangy and wrapped in rice paper",
    desc="What gỏi cá mai is, which fish it uses, what it is served with and where to try it in Phan Thiet. How to roll and dip it, for first-timers.",
    alt="Phan Thiet mai fish salad with green mango, herbs, sesame rice cracker and dipping sauce",
    body="""
<p><strong>Gỏi cá mai</strong> is one of the most talked-about specialties of Phan Thiet. This raw fish salad is lightly tangy, fragrant with toasted rice powder and herbs, and eaten wrapped in rice paper with a rich dipping sauce.</p>
<h2>What is mai fish?</h2>
<p>Mai fish is a small, flat sea fish with white, mild-tasting flesh, common along the coast of central and south-central Vietnam. Being small and tender, it is ideal for a salad.</p>
<h2>How is gỏi cá mai made?</h2>
<p>The fish is cleaned and filleted, then “cooked” with acidity (lime or vinegar) until the flesh turns opaque white. It is then tossed with <strong>thính</strong> (toasted rice powder), onion, chilli and herbs.</p>
<h2>What it comes with, and how to roll it</h2>
<ul>
  <li><strong>Rice paper</strong> (often with a crispy grilled sesame rice cracker too).</li>
  <li><strong>Fresh greens</strong>, herbs and shredded <strong>green mango</strong>.</li>
  <li>A thick, nutty <strong>peanut-based dipping sauce</strong> – the soul of the dish.</li>
</ul>
<p>To eat: lay out a sheet of rice paper, add greens, mango and some fish salad, roll it up and dip generously in the sauce.</p>
<h2>Where to try gỏi cá mai in Phan Thiet</h2>
<p>At <strong>Cơm Nhà Phan Thiết</strong>, our <strong>{n_goi}</strong> is <strong>{goi_price}</strong>: mai fish tossed with toasted rice powder and herbs, served with rice paper and our house dipping sauce. It makes a great starter for the whole table before rice dishes or hotpot.</p>
"""),
"zh": dict(
    title="藩切 mai 鱼生沙拉（Gỏi cá mai）：海滨名菜米纸卷",
    h1="藩切 mai 鱼生沙拉——鲜嫩微酸，用米纸卷着吃",
    desc="mai 鱼生沙拉是什么、用什么鱼做、配什么吃，以及在藩切哪里能吃到。第一次吃也能学会的卷法和蘸法。",
    alt="藩切 mai 鱼生沙拉，配青芒果、香草、芝麻米饼和蘸酱",
    body="""
<p><strong>mai 鱼生沙拉（gỏi cá mai）</strong>是来藩切最常被提起的特色菜之一。味道微酸，带有炒米粉和香草的香气，用米纸卷起来蘸浓郁的酱汁吃。</p>
<h2>mai 鱼是什么鱼？</h2>
<p>mai 鱼是一种体形小而扁的海鱼，肉白、腥味轻，常见于越南中部和中南部沿海。鱼小肉嫩，非常适合做凉拌生鱼。</p>
<h2>mai 鱼生沙拉怎么做？</h2>
<p>鱼处理干净后取肉，用酸味（青柠或醋）“腌熟”，直到鱼肉变成乳白色。再拌入<strong>炒米粉（thính）</strong>、洋葱、辣椒和香草。</p>
<h2>配菜和卷法</h2>
<ul>
  <li><strong>米纸</strong>（通常还配有烤芝麻米饼，口感香脆）。</li>
  <li><strong>生菜</strong>、香草和<strong>青芒果丝</strong>。</li>
  <li>浓稠、带花生香的<strong>蘸酱</strong>——这道菜的灵魂。</li>
</ul>
<p>吃法：铺开米纸，放上生菜、芒果和少许鱼生，卷起来，蘸满酱汁。</p>
<h2>在藩切哪里吃 mai 鱼生沙拉？</h2>
<p>在 <strong>Cơm Nhà Phan Thiết</strong>，<strong>{n_goi}</strong> 售价 <strong>{goi_price}</strong>：mai 鱼拌炒米粉和香草，配米纸及本店蘸酱。很适合全桌在吃饭或火锅前作为开胃菜。</p>
"""),
"ru": dict(
    title="Салат из рыбы май (gỏi cá mai) – знаменитые роллы Фантьета",
    h1="«Гои ка май» из Фантьета – свежо, с кислинкой и в рисовой бумаге",
    desc="Что такое салат из рыбы май, из какой рыбы его готовят, с чем подают и где попробовать в Фантьете. Как заворачивать и макать – для новичков.",
    alt="Салат из рыбы май с зелёным манго, зеленью, кунжутной рисовой лепёшкой и соусом",
    body="""
<p><strong>Салат из рыбы май (gỏi cá mai)</strong> – одно из самых известных фирменных блюд Фантьета. У него лёгкая кислинка, аромат обжаренной рисовой муки и зелени; его заворачивают в рисовую бумагу и макают в насыщенный соус.</p>
<h2>Что за рыба май?</h2>
<p>Май – небольшая плоская морская рыба с белым, почти не пахнущим мясом, распространённая у побережья центрального и южно-центрального Вьетнама. Маленькая и нежная, она идеально подходит для салата.</p>
<h2>Как готовят «гои ка май»?</h2>
<p>Рыбу чистят, снимают филе и «доводят до готовности» кислотой (лаймом или уксусом), пока мясо не станет матово-белым. Затем её смешивают с <strong>тхинь</strong> (обжаренной рисовой мукой), луком, перцем чили и зеленью.</p>
<h2>С чем подают и как заворачивать</h2>
<ul>
  <li><strong>Рисовая бумага</strong> (часто ещё хрустящая рисовая лепёшка с кунжутом).</li>
  <li><strong>Свежая зелень</strong>, травы и тёртое <strong>зелёное манго</strong>.</li>
  <li>Густой <strong>соус на основе арахиса</strong> – душа этого блюда.</li>
</ul>
<p>Как есть: разложите лист рисовой бумаги, положите зелень, манго и немного салата, сверните и щедро обмакните в соус.</p>
<h2>Где попробовать в Фантьете</h2>
<p>В <strong>Cơm Nhà Phan Thiết</strong> блюдо <strong>{n_goi}</strong> стоит <strong>{goi_price}</strong>: рыба май с обжаренной рисовой мукой и зеленью, рисовая бумага и наш фирменный соус. Отличная закуска на весь стол перед основными блюдами или хого.</p>
"""),
"ja": dict(
    title="ファンティエット名物「カーマイの和え物（Gỏi cá mai）」ライスペーパー巻き",
    h1="ファンティエットの「ゴイ・カーマイ」――爽やかな酸味をライスペーパーで巻いて",
    desc="ゴイ・カーマイとはどんな料理か、使う魚、付け合わせ、ファンティエットで食べられるお店を紹介。巻き方・つけ方も解説します。",
    alt="青マンゴー、香草、ごま入りライスせんべい、つけだれを添えたファンティエットのカーマイの和え物",
    body="""
<p><strong>ゴイ・カーマイ（gỏi cá mai）</strong>は、ファンティエットでもっともよく知られた名物料理のひとつです。ほどよい酸味に炒り米粉と香草の香りが広がり、ライスペーパーで巻いて濃厚なたれにつけて食べます。</p>
<h2>カーマイとはどんな魚？</h2>
<p>カーマイは小さく平たい海水魚で、白身でくせが少なく、ベトナム中部から南中部の沿岸でよく獲れます。小ぶりで身がやわらかいため、和え物にぴったりです。</p>
<h2>ゴイ・カーマイの作り方</h2>
<p>魚を下処理して身を取り、ライムや酢の酸味で身が白くなるまで「しめ」ます。そこに<strong>ティン（炒り米粉）</strong>、玉ねぎ、唐辛子、香草を和えます。</p>
<h2>付け合わせと巻き方</h2>
<ul>
  <li><strong>ライスペーパー</strong>（パリッとしたごま入りライスせんべいが付くことも）。</li>
  <li><strong>生野菜</strong>、香草、千切りの<strong>青マンゴー</strong>。</li>
  <li>とろりとしたピーナッツ風味の<strong>つけだれ</strong>――この料理の決め手です。</li>
</ul>
<p>食べ方：ライスペーパーを広げ、野菜、マンゴー、和え物を少しのせて巻き、たれにたっぷりつけてどうぞ。</p>
<h2>ファンティエットでゴイ・カーマイを食べるなら</h2>
<p><strong>Cơm Nhà Phan Thiết</strong>の<strong>{n_goi}</strong>は<strong>{goi_price}</strong>。カーマイを炒り米粉と香草で和え、ライスペーパーと当店のつけだれを添えてお出しします。ご飯や鍋の前に、みんなでつまむ前菜におすすめです。</p>
"""),
"ko": dict(
    title="판티엣 까마이 생선회 무침(Gỏi cá mai): 유명한 라이스페이퍼 쌈",
    h1="판티엣 고이 까마이 – 상큼하고 신선한 라이스페이퍼 쌈",
    desc="고이 까마이가 무엇인지, 어떤 생선으로 만드는지, 무엇과 함께 먹는지, 판티엣 어디서 먹을 수 있는지 소개합니다. 싸는 법과 찍어 먹는 법도 정리했습니다.",
    alt="그린망고, 허브, 참깨 라이스크래커, 소스를 곁들인 판티엣 까마이 생선회 무침",
    body="""
<p><strong>고이 까마이(gỏi cá mai)</strong>는 판티엣에서 가장 많이 이야기되는 명물 요리 중 하나입니다. 은은한 새콤함에 볶은 쌀가루와 허브 향이 어우러지며, 라이스페이퍼에 싸서 진한 소스에 찍어 먹습니다.</p>
<h2>까마이는 어떤 생선인가요?</h2>
<p>까마이는 작고 납작한 바닷물고기로, 살이 희고 비린내가 적어 베트남 중부와 중남부 해안에서 흔히 잡힙니다. 작고 살이 부드러워 무침에 잘 어울립니다.</p>
<h2>고이 까마이는 어떻게 만드나요?</h2>
<p>생선을 손질해 살만 발라낸 뒤, 라임이나 식초의 신맛으로 살이 하얗게 될 때까지 ‘익힙니다’. 그다음 <strong>틴(볶은 쌀가루)</strong>, 양파, 고추, 허브와 함께 버무립니다.</p>
<h2>곁들임과 싸는 법</h2>
<ul>
  <li><strong>라이스페이퍼</strong>(바삭한 참깨 라이스크래커가 함께 나오기도 합니다).</li>
  <li><strong>생채소</strong>, 허브, 채 썬 <strong>그린망고</strong>.</li>
  <li>걸쭉하고 고소한 <strong>땅콩 소스</strong> – 이 요리의 핵심입니다.</li>
</ul>
<p>먹는 법: 라이스페이퍼를 펴고 채소, 망고, 생선 무침을 조금 올려 말아서 소스에 듬뿍 찍어 드세요.</p>
<h2>판티엣에서 고이 까마이를 먹으려면</h2>
<p><strong>Cơm Nhà Phan Thiết</strong>의 <strong>{n_goi}</strong>는 <strong>{goi_price}</strong>입니다. 까마이를 볶은 쌀가루와 허브로 버무리고 라이스페이퍼와 가게 특제 소스를 곁들여 드립니다. 식사나 전골 전에 함께 나눠 먹는 전채로 좋습니다.</p>
"""),
}),

dict(slug="an-gi-o-phan-thiet", date="2026-12-01", img="ca-chim", T={
"vi": dict(
    title="Ăn gì ở Phan Thiết? Gợi ý các món đặc sản nên thử",
    h1="Ăn gì ở Phan Thiết? Những món đặc sản nên thử",
    desc="Gợi ý món ngon Phan Thiết cho khách du lịch: lẩu thả, gỏi cá mai, bánh căn, bánh canh chả cá, hải sản… và nơi ăn cơm gia đình ngay trung tâm Phan Thiết.",
    alt="Cá chim biển chiên giòn ăn kèm xoài xanh và rau thơm",
    body="""
<p>Phan Thiết không chỉ có biển và đồi cát – ẩm thực nơi đây gắn liền với <strong>cá, hải sản và nước mắm</strong>. Dưới đây là những món bạn nên thử khi ghé thành phố biển này.</p>
<h2>1. Lẩu thả</h2>
<p>Món lẩu “cuốn rồi chan” với cá, thịt, trứng thái sợi, xoài xanh, rau thơm và bánh tráng. Xem thêm: <a href="{b}lau-tha-phan-thiet/">Lẩu thả Phan Thiết là gì?</a></p>
<h2>2. Gỏi cá mai</h2>
<p>Cá mai trộn chua nhẹ với thính và rau, cuốn bánh tráng chấm nước sốt đậu phộng. Xem thêm: <a href="{b}goi-ca-mai-phan-thiet/">Gỏi cá mai Phan Thiết</a>.</p>
<h2>3. Bánh căn</h2>
<p>Bánh nhỏ đổ trong khuôn đất, ăn với nước mắm hoặc nước chấm cá, thường bán vào buổi sáng và chiều tối.</p>
<h2>4. Bánh canh chả cá</h2>
<p>Sợi bánh canh dai, nước dùng ngọt từ cá và chả cá chiên – món ăn sáng quen thuộc của người Phan Thiết.</p>
<h2>5. Hải sản và cá khô</h2>
<p>Mực, tôm, cá chim, cá khô… là những thứ dễ tìm ở Phan Thiết, có thể ăn tại chỗ hoặc mua làm quà.</p>
<h2>Muốn ăn cơm nhà, món Phan Thiết – ghé đâu?</h2>
<p>Nếu bạn muốn một bữa cơm kiểu gia đình với món Phan Thiết, <strong>Cơm Nhà Phan Thiết</strong> (F45 Tôn Thất Tùng, P. Phú Thủy) có:</p>
<ul>
  <li>{n_lau} – {lau_from}</li>
  <li>{n_goi} – {goi_price}</li>
  <li>{n_cachim} – {cachim_price}</li>
  <li>Món theo ngày như mắm chưng, cá khô đổng chiên, mẹt chả cuốn cá trích (tùy nguyên liệu trong ngày, vui lòng hỏi nhân viên).</li>
</ul>
<p>Quán phục vụ món mặn, canh, gỏi, lẩu ăn kèm cơm thố – mức chi khoảng 100.000–200.000 VNĐ/người.</p>
<p><em>Lưu ý: bánh căn và bánh canh chả cá là món đường phố Phan Thiết, không có trong thực đơn của quán.</em></p>
"""),
"en": dict(
    title="What to eat in Phan Thiet: local specialties worth trying",
    h1="What to eat in Phan Thiet? Specialties you should try",
    desc="Phan Thiet food guide: lẩu thả hotpot, mai fish salad, bánh căn, fish cake noodle soup, seafood… and where to have a family-style Vietnamese meal.",
    alt="Crispy fried pomfret with green mango and fresh herbs",
    body="""
<p>Phan Thiet is more than beaches and sand dunes – its food is all about <strong>fish, seafood and fish sauce</strong>. Here are the dishes worth trying when you visit this seaside city.</p>
<h2>1. Lẩu thả</h2>
<p>A “roll and pour” hotpot with fish, pork, shredded omelette, green mango, herbs and rice paper. Read more: <a href="{b}lau-tha-phan-thiet/">What is Phan Thiet lẩu thả?</a></p>
<h2>2. Gỏi cá mai (mai fish salad)</h2>
<p>Lightly cured mai fish tossed with toasted rice powder and herbs, rolled in rice paper and dipped in peanut sauce. Read more: <a href="{b}goi-ca-mai-phan-thiet/">Phan Thiet mai fish salad</a>.</p>
<h2>3. Bánh căn</h2>
<p>Small rice cakes cooked in clay moulds, eaten with fish sauce or a fish-based dip, usually sold in the morning and early evening.</p>
<h2>4. Bánh canh chả cá</h2>
<p>Chewy thick noodles in a sweet fish broth with fried fish cake – a classic Phan Thiet breakfast.</p>
<h2>5. Seafood and dried fish</h2>
<p>Squid, shrimp, pomfret, dried fish… are easy to find in Phan Thiet, to eat on the spot or take home as gifts.</p>
<h2>Looking for a home-style meal with Phan Thiet dishes?</h2>
<p>For a family-style Vietnamese meal with local flavours, <strong>Cơm Nhà Phan Thiết</strong> (F45 Tôn Thất Tùng, Phú Thủy) serves:</p>
<ul>
  <li>{n_lau} – {lau_from}</li>
  <li>{n_goi} – {goi_price}</li>
  <li>{n_cachim} – {cachim_price}</li>
  <li>Daily specials such as steamed fermented fish custard, fried dried threadfin bream and herring fish roll platter (depending on the day's market – please ask our staff).</li>
</ul>
<p>We serve braised dishes, soups, salads and hotpots with pot-cooked rice – around 100,000–200,000 VND per person.</p>
<p><em>Note: bánh căn and bánh canh chả cá are Phan Thiet street foods and are not on our menu.</em></p>
"""),
"zh": dict(
    title="藩切吃什么？必尝特色美食推荐",
    h1="藩切吃什么？这些特色美食一定要尝",
    desc="写给游客的藩切美食指南：撒料火锅、mai 鱼生沙拉、陶模小米饼、鱼饼粗米粉汤、海鲜……以及在市区哪里能吃到越南家常菜。",
    alt="香脆炸鲳鱼配青芒果和香草",
    body="""
<p>藩切不只有海滩和沙丘——这里的饮食离不开<strong>鱼、海鲜和鱼露</strong>。来到这座海滨城市，以下美食值得一试。</p>
<h2>1. 撒料火锅（Lẩu thả）</h2>
<p>“卷好再浇汤”的火锅，有鱼、猪肉、蛋丝、青芒果、香草和米纸。延伸阅读：<a href="{b}lau-tha-phan-thiet/">藩切撒料火锅是什么？</a></p>
<h2>2. mai 鱼生沙拉（Gỏi cá mai）</h2>
<p>微酸腌制的 mai 鱼拌炒米粉和香草，用米纸卷起，蘸花生酱汁。延伸阅读：<a href="{b}goi-ca-mai-phan-thiet/">藩切 mai 鱼生沙拉</a>。</p>
<h2>3. 陶模小米饼（Bánh căn）</h2>
<p>用陶土模具烤成的小米饼，配鱼露或鱼汁蘸酱，通常在早上和傍晚售卖。</p>
<h2>4. 鱼饼粗米粉汤（Bánh canh chả cá）</h2>
<p>筋道的粗米粉，配鲜甜鱼汤和炸鱼饼——藩切人常吃的早餐。</p>
<h2>5. 海鲜和鱼干</h2>
<p>鱿鱼、虾、鲳鱼、鱼干……在藩切都很容易买到，可以当场吃，也可以买回去送人。</p>
<h2>想吃藩切风味的家常饭，去哪里？</h2>
<p>想吃一顿带藩切风味的越南家常饭，<strong>Cơm Nhà Phan Thiết</strong>（F45 Tôn Thất Tùng, 富水坊）供应：</p>
<ul>
  <li>{n_lau} – {lau_from}</li>
  <li>{n_goi} – {goi_price}</li>
  <li>{n_cachim} – {cachim_price}</li>
  <li>每日特色菜，如蒸鱼酱、炸金线鱼干、鲱鱼卷拼盘（视当天食材而定，请咨询服务员）。</li>
</ul>
<p>本店提供炖菜、汤、凉拌和火锅，配瓦盅米饭——人均约 100,000–200,000 越南盾。</p>
<p><em>注：陶模小米饼和鱼饼粗米粉汤是藩切街头小吃，本店菜单中没有。</em></p>
"""),
"ru": dict(
    title="Что попробовать в Фантьете: местные блюда, которые стоит съесть",
    h1="Что поесть в Фантьете? Блюда, которые стоит попробовать",
    desc="Гастрогид по Фантьету: хого «лау тха», салат из рыбы май, бань кан, суп с рыбными котлетками, морепродукты… и где пообедать по-домашнему в центре города.",
    alt="Хрустящий жареный помфрет с зелёным манго и свежей зеленью",
    body="""
<p>Фантьет – это не только пляжи и песчаные дюны. Местная кухня держится на <strong>рыбе, морепродуктах и рыбном соусе</strong>. Вот что стоит попробовать в этом приморском городе.</p>
<h2>1. «Лау тха»</h2>
<p>Хого, который «заворачивают и заливают»: рыба, свинина, омлет соломкой, зелёное манго, зелень и рисовая бумага. Подробнее: <a href="{b}lau-tha-phan-thiet/">Что такое «лау тха»?</a></p>
<h2>2. «Гои ка май» (салат из рыбы май)</h2>
<p>Слегка замаринованная рыба май с обжаренной рисовой мукой и зеленью, в рисовой бумаге с арахисовым соусом. Подробнее: <a href="{b}goi-ca-mai-phan-thiet/">Салат из рыбы май</a>.</p>
<h2>3. Бань кан (bánh căn)</h2>
<p>Маленькие рисовые лепёшки, испечённые в глиняных формочках, с рыбным соусом. Обычно продаются утром и ранним вечером.</p>
<h2>4. Бань кань ча ка (bánh canh chả cá)</h2>
<p>Толстая упругая лапша в сладковатом рыбном бульоне с жареными рыбными котлетками – классический завтрак Фантьета.</p>
<h2>5. Морепродукты и сушёная рыба</h2>
<p>Кальмары, креветки, помфрет, сушёная рыба… в Фантьете их легко найти – поесть на месте или купить в подарок.</p>
<h2>Хотите домашнюю еду с блюдами Фантьета?</h2>
<p>Для семейного вьетнамского обеда с местным колоритом <strong>Cơm Nhà Phan Thiết</strong> (F45 Tôn Thất Tùng, Фу Тхюи) предлагает:</p>
<ul>
  <li>{n_lau} – {lau_from}</li>
  <li>{n_goi} – {goi_price}</li>
  <li>{n_cachim} – {cachim_price}</li>
  <li>Блюда дня: паровой суфле из ферментированной рыбы, жареная сушёная рыба донг, ассорти роллов из сельди (в зависимости от продуктов дня – уточняйте у персонала).</li>
</ul>
<p>У нас тушёные блюда, супы, салаты и хого с рисом в горшочке – около 100 000–200 000 донгов на человека.</p>
<p><em>Примечание: бань кан и бань кань ча ка – уличная еда Фантьета, в нашем меню их нет.</em></p>
"""),
"ja": dict(
    title="ファンティエットで何を食べる？ぜひ試したい名物料理",
    h1="ファンティエットで何を食べる？おすすめの名物料理",
    desc="旅行者向けファンティエット・グルメガイド：ラウター鍋、カーマイの和え物、バインカン、魚のさつま揚げ入り麺、海鮮…と、町なかで家庭料理が食べられるお店。",
    alt="カリッと揚げたマナガツオ、青マンゴーと香草添え",
    body="""
<p>ファンティエットは海と砂丘だけではありません。この町の食は<strong>魚、海鮮、ヌックマム（魚醤）</strong>とともにあります。海辺の町を訪れたらぜひ試したい料理をご紹介します。</p>
<h2>1. ラウター（Lẩu thả）</h2>
<p>魚、豚肉、錦糸卵、青マンゴー、香草、ライスペーパーを「巻いてスープをかける」鍋。詳しくは<a href="{b}lau-tha-phan-thiet/">ラウターとは？</a></p>
<h2>2. ゴイ・カーマイ（カーマイの和え物）</h2>
<p>軽くしめたカーマイを炒り米粉と香草で和え、ライスペーパーで巻いてピーナッツだれで。詳しくは<a href="{b}goi-ca-mai-phan-thiet/">ファンティエットのゴイ・カーマイ</a>。</p>
<h2>3. バインカン（Bánh căn）</h2>
<p>素焼きの型で焼く小さな米粉の焼き菓子風料理。ヌックマムや魚のたれで食べます。朝と夕方に売られていることが多いです。</p>
<h2>4. バインカイン・チャーカー（Bánh canh chả cá）</h2>
<p>もちもちの太麺に、甘みのある魚のスープと揚げた魚のさつま揚げ。ファンティエットの定番朝ごはんです。</p>
<h2>5. 海鮮と干物</h2>
<p>イカ、エビ、マナガツオ、干物…ファンティエットでは手軽に手に入り、その場で食べてもお土産にしても。</p>
<h2>ファンティエットの味で家庭料理を食べるなら</h2>
<p>地元の味が楽しめるベトナムの家庭料理なら、<strong>Cơm Nhà Phan Thiết</strong>（F45 Tôn Thất Tùng, フートゥイ）で次の料理をどうぞ。</p>
<ul>
  <li>{n_lau} – {lau_from}</li>
  <li>{n_goi} – {goi_price}</li>
  <li>{n_cachim} – {cachim_price}</li>
  <li>本日のおすすめ：発酵魚の蒸し物、干しイトヨリの揚げ物、ニシンのロール盛り合わせなど（仕入れにより変わります。スタッフにお尋ねください）。</li>
</ul>
<p>煮物、スープ、和え物、鍋を土鍋ご飯とともに――お一人様約100,000〜200,000ドンです。</p>
<p><em>注：バインカンとバインカイン・チャーカーはファンティエットの屋台料理で、当店のメニューにはありません。</em></p>
"""),
"ko": dict(
    title="판티엣에서 뭐 먹지? 꼭 먹어볼 명물 요리",
    h1="판티엣에서 뭐 먹지? 꼭 먹어볼 명물 요리",
    desc="여행자를 위한 판티엣 맛집 가이드: 러우타 전골, 까마이 생선회 무침, 반깐, 어묵 쌀국수, 해산물… 그리고 시내에서 베트남 가정식을 먹을 수 있는 곳.",
    alt="그린망고와 허브를 곁들인 바삭한 병어 튀김",
    body="""
<p>판티엣은 바다와 모래언덕만 있는 곳이 아닙니다. 이곳의 음식은 <strong>생선, 해산물, 느억맘(생선 소스)</strong>과 떼려야 뗄 수 없습니다. 바닷가 도시 판티엣에서 꼭 먹어볼 요리를 소개합니다.</p>
<h2>1. 러우타(Lẩu thả)</h2>
<p>생선, 돼지고기, 달걀지단, 그린망고, 허브, 라이스페이퍼를 ‘싸서 국물을 붓는’ 전골. 더 보기: <a href="{b}lau-tha-phan-thiet/">판티엣 러우타란?</a></p>
<h2>2. 고이 까마이(까마이 생선회 무침)</h2>
<p>살짝 절인 까마이를 볶은 쌀가루와 허브로 버무려 라이스페이퍼에 싸서 땅콩 소스에 찍어 먹습니다. 더 보기: <a href="{b}goi-ca-mai-phan-thiet/">판티엣 고이 까마이</a>.</p>
<h2>3. 반깐(Bánh căn)</h2>
<p>토기 틀에 구운 작은 쌀가루 전으로, 느억맘이나 생선 소스에 찍어 먹습니다. 주로 아침과 초저녁에 팝니다.</p>
<h2>4. 반깐 짜까(Bánh canh chả cá)</h2>
<p>쫄깃한 굵은 면에 달큰한 생선 육수와 튀긴 어묵을 올린 요리 – 판티엣 사람들의 대표 아침 식사입니다.</p>
<h2>5. 해산물과 건어물</h2>
<p>오징어, 새우, 병어, 건어물… 판티엣에서 쉽게 구할 수 있어 바로 먹거나 선물로 사 가기 좋습니다.</p>
<h2>판티엣 요리로 가정식을 먹고 싶다면?</h2>
<p>현지 맛이 담긴 베트남 가정식을 원하신다면 <strong>Cơm Nhà Phan Thiết</strong>(F45 Tôn Thất Tùng, 푸투이)에서 다음 요리를 드실 수 있습니다.</p>
<ul>
  <li>{n_lau} – {lau_from}</li>
  <li>{n_goi} – {goi_price}</li>
  <li>{n_cachim} – {cachim_price}</li>
  <li>오늘의 특선: 발효 생선 찜, 말린 실꼬리돔 튀김, 청어 쌈 플래터 등(그날 재료에 따라 다르니 직원에게 문의해 주세요).</li>
</ul>
<p>조림, 국, 무침, 전골을 뚝배기 밥과 함께 – 1인 약 100,000~200,000동입니다.</p>
<p><em>참고: 반깐과 반깐 짜까는 판티엣 길거리 음식으로, 저희 메뉴에는 없습니다.</em></p>
"""),
}),

dict(slug="com-gia-dinh-phan-thiet", date="2026-12-01", img="suon-ram", T={
"vi": dict(
    title="Cơm gia đình ở Phan Thiết: gợi ý thực đơn cho 2, 4 người",
    h1="Cơm gia đình Phan Thiết – gợi ý gọi món cho 2 và 4 người",
    desc="Gợi ý gọi món cơm gia đình tại Cơm Nhà Phan Thiết: thực đơn mẫu cho 2 người và 4 người kèm giá, món mặn, canh, rau ăn với cơm thố.",
    alt="Sườn non ram mặn tỏi ớt – món mặn ăn với cơm",
    body="""
<p>Đi du lịch nhiều ngày, nhiều người lại thèm một bữa <strong>cơm nhà</strong>: có món mặn, có canh, có rau, ăn với cơm nóng. Đó cũng là tinh thần của <strong>Cơm Nhà Phan Thiết</strong> – món ăn gia đình kiểu Việt, dùng chung cho cả bàn, ăn kèm cơm thố.</p>
<h2>Gọi món thế nào cho đủ?</h2>
<p>Một bữa cơm gia đình thường có đủ 4 phần: <strong>món mặn</strong> (kho, ram, chiên), <strong>canh</strong>, <strong>rau</strong> và có thể thêm <strong>gỏi</strong> làm khai vị. Mỗi món đều là phần dùng chung cho cả bàn.</p>
<h2>Gợi ý cho 2 người</h2>
{set2}
<h2>Gợi ý cho 4 người</h2>
{set4}
<p>Giá trên chưa gồm thức uống. Bạn có thể đổi bất kỳ món nào theo khẩu vị – xem <a href="{home}#menu">thực đơn đầy đủ</a>. Món theo ngày thay đổi tùy nguyên liệu, nhân viên sẽ tư vấn khi bạn gọi món.</p>
<h2>Đi nhóm đông?</h2>
<p>Với nhóm từ 4–6 người trở lên, một nồi <a href="{b}lau-tha-phan-thiet/">lẩu thả Phan Thiết</a> cỡ vừa hoặc lớn kết hợp vài món mặn là lựa chọn được nhiều gia đình ưa thích. Nên gọi điện đặt bàn trước vào cuối tuần.</p>
"""),
"en": dict(
    title="Family-style meals in Phan Thiet: what to order for 2 or 4",
    h1="Family-style dining in Phan Thiet – what to order for 2 and 4 people",
    desc="What to order for a family-style meal at Cơm Nhà Phan Thiết: sample menus for 2 and 4 people with prices – braised dishes, soup, greens and pot rice.",
    alt="Caramelised pork ribs with garlic and chilli – a classic dish to eat with rice",
    body="""
<p>After a few days of travelling, many people start craving a <strong>home-cooked meal</strong>: a savoury main, a soup, some greens and hot rice. That is the spirit of <strong>Cơm Nhà Phan Thiết</strong> (“Phan Thiet home cooking”) – Vietnamese family-style dishes, shared by the whole table and served with pot-cooked rice.</p>
<h2>How to order a balanced meal</h2>
<p>A Vietnamese family meal usually has four parts: a <strong>savoury main</strong> (braised, caramelised or fried), a <strong>soup</strong>, <strong>greens</strong>, and optionally a <strong>salad</strong> as a starter. Every dish is meant to be shared.</p>
<h2>Suggested order for 2 people</h2>
{set2}
<h2>Suggested order for 4 people</h2>
{set4}
<p>Prices exclude drinks. Feel free to swap any dish to suit your taste – see the <a href="{home}#menu">full menu</a>. Daily specials change with the market; our staff will be happy to advise when you order.</p>
<h2>Coming as a big group?</h2>
<p>For groups of 4–6 or more, a medium or large <a href="{b}lau-tha-phan-thiet/">Phan Thiet lẩu thả hotpot</a> plus a few mains is a popular choice. We recommend calling ahead to book at weekends.</p>
"""),
"zh": dict(
    title="藩切越南家常饭：2 人、4 人点菜推荐",
    h1="藩切家常饭——2 人和 4 人点菜推荐",
    desc="Cơm Nhà Phan Thiết 家常饭点菜建议：2 人和 4 人参考菜单及价格，炖菜、汤、青菜配瓦盅米饭。",
    alt="蒜香辣味焦糖排骨——下饭的经典家常菜",
    body="""
<p>出门旅行几天后，很多人都会想念一顿<strong>家常饭</strong>：有荤菜、有汤、有青菜，配上热腾腾的米饭。这正是 <strong>Cơm Nhà Phan Thiết</strong>（意为“藩切家常饭”）的理念——越南家常菜，全桌共享，配瓦盅米饭。</p>
<h2>怎么点才均衡？</h2>
<p>一顿越南家常饭通常包括四部分：<strong>荤菜</strong>（炖、焦糖烧、炸）、<strong>汤</strong>、<strong>青菜</strong>，还可以加一道<strong>凉拌</strong>作开胃菜。每道菜都是全桌共享的份量。</p>
<h2>2 人推荐</h2>
{set2}
<h2>4 人推荐</h2>
{set4}
<p>以上价格不含饮料。可按口味替换任何一道菜——请查看<a href="{home}#menu">完整菜单</a>。每日特色菜视当天食材而定，点菜时服务员会为您推荐。</p>
<h2>人多聚餐？</h2>
<p>4–6 人以上的团体，点一锅中份或大份<a href="{b}lau-tha-phan-thiet/">藩切撒料火锅</a>再加几道荤菜，是很受欢迎的选择。周末建议提前打电话订座。</p>
"""),
"ru": dict(
    title="Семейный обед в Фантьете: что заказать на 2 и 4 человек",
    h1="Семейный обед в Фантьете – что заказать на 2 и 4 человек",
    desc="Идеи для семейного обеда в Cơm Nhà Phan Thiết: примерные заказы на 2 и 4 человек с ценами – тушёные блюда, суп и овощи с рисом в горшочке.",
    alt="Карамелизированные свиные рёбрышки с чесноком и чили – классика к рису",
    body="""
<p>После нескольких дней в поездке многим хочется <strong>домашней еды</strong>: основное блюдо, суп, овощи и горячий рис. Именно в этом идея <strong>Cơm Nhà Phan Thiết</strong> («Домашняя еда Фантьета») – вьетнамские семейные блюда, которые ставят на общий стол и едят с рисом в горшочке.</p>
<h2>Как заказать сбалансированно</h2>
<p>Вьетнамский семейный обед обычно состоит из четырёх частей: <strong>основное блюдо</strong> (тушёное, карамелизированное или жареное), <strong>суп</strong>, <strong>овощи</strong> и, по желанию, <strong>салат</strong> на закуску. Все блюда рассчитаны на общий стол.</p>
<h2>Пример заказа на 2 человек</h2>
{set2}
<h2>Пример заказа на 4 человек</h2>
{set4}
<p>Цены указаны без напитков. Любое блюдо можно заменить по вкусу – смотрите <a href="{home}#menu">полное меню</a>. Блюда дня зависят от продуктов, персонал с радостью подскажет при заказе.</p>
<h2>Большая компания?</h2>
<p>Для компании от 4–6 человек популярный выбор – средний или большой <a href="{b}lau-tha-phan-thiet/">хого «лау тха»</a> и несколько основных блюд. В выходные рекомендуем бронировать заранее по телефону.</p>
"""),
"ja": dict(
    title="ファンティエットでベトナム家庭料理：2人・4人の注文例",
    h1="ファンティエットの家庭料理――2人・4人のおすすめ注文例",
    desc="Cơm Nhà Phan Thiết での家庭料理の頼み方：2人・4人の注文例と価格。煮物、スープ、野菜を土鍋ご飯とともに。",
    alt="スペアリブのにんにく唐辛子甘辛焼き――ご飯がすすむ定番料理",
    body="""
<p>旅が数日続くと、<strong>家庭のごはん</strong>が恋しくなるものです。おかず、スープ、野菜、そして炊きたてのご飯。それが <strong>Cơm Nhà Phan Thiết</strong>（「ファンティエットの家ごはん」）のコンセプトです。ベトナムの家庭料理をテーブルみんなで取り分け、土鍋ご飯とともに楽しみます。</p>
<h2>バランスよく頼むには</h2>
<p>ベトナムの家庭の食卓は、ふつう4つで構成されます。<strong>メインのおかず</strong>（煮物・甘辛焼き・揚げ物）、<strong>スープ</strong>、<strong>野菜</strong>、お好みで前菜の<strong>和え物</strong>。どの料理もみんなで取り分ける量です。</p>
<h2>2人の注文例</h2>
{set2}
<h2>4人の注文例</h2>
{set4}
<p>価格はドリンク別です。お好みでどの料理にも替えられます――<a href="{home}#menu">メニュー一覧</a>をご覧ください。本日のおすすめは仕入れにより変わります。ご注文の際にスタッフがご案内します。</p>
<h2>大人数なら</h2>
<p>4〜6人以上なら、<a href="{b}lau-tha-phan-thiet/">ファンティエットのラウター鍋</a>の中または大サイズに、おかずを数品合わせるのが人気です。週末はお電話でのご予約をおすすめします。</p>
"""),
"ko": dict(
    title="판티엣 베트남 가정식: 2인·4인 주문 추천",
    h1="판티엣 가정식 – 2인과 4인 주문 추천",
    desc="Cơm Nhà Phan Thiết 가정식 주문 팁: 2인·4인 추천 메뉴와 가격 – 조림, 국, 채소 요리를 뚝배기 밥과 함께.",
    alt="마늘 고추 돼지갈비 조림 – 밥과 잘 어울리는 대표 반찬",
    body="""
<p>여행이 며칠째 이어지면 <strong>집밥</strong>이 그리워지곤 합니다. 메인 반찬, 국, 채소, 그리고 따끈한 밥. 그것이 바로 <strong>Cơm Nhà Phan Thiết</strong>(‘판티엣 집밥’)의 콘셉트입니다. 베트남 가정식을 온 테이블이 함께 나눠 먹고, 뚝배기 밥과 곁들여 드립니다.</p>
<h2>균형 있게 주문하려면</h2>
<p>베트남 가정식 한 상은 보통 네 가지로 구성됩니다. <strong>메인 반찬</strong>(조림·졸임·튀김), <strong>국</strong>, <strong>채소</strong>, 그리고 원하면 전채로 <strong>무침</strong>. 모든 요리는 함께 나눠 먹는 양입니다.</p>
<h2>2인 추천</h2>
{set2}
<h2>4인 추천</h2>
{set4}
<p>가격은 음료 별도입니다. 취향에 따라 어떤 요리든 바꾸실 수 있습니다 – <a href="{home}#menu">전체 메뉴</a>를 확인하세요. 오늘의 특선은 재료에 따라 달라지며, 주문 시 직원이 안내해 드립니다.</p>
<h2>단체로 오신다면</h2>
<p>4~6인 이상이라면 <a href="{b}lau-tha-phan-thiet/">판티엣 러우타 전골</a> 중·대 사이즈에 반찬 몇 가지를 곁들이는 것이 인기입니다. 주말에는 전화로 미리 예약하시길 권합니다.</p>
"""),
}),
]

SET2 = ["Sườn non ram mặn tỏi ớt", "Canh bí đỏ nấu tôm đất", "Rau muống xào tỏi chảo nóng"]
SET4 = ["Gỏi cá mai Phan Thiết cuốn bánh tráng", "Thịt ba chỉ kho nước dừa trứng vịt",
        "Cá nục kho thơm ớt xiêm", "Canh chua cá bớp lá me non", "Bông bí xào tỏi"]


# Nút chia sẻ cuối bài (không dùng script bên ngoài): (nhãn, Chia sẻ, Sao chép link, Đã sao chép)
SHARE_TXT = {
    "vi": ("Chia sẻ bài viết", "Chia sẻ", "Sao chép link", "Đã sao chép"),
    "en": ("Share this article", "Share", "Copy link", "Copied"),
    "zh": ("分享文章", "分享", "复制链接", "已复制"),
    "ru": ("Поделиться статьёй", "Поделиться", "Копировать ссылку", "Скопировано"),
    "ja": ("この記事をシェア", "シェア", "リンクをコピー", "コピーしました"),
    "ko": ("이 글 공유하기", "공유", "링크 복사", "복사됨"),
}
SHARE_ICON = {
    "share": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18 16a3 3 0 0 0-2.4 1.2l-6.7-3.4a3 3 0 0 0 0-1.6l6.7-3.4A3 3 0 1 0 15 7l-6.7 3.4a3 3 0 1 0 0 3.2L15 17a3 3 0 1 0 3-1z"/></svg>',
    "fb": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H8v4h2v8h4v-8h3l1-4h-4V8z"/></svg>',
    "link": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.6 13.4a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1.5 1.5 1.4 1.4 1.5-1.5a2 2 0 1 1 2.9 2.9l-3 3a2 2 0 0 1-2.9 0zm2.8-2.8a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1.5-1.5-1.4-1.4-1.5 1.5a2 2 0 1 1-2.9-2.9l3-3a2 2 0 0 1 2.9 0z"/></svg>',
}


def share_bar(e, lang, url, title):
    from urllib.parse import quote
    lab, sh, cp, done = SHARE_TXT[lang]
    return (f'<div class="share" data-url="{e(url)}" data-title="{e(title)}"><span class="sl">{e(lab)}</span>'
            f'<button type="button" class="sh-native" hidden>{SHARE_ICON["share"]}<span>{e(sh)}</span></button>'
            f'<a class="sh-fb" href="https://www.facebook.com/sharer/sharer.php?u={quote(url, safe="")}" target="_blank" rel="noopener">{SHARE_ICON["fb"]}<span>Facebook</span></a>'
            f'<button type="button" class="sh-copy" data-done="{e(done)}">{SHARE_ICON["link"]}<span>{e(cp)}</span></button></div>')



# ---------------------------------------------------------------- combo / ưu đãi (mục riêng /combo/, không nằm trong blog)
CUI = {
    "vi": dict(crumb="Combo & ưu đãi", h="Combo & ưu đãi", lead="Các combo và chương trình ưu đãi đang có tại Cơm Nhà Phan Thiết.",
               title="Combo & ưu đãi", desc="Combo và ưu đãi tại Cơm Nhà Phan Thiết, F45 Tôn Thất Tùng, Phú Thủy, Phan Thiết."),
    "en": dict(crumb="Combos & offers", h="Combos & offers", lead="Current combos and special offers at Cơm Nhà Phan Thiết.",
               title="Combos & offers", desc="Combos and special offers at Cơm Nhà Phan Thiết, Phu Thuy, Phan Thiet."),
    "zh": dict(crumb="套餐与优惠", h="套餐与优惠", lead="Cơm Nhà Phan Thiết 当前的套餐与优惠活动。",
               title="套餐与优惠", desc="藩切 Cơm Nhà Phan Thiết 的套餐与优惠活动。"),
    "ru": dict(crumb="Сеты и предложения", h="Сеты и предложения", lead="Актуальные сеты и спецпредложения Cơm Nhà Phan Thiết.",
               title="Сеты и предложения", desc="Сеты и спецпредложения ресторана Cơm Nhà Phan Thiết в Фантьете."),
    "ja": dict(crumb="コンボ・特典", h="コンボ・特典", lead="Cơm Nhà Phan Thiếtの現在のコンボと特典。",
               title="コンボ・特典", desc="ファンティエットのCơm Nhà Phan Thiếtのコンボと特典。"),
    "ko": dict(crumb="콤보 & 특가", h="콤보 & 특가", lead="Cơm Nhà Phan Thiết의 현재 콤보와 특가 행사.",
               title="콤보 & 특가", desc="판티엣 Cơm Nhà Phan Thiết의 콤보와 특가 행사."),
}

COMBOS = [
dict(slug="tat-nien-than-tinh", date="2026-12-10", img="tat-nien-cover", full="tat-nien", T={
"vi": dict(
    title='Tất niên thân tình – tiệc công ty tại Cơm Nhà Phan Thiết',
    h1='Tất niên thân tình – tiệc công ty, vị tình thân',
    desc='Tiệc tất niên công ty tại Cơm Nhà Phan Thiết: không gian ấm cúng, thực đơn tiệc 5 món từ 200.000đ/khách, áp dụng từ 10 khách, tặng set up bàn tiệc.',
    alt='Poster Tất niên thân tình Cơm Nhà Phan Thiết: thực đơn tiệc 5 món từ 200.000đ/khách, áp dụng từ 10 khách',
    body="""
<p>Sau một năm cùng nhau nỗ lực, điều đáng quý không chỉ là những thành quả đạt được, mà còn là những người đồng nghiệp đã luôn sát cánh bên nhau.</p>
<p>Khác với những buổi tiệc tất niên tại các sảnh tiệc náo nhiệt, Cơm Nhà Phan Thiết mang đến một không gian ấm cúng, mộc mạc với sắc xanh dịu mắt, ánh đèn vàng và những món ăn đậm đà hương vị “nhà”.</p>
<p>Ở đây, khoảng cách giữa sếp và nhân viên, giữa các phòng ban dường như được thu hẹp. Mọi người cùng quây quần bên bàn tiệc, sẻ chia câu chuyện, trao nhau tiếng cười và vun đắp tinh thần đồng đội.</p>
<div class="trio"><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-2.webp" aria-label="Bàn tiệc tất niên được set up trang trí"><img src="/img/tat-nien-2-sm.webp" alt="Bàn tiệc tất niên được set up trang trí" width="480" height="480" loading="lazy"></button><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-3.webp" aria-label="Bàn tiệc dài trong không gian xanh, ánh đèn vàng"><img src="/img/tat-nien-3-sm.webp" alt="Bàn tiệc dài trong không gian xanh, ánh đèn vàng" width="480" height="480" loading="lazy"></button><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-4.webp" aria-label="Bàn tiệc với lẩu và các món ăn"><img src="/img/tat-nien-4-sm.webp" alt="Bàn tiệc với lẩu và các món ăn" width="480" height="480" loading="lazy"></button></div>
<p>Hãy để bữa tiệc cuối năm không chỉ là dịp tổng kết, mà còn là khoảnh khắc để đồng nghiệp thêm hiểu nhau, tập thể thêm gắn kết.</p>
<h2>Ưu đãi tiệc tất niên</h2>
<ul><li>✨ Thực đơn tiệc 5 món từ <strong>200.000đ/khách</strong>, áp dụng từ 10 khách</li><li>🎁 Tặng set up bàn tiệc</li></ul>
<h2>Đặt tiệc</h2>
<p>Gọi hotline <a href="tel:0866461221">0866 461 221</a> hoặc nhắn Zalo để được tư vấn thực đơn và giữ bàn cho công ty bạn.</p>
""",
),
"en": dict(
    title='Year-end company party at Cơm Nhà Phan Thiết',
    h1='A warm year-end party – company dinner, family flavours',
    desc='Year-end company parties at Cơm Nhà Phan Thiết: a cosy space, 5-course party menu from 200,000 VND per guest for groups of 10+, free table set-up.',
    alt='Cơm Nhà Phan Thiết year-end party poster: 5-course menu from 200,000 VND per guest, groups of 10 or more',
    body="""
<p>After a year of working hard together, what matters is not only what you achieved, but the colleagues who stood by each other all the way.</p>
<p>Unlike year-end parties in noisy banquet halls, Cơm Nhà Phan Thiết offers a cosy, rustic space with soft green walls, warm yellow lights and dishes full of home-cooked flavour.</p>
<p>Here the distance between bosses and staff, and between departments, seems to shrink. Everyone gathers around the table, sharing stories and laughter and building team spirit.</p>
<div class="trio"><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-2.webp" aria-label="Decorated year-end party table set-up"><img src="/img/tat-nien-2-sm.webp" alt="Decorated year-end party table set-up" width="480" height="480" loading="lazy"></button><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-3.webp" aria-label="Long party table in the green room under warm lights"><img src="/img/tat-nien-3-sm.webp" alt="Long party table in the green room under warm lights" width="480" height="480" loading="lazy"></button><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-4.webp" aria-label="Party table with hotpot and dishes"><img src="/img/tat-nien-4-sm.webp" alt="Party table with hotpot and dishes" width="480" height="480" loading="lazy"></button></div>
<p>Let your year-end dinner be more than a wrap-up – make it a moment for colleagues to understand each other better and for the team to grow closer.</p>
<h2>Year-end party offer</h2>
<ul><li>✨ 5-course party menu from <strong>200,000 VND per guest</strong>, for groups of 10 or more</li><li>🎁 Free party table set-up</li></ul>
<h2>Book your party</h2>
<p>Call our hotline <a href="tel:0866461221">0866 461 221</a> or message us on Zalo for menu advice and to reserve tables for your company.</p>
""",
),
"zh": dict(
    title='Cơm Nhà Phan Thiết 公司年终聚餐',
    h1='温情年终宴——公司聚餐，家的味道',
    desc='在 Cơm Nhà Phan Thiết 办公司年终聚餐：温馨的空间，5 道菜宴席菜单每位 200,000 越南盾起，10 人起订，免费布置宴席餐桌。',
    alt='Cơm Nhà Phan Thiết 年终宴海报：5 道菜宴席菜单每位 200,000 越南盾起，10 人起订',
    body="""
<p>一起努力了一整年，值得珍惜的不只是取得的成果，还有一路并肩同行的同事们。</p>
<p>不同于热闹喧嚣的宴会厅，Cơm Nhà Phan Thiết 提供一个温馨、质朴的空间：柔和的绿色墙面、暖黄的灯光，以及充满“家”的味道的菜肴。</p>
<p>在这里，上司与员工之间、各部门之间的距离仿佛被拉近了。大家围坐在宴席旁，分享故事、交换笑声，凝聚团队精神。</p>
<div class="trio"><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-2.webp" aria-label="布置好的年终宴餐桌"><img src="/img/tat-nien-2-sm.webp" alt="布置好的年终宴餐桌" width="480" height="480" loading="lazy"></button><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-3.webp" aria-label="绿色空间与暖黄灯光下的长桌宴席"><img src="/img/tat-nien-3-sm.webp" alt="绿色空间与暖黄灯光下的长桌宴席" width="480" height="480" loading="lazy"></button><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-4.webp" aria-label="摆满火锅和菜肴的宴席餐桌"><img src="/img/tat-nien-4-sm.webp" alt="摆满火锅和菜肴的宴席餐桌" width="480" height="480" loading="lazy"></button></div>
<p>让年终聚餐不只是一次总结，更是让同事们彼此更了解、团队更团结的时刻。</p>
<h2>年终宴优惠</h2>
<ul><li>✨ 5 道菜宴席菜单，每位 <strong>200,000 越南盾</strong>起，10 人起订</li><li>🎁 免费布置宴席餐桌</li></ul>
<h2>预订宴席</h2>
<p>请致电热线 <a href="tel:0866461221">0866 461 221</a> 或通过 Zalo 联系我们，我们会为您推荐菜单并为贵公司预留座位。</p>
""",
),
"ru": dict(
    title='Новогодний корпоратив в Cơm Nhà Phan Thiết',
    h1='Тёплый корпоратив в конце года – по-домашнему',
    desc='Корпоратив в конце года в Cơm Nhà Phan Thiết: уютный зал, банкетное меню из 5 блюд от 200 000 VND с гостя для групп от 10 человек, сервировка стола в подарок.',
    alt='Постер корпоратива Cơm Nhà Phan Thiết: меню из 5 блюд от 200 000 VND с гостя, от 10 гостей',
    body="""
<p>После года совместной работы ценны не только достигнутые результаты, но и коллеги, которые всё это время были рядом.</p>
<p>В отличие от шумных банкетных залов, Cơm Nhà Phan Thiết предлагает уютное, простое пространство: спокойные зелёные стены, тёплый жёлтый свет и блюда с настоящим домашним вкусом.</p>
<p>Здесь расстояние между руководителями и сотрудниками, между отделами словно сокращается. Все собираются за одним столом, делятся историями и смехом и укрепляют командный дух.</p>
<div class="trio"><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-2.webp" aria-label="Оформленный стол для корпоратива"><img src="/img/tat-nien-2-sm.webp" alt="Оформленный стол для корпоратива" width="480" height="480" loading="lazy"></button><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-3.webp" aria-label="Длинный банкетный стол в зелёном зале при тёплом свете"><img src="/img/tat-nien-3-sm.webp" alt="Длинный банкетный стол в зелёном зале при тёплом свете" width="480" height="480" loading="lazy"></button><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-4.webp" aria-label="Стол с хого и блюдами"><img src="/img/tat-nien-4-sm.webp" alt="Стол с хого и блюдами" width="480" height="480" loading="lazy"></button></div>
<p>Пусть ужин в конце года будет не просто подведением итогов, а моментом, когда коллеги лучше узнают друг друга, а команда становится сплочённее.</p>
<h2>Предложение на корпоратив</h2>
<ul><li>✨ Банкетное меню из 5 блюд от <strong>200 000 VND с гостя</strong>, для групп от 10 человек</li><li>🎁 Сервировка и оформление стола в подарок</li></ul>
<h2>Забронировать</h2>
<p>Позвоните по номеру <a href="tel:0866461221">0866 461 221</a> или напишите в Zalo – мы поможем с меню и забронируем столы для вашей компании.</p>
""",
),
"ja": dict(
    title='Cơm Nhà Phan Thiếtで会社の忘年会',
    h1='心温まる忘年会 ― 会社の宴、家庭の味',
    desc='Cơm Nhà Phan Thiếtで会社の忘年会：温かな空間、5品の宴会メニューはお一人様200,000ドンから、10名様以上、テーブルセッティング無料。',
    alt='Cơm Nhà Phan Thiết 忘年会ポスター：5品の宴会メニューはお一人様200,000ドンから、10名様以上',
    body="""
<p>一年間ともに頑張ってきた中で、大切なのは成果だけでなく、いつもそばで支え合ってきた仲間たちです。</p>
<p>にぎやかな宴会場での忘年会とは違い、Cơm Nhà Phan Thiếtでは、やさしい緑の壁、温かな黄色の灯り、そして「家」の味がしっかり感じられる料理とともに、温かく素朴なひとときをお届けします。</p>
<p>ここでは、上司と部下、部署と部署の距離がぐっと縮まります。みんなでテーブルを囲み、話をして笑い合い、チームの絆を深めましょう。</p>
<div class="trio"><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-2.webp" aria-label="飾り付けをした忘年会のテーブル"><img src="/img/tat-nien-2-sm.webp" alt="飾り付けをした忘年会のテーブル" width="480" height="480" loading="lazy"></button><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-3.webp" aria-label="緑の空間と温かな灯りの長テーブル"><img src="/img/tat-nien-3-sm.webp" alt="緑の空間と温かな灯りの長テーブル" width="480" height="480" loading="lazy"></button><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-4.webp" aria-label="鍋料理と料理が並ぶ宴会テーブル"><img src="/img/tat-nien-4-sm.webp" alt="鍋料理と料理が並ぶ宴会テーブル" width="480" height="480" loading="lazy"></button></div>
<p>年末の宴を単なる締めくくりではなく、仲間をもっと知り、チームがもっとまとまる時間にしませんか。</p>
<h2>忘年会プラン</h2>
<ul><li>✨ 5品の宴会メニュー、お一人様 <strong>200,000ドン</strong>から（10名様以上）</li><li>🎁 宴会テーブルのセッティング無料</li></ul>
<h2>ご予約</h2>
<p>ホットライン <a href="tel:0866461221">0866 461 221</a> へお電話、またはZaloでご連絡ください。メニューのご相談とお席のご用意をいたします。</p>
""",
),
"ko": dict(
    title='Cơm Nhà Phan Thiết 회사 송년회',
    h1='따뜻한 송년회 – 회사 모임, 집밥의 정',
    desc='Cơm Nhà Phan Thiết에서 회사 송년회: 아늑한 공간, 5코스 연회 메뉴 1인 200,000동부터, 10인 이상, 연회 테이블 세팅 무료.',
    alt='Cơm Nhà Phan Thiết 송년회 포스터: 5코스 연회 메뉴 1인 200,000동부터, 10인 이상',
    body="""
<p>한 해 동안 함께 노력해 온 지금, 소중한 것은 이룬 성과만이 아니라 늘 곁에서 함께해 준 동료들입니다.</p>
<p>시끌벅적한 연회장의 송년회와 달리, Cơm Nhà Phan Thiết는 은은한 초록빛 벽, 따스한 노란 조명, 그리고 ‘집’의 맛이 가득한 요리로 아늑하고 소박한 공간을 선사합니다.</p>
<p>이곳에서는 상사와 직원, 부서와 부서 사이의 거리가 한결 가까워집니다. 모두 한 상에 둘러앉아 이야기와 웃음을 나누며 팀워크를 다져 보세요.</p>
<div class="trio"><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-2.webp" aria-label="장식으로 꾸민 송년회 테이블"><img src="/img/tat-nien-2-sm.webp" alt="장식으로 꾸민 송년회 테이블" width="480" height="480" loading="lazy"></button><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-3.webp" aria-label="초록 공간과 따뜻한 조명 아래의 긴 연회 테이블"><img src="/img/tat-nien-3-sm.webp" alt="초록 공간과 따뜻한 조명 아래의 긴 연회 테이블" width="480" height="480" loading="lazy"></button><button type="button" class="th hzoom" data-nocap data-full="/img/tat-nien-4.webp" aria-label="전골과 요리가 차려진 연회 테이블"><img src="/img/tat-nien-4-sm.webp" alt="전골과 요리가 차려진 연회 테이블" width="480" height="480" loading="lazy"></button></div>
<p>한 해의 마지막 식사가 단순한 결산이 아니라, 동료를 더 이해하고 팀이 더 단단해지는 순간이 되기를.</p>
<h2>송년회 특가</h2>
<ul><li>✨ 5코스 연회 메뉴 1인 <strong>200,000동</strong>부터, 10인 이상</li><li>🎁 연회 테이블 세팅 무료</li></ul>
<h2>연회 예약</h2>
<p>핫라인 <a href="tel:0866461221">0866 461 221</a>로 전화하거나 Zalo로 메시지를 보내 주시면 메뉴 상담과 자리 예약을 도와드립니다.</p>
""",
),
}),
dict(slug="giang-sinh", date="2026-12-08", img="combo-giang-sinh-cover", full="combo-giang-sinh", T={
"vi": dict(
    title='Combo Giáng sinh cho cặp đôi tại Cơm Nhà Phan Thiết',
    h1='Giáng sinh này, hẹn người thương một bữa tối ở Cơm Nhà',
    desc='Combo Giáng sinh cho 2 người: gỏi bắp bò rau càng cua, set nướng sốt gia truyền, mẹt chả cuốn cá trích và 2 phần nước. 359.000đ/combo, áp dụng 10–25/12/2026.',
    alt='Poster Combo Giáng sinh Cơm Nhà Phan Thiết: set 3 món và 2 phần nước, 359.000đ cho 2 khách',
    body="""
<p>Giáng sinh năm nay, bạn đã có kế hoạch gì cùng người thương chưa?</p>
<p>Hãy thử cùng người ấy đến dùng bữa tối tại Cơm Nhà Phan Thiết, trong không gian lãng mạn và yên tĩnh, nơi có vẻ như thời gian đang thật sự dừng lại và chỉ có mỗi hai người.</p>
<h2>Combo đặc biệt dành riêng cho cặp đôi</h2>
<ul><li>Gỏi bắp bò rau càng cua thanh mát</li><li>Set nướng với sốt gia truyền gồm sườn non và hải sản</li><li>Mẹt chả cuốn cá trích</li><li>Và 2 phần nước tự chọn (có thể chọn bia)</li></ul>
<p><strong>Giá chỉ 359.000đ/combo cho 2 khách</strong></p>
<p>Thời gian áp dụng: 10–25/12/2026 · Thời gian phục vụ: 16h–21h</p>
<h2>Đặt combo</h2>
<p>Gọi <a href="tel:0866461221">0866 461 221</a> hoặc nhắn Zalo để giữ bàn cho hai người.</p>
<p>Không cần đi xa, cũng không cần quá tốn kém mới có một Giáng sinh trọn vẹn. Vì sự trọn vẹn ấy, vốn dĩ đã được vun đắp từ tình cảm mà bạn dành riêng cho người ấy 🥰</p>
""",
),
"en": dict(
    title='Christmas combo for couples at Cơm Nhà Phan Thiết',
    h1='This Christmas, take your loved one to dinner at Cơm Nhà',
    desc='Christmas combo for two: beef shank & paddy herb salad, grill set with house-recipe sauce, herring fish-cake rolls and 2 drinks. 359,000 VND per combo, 10–25 Dec 2026.',
    alt='Cơm Nhà Phan Thiết Christmas combo poster: 3-dish set and 2 drinks, 359,000 VND for 2 guests',
    body="""
<p>Do you have plans with your loved one this Christmas?</p>
<p>Why not come for dinner together at Cơm Nhà Phan Thiết – a romantic, quiet space where time seems to stand still and it is just the two of you.</p>
<h2>A special combo just for couples</h2>
<ul><li>Refreshing beef shank & paddy herb salad</li><li>Grill set with our house-recipe sauce: pork ribs and seafood</li><li>Herring fish-cake rolls platter</li><li>Plus 2 drinks of your choice (beer included)</li></ul>
<p><strong>Only 359,000 VND per combo for 2 guests</strong></p>
<p>Available 10–25 Dec 2026 · served 4–9 pm</p>
<h2>Book your combo</h2>
<p>Call <a href="tel:0866461221">0866 461 221</a> or message us on Zalo to reserve a table for two.</p>
<p>You don’t need to go far or spend a lot to have a perfect Christmas. That warmth comes from the love you share with each other 🥰</p>
""",
),
"zh": dict(
    title='Cơm Nhà Phan Thiết 圣诞情侣套餐',
    h1='这个圣诞，约心爱的人来 Cơm Nhà 共进晚餐',
    desc='圣诞双人套餐：牛腱凉拌草菜沙拉、家传酱烧烤拼盘、鲱鱼鱼饼卷拼盘及 2 份饮品。每套 359,000 越南盾，2026 年 12 月 10–25 日供应。',
    alt='Cơm Nhà Phan Thiết 圣诞套餐海报：三道菜和两份饮品，两人 359,000 越南盾',
    body="""
<p>今年圣诞，你和心爱的人有什么计划了吗？</p>
<p>不妨一起来 Cơm Nhà Phan Thiết 吃一顿晚餐吧。在浪漫又安静的空间里，时间仿佛真的停了下来，只剩下你们两个人。</p>
<h2>专为情侣准备的特别套餐</h2>
<ul><li>清爽的牛腱凉拌草菜沙拉</li><li>家传酱烧烤拼盘：猪仔排与海鲜</li><li>鲱鱼鱼饼卷拼盘</li><li>以及任选饮品 2 份（可选啤酒）</li></ul>
<p><strong>每套仅 359,000 越南盾（2 人）</strong></p>
<p>供应日期：2026 年 12 月 10–25 日 · 供应时间：16:00–21:00</p>
<h2>预订套餐</h2>
<p>请致电 <a href="tel:0866461221">0866 461 221</a> 或通过 Zalo 联系我们，为两位预留座位。</p>
<p>不必远行，也不必花费太多，就能拥有一个圆满的圣诞。因为这份圆满，本就来自你对那个人的心意 🥰</p>
""",
),
"ru": dict(
    title='Рождественский сет для пар в Cơm Nhà Phan Thiết',
    h1='Это Рождество – ужин с любимым человеком в Cơm Nhà',
    desc='Рождественский сет на двоих: салат из говяжьей голяшки, гриль-сет с фирменным соусом, рулетики из рыбной котлеты и 2 напитка. 359 000 VND за сет, 10–25.12.2026.',
    alt='Постер рождественского сета Cơm Nhà Phan Thiết: 3 блюда и 2 напитка, 359 000 VND на двоих',
    body="""
<p>Уже решили, как проведёте Рождество с любимым человеком?</p>
<p>Приходите вдвоём на ужин в Cơm Nhà Phan Thiết – в романтичную и тихую атмосферу, где время словно останавливается и есть только вы двое.</p>
<h2>Специальный сет для пар</h2>
<ul><li>Освежающий салат из говяжьей голяшки с травами</li><li>Гриль-сет с фирменным соусом: свиные рёбрышки и морепродукты</li><li>Ассорти рулетиков из рыбной котлеты (сельдь)</li><li>И 2 напитка на выбор (можно пиво)</li></ul>
<p><strong>Всего 359 000 VND за сет на двоих</strong></p>
<p>Период: 10–25.12.2026 · время подачи: 16:00–21:00</p>
<h2>Заказать сет</h2>
<p>Позвоните по номеру <a href="tel:0866461221">0866 461 221</a> или напишите в Zalo, чтобы забронировать столик на двоих.</p>
<p>Чтобы Рождество было по-настоящему тёплым, не нужно ехать далеко или много тратить. Это тепло рождается из чувств, которые вы дарите друг другу 🥰</p>
""",
),
"ja": dict(
    title='Cơm Nhà Phan Thiết カップル向けクリスマスコンボ',
    h1='今年のクリスマスは、大切な人とCơm Nhàでディナーを',
    desc='ふたり向けクリスマスコンボ：牛すね肉とハーブのサラダ、秘伝ソースのグリルセット、ニシンのさつま揚げ巻き、ドリンク2杯。1セット359,000ドン、2026年12月10日〜25日。',
    alt='Cơm Nhà Phan Thiết クリスマスコンボのポスター：3品とドリンク2杯で2名様359,000ドン',
    body="""
<p>今年のクリスマス、大切な人との予定はもう決まりましたか？</p>
<p>ふたりでCơm Nhà Phan Thiếtのディナーはいかがでしょう。ロマンチックで静かな空間で、まるで時間が止まり、ふたりだけになったように感じられます。</p>
<h2>カップルのための特別コンボ</h2>
<ul><li>さっぱりとした牛すね肉とハーブのサラダ</li><li>秘伝ソースのグリルセット：スペアリブとシーフード</li><li>ニシンのさつま揚げ巻き盛り合わせ</li><li>お好きなドリンク2杯（ビールも可）</li></ul>
<p><strong>2名様で1セット 359,000ドン</strong></p>
<p>期間：2026年12月10日〜25日・提供時間：16:00〜21:00</p>
<h2>コンボのご予約</h2>
<p><a href="tel:0866461221">0866 461 221</a> へお電話、またはZaloでご連絡いただければ、おふたりのお席をご用意します。</p>
<p>遠くへ出かけなくても、お金をかけなくても、満ち足りたクリスマスは過ごせます。その温かさは、あなたが相手に注ぐ想いから生まれるのですから 🥰</p>
""",
),
"ko": dict(
    title='Cơm Nhà Phan Thiết 커플 크리스마스 콤보',
    h1='이번 크리스마스, 사랑하는 사람과 Cơm Nhà에서 저녁을',
    desc='2인 크리스마스 콤보: 소 정강이살 허브 샐러드, 비법 소스 그릴 세트, 청어 어묵 롤 모둠, 음료 2잔. 콤보당 359,000동, 2026년 12월 10–25일.',
    alt='Cơm Nhà Phan Thiết 크리스마스 콤보 포스터: 요리 3가지와 음료 2잔, 2인 359,000동',
    body="""
<p>올해 크리스마스, 사랑하는 사람과 계획은 세우셨나요?</p>
<p>함께 Cơm Nhà Phan Thiết에서 저녁을 즐겨 보세요. 로맨틱하고 조용한 공간에서 마치 시간이 멈추고 두 사람만 남은 듯한 기분이 듭니다.</p>
<h2>커플을 위한 특별 콤보</h2>
<ul><li>산뜻한 소 정강이살 허브 샐러드</li><li>비법 소스 그릴 세트: 돼지갈비와 해산물</li><li>청어 어묵 롤 모둠</li><li>그리고 음료 2잔 선택 (맥주 가능)</li></ul>
<p><strong>2인 콤보 단 359,000동</strong></p>
<p>기간: 2026년 12월 10–25일 · 제공 시간: 16:00–21:00</p>
<h2>콤보 예약</h2>
<p><a href="tel:0866461221">0866 461 221</a>로 전화하거나 Zalo로 메시지를 보내 2인 자리를 예약하세요.</p>
<p>멀리 가지 않아도, 많이 쓰지 않아도 충분히 따뜻한 크리스마스를 보낼 수 있어요. 그 따뜻함은 서로에게 건네는 마음에서 시작되니까요 🥰</p>
""",
),
}),
]


def combo_path(lang, slug=""):
    return ("/combo/" if lang == "vi" else f"/{lang}/combo/") + (f"{slug}/" if slug else "")


def blog_path(lang, slug=""):
    return ("/blog/" if lang == "vi" else f"/{lang}/blog/") + (f"{slug}/" if slug else "")


def _menu_lookup(g):
    d = {}
    for cid, emo, cnames, items in g["MENU"]:
        for it in items:
            d[it[0]] = it
    return d


def _set_table(g, lang, menu, names, total_label):
    price = g["price"]; e = g["e"]; i = g["LANGS"].index(lang)
    rows, total = [], 0
    for n in names:
        it = menu[n]; p = it[6]; total += p
        sub = "" if lang == "vi" else f'<small>{e(it[0])}</small>'
        rows.append(f"<tr><td>{e(it[i])}{sub}</td><td>{price(p, lang)}</td></tr>")
    return (f'<table class="pset"><tbody>{"".join(rows)}</tbody>'
            f'<tfoot><tr><td>{e(total_label)}</td><td>{price(total, lang)}</td></tr></tfoot></table>')


def _fill(g, lang, body):
    price = g["price"]; e = g["e"]; i = g["LANGS"].index(lang)
    m = _menu_lookup(g)
    lau, goi, cachim = m["Lẩu thả Phan Thiết phiên bản gia đình"], m["Gỏi cá mai Phan Thiết cuốn bánh tráng"], m["Cá chim biển chiên mắm xoài"]
    sizes = g["UI"][lang]["sizes"]
    lau_prices = "<ul>" + "".join(f"<li>{e(sizes[k])}: <strong>{price(v, lang)}</strong></li>" for k, v in enumerate(lau[6])) + "</ul>"
    nm = lambda it: e(it[i]) if lang == "vi" else f"{e(it[i])} ({e(it[0])})"
    return body.format(
        b=blog_path(lang), home=g["home_path"](lang),
        n_lau=nm(lau), n_goi=nm(goi), n_cachim=nm(cachim),
        lau_prices=lau_prices,
        lau_from=g["UI"][lang]["from_tpl"].format(p=price(lau[6][0], lang)),
        goi_price=price(goi[6], lang), cachim_price=price(cachim[6], lang),
        set2=_set_table(g, lang, m, SET2, BUI[lang]["total"]),
        set4=_set_table(g, lang, m, SET4, BUI[lang]["total"]),
    )


def _date(lang, d):
    y, mo, dd = (int(x) for x in d.split("-"))
    return {"vi": f"{dd}/{mo}/{y}", "en": f"{dd}/{mo}/{y}", "ru": f"{dd:02d}.{mo:02d}.{y}",
            "zh": f"{y}年{mo}月{dd}日", "ja": f"{y}年{mo}月{dd}日", "ko": f"{y}년 {mo}월 {dd}일"}[lang]


def _page(g, lang, *, title, desc, canonical, path_fn, og_type, img, ld, main, extra_head=""):
    e = g["e"]; SITE = g["SITE"]; LANGS = g["LANGS"]; HL = g["HTML_LANG"]; u = BUI[lang]; t = g["UI"][lang]
    head_font, body_font, head_fam, body_fam = g["FONTS"][lang]
    fonts = f"https://fonts.googleapis.com/css2?family={head_font}&family={body_font}&display=swap"
    if lang == "vi":
        fonts += "&subset=vietnamese"
    alternates = "\n".join(f'<link rel="alternate" hreflang="{HL[l]}" href="{SITE}{path_fn(l)}">' for l in LANGS)
    alternates += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}{path_fn("vi")}">'
    items = "".join(
        f'<a href="{path_fn(l)}" hreflang="{HL[l]}" lang="{HL[l]}" class="lang{" on" if l == lang else ""}"'
        f' data-lang="{l}" title="{g["LANG_LABEL"][l]}">{g["LANG_LABEL"][l]}</a>' for l in LANGS)
    robots = '<meta name="robots" content="noindex">\n' if PREVIEW else ""
    home = g["home_path"](lang)
    return f"""<!DOCTYPE html>
<html lang="{HL[lang]}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#8e1b1b">
{robots}<link rel="canonical" href="{canonical}">
{alternates}
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{img}">
<meta property="og:url" content="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Cơm Nhà Phan Thiết">
<meta property="og:locale" content="{g["OG_LOCALE"][lang]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="/img/icon-192.png">
<link rel="icon" type="image/png" sizes="96x96" href="/img/icon-96.png">
<link rel="apple-touch-icon" href="/img/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts}" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="{fonts}"></noscript>
<link rel="stylesheet" href="/assets/site.css">
<style>:root{{--fh:{head_fam},Georgia,serif;--fb:{body_fam},system-ui,sans-serif}}</style>
{extra_head}<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body data-lang="{lang}" class="policy-page blog-page">
<div class="topbar">{g["XMAS_LIGHTS"]}<div class="wrap tb">
  <a class="brand{g["XMAS_CLS"]}" href="{home}" aria-label="Cơm Nhà Phan Thiết">{g["logo_img"](lang)}</a>
  <div class="tbr">{g["lang_menu"](lang, items)}</div>
</div></div>
{main}
<footer><div class="wrap">
  <img class="flogo" src="/img/logo-stack.png" alt="Cơm Nhà Phan Thiết" width="180" height="128" loading="lazy">
  <p class="ftag">{e(t["tagline"])}</p>
  <p>{e(g["ADDRESS"])} · <a href="tel:{g["TEL"]}">{g["TEL_TXT"]}</a></p>
  <p><a href="{home}">{e(u["home"])}</a> · <a href="{home}#menu">{e(u["menu"])}</a> · <a href="{blog_path(lang)}">{e(u["blog"])}</a> · <a href="{combo_path(lang)}">{e(CUI[lang]["crumb"])}</a></p>
</div></footer>
<nav class="bar">
  <a class="b-call" href="tel:{g["TEL"]}">{g["ICON"]["phone"]}<span>{e(t["bar"][0])}</span></a>
  <a class="b-dir" href="{g["MAPS"]}" target="_blank" rel="noopener">{g["ICON"]["pin"]}<span>{e(t["bar"][1])}</span></a>
  <a class="b-zalo" href="{g["ZALO"]}">{g["ICON"]["chat"]}<span>{e(t["bar"][2])}</span></a>
  <a class="b-wa" href="{g["WHATSAPP"]}">{g["ICON"]["wa"]}<span>{e(t["bar"][3])}</span></a>
</nav>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def _write(root, path, content):
    d = os.path.join(root, path.strip("/").replace("/", os.sep))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def build_blog(g):
    """Ghi blog cho mọi ngôn ngữ; trả về danh sách nhóm (path_fn) để đưa vào sitemap."""
    e = g["e"]; SITE = g["SITE"]; ROOT = g["ROOT"]; ICON = g["ICON"]
    org = {"@type": "Organization", "name": "Cơm Nhà Phan Thiết", "url": SITE + "/",
           "logo": SITE + "/img/icon-512.png"}
    groups = [lambda l: blog_path(l)]

    for lang in g["LANGS"]:
        u = BUI[lang]; t = g["UI"][lang]; home = g["home_path"](lang); HLl = g["HTML_LANG"][lang]
        cta = (f'<div class="cta"><p><strong>Cơm Nhà Phan Thiết</strong><br>{e(g["ADDRESS"])}<br>{e(t["hours"])}</p>'
               f'<div class="acts">'
               f'<a class="btn primary" href="tel:{g["TEL"]}">{ICON["phone"]}<span>{e(t["call"])}<small>{g["TEL_TXT"]}</small></span></a>'
               f'<a class="btn ghost" href="{g["MAPS"]}" target="_blank" rel="noopener">{ICON["pin"]}<span>{e(t["dir"])}</span></a>'
               f'<a class="btn ghost" href="{home}#menu">{ICON["menu"]}<span>{e(t["see_menu"])}</span></a></div></div>')

        for p in POSTS:
            T = p["T"][lang]
            url = SITE + blog_path(lang, p["slug"])
            img = f"{SITE}/img/{p['img']}.webp"
            others = "".join(f'<li><a href="{blog_path(lang, q["slug"])}">{e(q["T"][lang]["title"])}</a></li>'
                             for q in POSTS if q is not p)
            ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": T["title"],
                   "description": T["desc"], "image": [img], "datePublished": p["date"], "dateModified": p["date"],
                   "author": org, "publisher": org, "mainEntityOfPage": url, "inLanguage": HLl},
                  {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                      {"@type": "ListItem", "position": 1, "name": u["home"], "item": SITE + home},
                      {"@type": "ListItem", "position": 2, "name": u["blog"], "item": SITE + blog_path(lang)},
                      {"@type": "ListItem", "position": 3, "name": T["title"], "item": url}]}]
            hero = (f'<figure class="hero"><button type="button" class="th hzoom" data-nocap data-full="/img/{p["full"]}.webp" aria-label="{e(T["alt"])}"><img src="/img/{p["img"]}.webp" alt="{e(T["alt"])}" width="900" height="680"></button></figure>' if p.get("full") else f'<figure class="hero"><img src="/img/{p["img"]}.webp" alt="{e(T["alt"])}" width="900" height="680"></figure>')
            main = (f'<main class="wrap policy post"><nav class="crumbs"><a href="{home}">{e(u["home"])}</a> › '
                    f'<a href="{blog_path(lang)}">{e(u["blog"])}</a></nav>'
                    f'<article><h1>{e(T["h1"])}</h1><p class="upd">Cơm Nhà Phan Thiết · {_date(lang, p["date"])}</p>'
                    f'{hero}'
                    f'{_fill(g, lang, T["body"])}{share_bar(e, lang, url, T["title"])}</article>{cta}'
                    f'<aside class="more"><h2>{e(u["more"])}</h2><ul>{others}</ul></aside></main>')
            slug = p["slug"]
            _write(ROOT, blog_path(lang, slug), _page(
                g, lang, title=T["title"] + (" | Cơm Nhà Phan Thiết" if len(T["title"]) <= 45 else ""), desc=T["desc"], canonical=url,
                path_fn=lambda l, s=slug: blog_path(l, s), og_type="article", img=img, ld=ld, main=main,
                extra_head=f'<meta property="article:published_time" content="{p["date"]}">\n'))

        cards = "".join(
            f'<a class="feat" href="{blog_path(lang, p["slug"])}"><div class="ph"><img src="/img/{p["img"]}.webp"'
            f' alt="{e(p["T"][lang]["alt"])}" loading="lazy" width="900" height="680"></div><div class="fb">'
            f'<strong>{e(p["T"][lang]["title"])}</strong> <span class="sec">{e(p["T"][lang]["desc"])}</span></div></a>'
            for p in POSTS)
        ld = {"@context": "https://schema.org", "@type": "Blog", "name": u["list_title"] + " – Cơm Nhà Phan Thiết",
              "url": SITE + blog_path(lang), "publisher": org, "inLanguage": HLl,
              "blogPost": [{"@type": "BlogPosting", "headline": p["T"][lang]["title"],
                            "url": SITE + blog_path(lang, p["slug"]), "datePublished": p["date"]} for p in POSTS]}
        main = (f'<main class="wrap bloglist"><nav class="crumbs"><a href="{home}">{e(u["home"])}</a> › {e(u["blog"])}</nav>'
                f'<h1>{e(u["list_h"])}</h1><p class="lead">{e(u["list_lead"])}</p>'
                f'<div class="fgrid blogs">{cards}</div></main>')
        _write(ROOT, blog_path(lang), _page(
            g, lang, title=u["list_title"] + " | Cơm Nhà Phan Thiết", desc=u["list_desc"],
            canonical=SITE + blog_path(lang), path_fn=lambda l: blog_path(l), og_type="website",
            img=SITE + "/img/og.jpg", ld=ld, main=main))

        # ---- combo pages
        cu = CUI[lang]
        for p in COMBOS:
            T = p["T"][lang]; url = SITE + combo_path(lang, p["slug"]); img = f"{SITE}/img/{p['img']}.webp"
            ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": T["title"], "description": T["desc"],
                   "image": [img], "url": url, "inLanguage": HLl, "publisher": org},
                  {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                      {"@type": "ListItem", "position": 1, "name": u["home"], "item": SITE + home},
                      {"@type": "ListItem", "position": 2, "name": cu["crumb"], "item": SITE + combo_path(lang)},
                      {"@type": "ListItem", "position": 3, "name": T["title"], "item": url}]}]
            hero = (f'<figure class="hero"><button type="button" class="th hzoom" data-nocap data-full="/img/{p["full"]}.webp" aria-label="{e(T["alt"])}">'
                    f'<img src="/img/{p["img"]}.webp" alt="{e(T["alt"])}" width="900" height="680"></button></figure>')
            main = (f'<main class="wrap policy post"><nav class="crumbs"><a href="{home}">{e(u["home"])}</a> › '
                    f'<a href="{combo_path(lang)}">{e(cu["crumb"])}</a></nav>'
                    f'<article><h1>{e(T["h1"])}</h1><p class="upd">Cơm Nhà Phan Thiết · {_date(lang, p["date"])}</p>{hero}'
                    f'{_fill(g, lang, T["body"])}{share_bar(e, lang, url, T["title"])}</article>{cta}</main>')
            _write(ROOT, combo_path(lang, p["slug"]), _page(
                g, lang, title=T["title"] + (" | Cơm Nhà Phan Thiết" if len(T["title"]) <= 45 else ""), desc=T["desc"], canonical=url,
                path_fn=lambda l, s=p["slug"]: combo_path(l, s), og_type="website", img=img, ld=ld, main=main))
        cards = "".join(
            f'<a class="feat" href="{combo_path(lang, p["slug"])}"><div class="ph"><img src="/img/{p["img"]}.webp"'
            f' alt="{e(p["T"][lang]["alt"])}" loading="lazy" width="900" height="680"></div><div class="fb">'
            f'<strong>{e(p["T"][lang]["title"])}</strong> <span class="sec">{e(p["T"][lang]["desc"])}</span></div></a>'
            for p in COMBOS)
        main = (f'<main class="wrap bloglist"><nav class="crumbs"><a href="{home}">{e(u["home"])}</a> › {e(cu["crumb"])}</nav>'
                f'<h1>{e(cu["h"])}</h1><p class="lead">{e(cu["lead"])}</p><div class="fgrid blogs">{cards}</div></main>')
        _write(ROOT, combo_path(lang), _page(
            g, lang, title=cu["title"] + " | Cơm Nhà Phan Thiết", desc=cu["desc"], canonical=SITE + combo_path(lang),
            path_fn=lambda l: combo_path(l), og_type="website", img=SITE + "/img/og.jpg",
            ld={"@context": "https://schema.org", "@type": "CollectionPage", "name": cu["title"], "url": SITE + combo_path(lang)},
            main=main))
        # trang cũ /blog/combo-giang-sinh/ (đã lỡ chia sẻ) -> chuyển sang trang mới
        new = combo_path(lang, "giang-sinh")
        _write(ROOT, blog_path(lang, "combo-giang-sinh"),
               f'<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="robots" content="noindex">'
               f'<link rel="canonical" href="{SITE}{new}"><meta http-equiv="refresh" content="0; url={new}">'
               f'<title>Cơm Nhà Phan Thiết</title></head><body><a href="{new}">{SITE}{new}</a></body></html>')

    for p in POSTS:
        groups.append(lambda l, s=p["slug"]: blog_path(l, s))
    groups.append(lambda l: combo_path(l))
    for p in COMBOS:
        groups.append(lambda l, s=p["slug"]: combo_path(l, s))
    print("ok blog", len(POSTS), "x", len(g["LANGS"]), "(PREVIEW - noindex)" if PREVIEW else "")
    return [] if PREVIEW else groups
