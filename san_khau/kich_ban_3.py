"""Chuyện sử mở rộng, đợt 2 (tiếp): TT-61 → TT-100. TT-72 → TT-93 là chuyện hai phần (phần 1 dừng ở chỗ căng nhất)."""
import kich_ban_2 as B
from kich_ban_2 import C, W, E, BAI, K
BAI[8][17] = "Bài 17. Cuộc kháng chiến chống thực dân Pháp xâm lược từ năm 1858 đến năm 1884"
BAI[8][19] = "Bài 19. Phong trào yêu nước chống Pháp ở Việt Nam từ đầu thế kỉ XX đến năm 1917"; BAI[6][1] = "Bài 1. Lịch sử và cuộc sống"
B.GIONG2.update({"Nhà khoa học": ("Hải Đăng", 1.1, 0), "Ngài tài trợ": ("Minh Đức", 1.08, 0), "Ca-tơ": ("Adam", 1.06, 0), "Mặt đất": ("Minh Triết", 1.1, 0), "Tên trộm": ("Đức Trí", 1.1, 0), "Chỉ huy": ("Xuân Vĩnh", 1.08, 0), "Anh Bạch": ("Quốc Tuấn", 1.08, 0), "Vua Duy Tân": ("Hải Đăng", 1.06, 1.5), "Khâm sứ Pháp": ("Adam", 1.06, 0),
  "Quan chức": ("Minh Triết", 1.1, 0), "Bác sĩ Xnâu": ("Hải Đăng", 1.08, 0), "Con trai bà": ("Đức Trí", 1.08, 0), "Trọng Thuỷ": ("Hải Đăng", 1.06, 0), "Mỵ Châu": ("Đoan Trang", 1.06, .5), "Rùa Vàng": ("Thiện Minh", 1.02, -2), "Pháo thủ": ("Quốc Tuấn", 1.12, 0), "Thương nhân": ("Đức Trí", 1.1, 0),
  "Anh trai": ("Hải Đăng", 1.08, 0), "Bà Triệu": ("Đoan Trang", 1.06, .3), "Chu Văn An": ("Thiện Minh", 1.05, -.5), "Các bô lão": ("Minh Triết", 1.1, -1), "Lính Trần": ("Quốc Tuấn", 1.1, 0), "Chủ tướng": ("Xuân Vĩnh", 1.03, -.5),
  "Người dân": ("Mạnh Dũng", 1.1, 0), "Cụ Trứ": ("Minh Triết", 1.05, -1), "Lính Mỹ": ("Adam", 1.1, 0), "Chiến sĩ": ("Quốc Tuấn", 1.1, 0), "Vua Lý Thái Tổ": ("Minh Đức", 1.05, -.5), "Người lính cứu hoả": ("Adam", 1.12, 0), "Lính Ba Lan": ("Hải Đăng", 1.1, 0), "Lính Đức": ("Adam", 1.1, 0),
  "Nữ phi công": ("Đoan Trang", 1.1, .5), "Kĩ sư": ("Hải Đăng", 1.08, 0), "Phi hành gia": ("Adam", 1.08, 0), "Thiếu tá": ("Đức Trí", 1.1, 0), "Bảo vệ": ("Đức Trí", 1.1, 0), "Người thợ": ("Minh Đức", 1.1, 0), "Bà bán bánh": ("Kim Thanh", 1.1, 0)})

C(61, "Cô gái khiến quân Ngô run sợ", "The Girl the Wu Army Feared", 6, 16, [W + "Bà_Triệu"], "hung", ["con_trung_dem"], "BẮT HỔ THÌ DỄ|GẶP CÔ NÀY MỚI KHÓ", [
 ["kc", "Múa giáo bắt hổ thì… {truot}*dễ*. | Đối mặt cô gái này mới {boom}*khó*!", "Hunting a tiger with a spear? Easy. Facing this girl? That's hard!"],
 ["kc", "| Quân Ngô truyền tai nhau câu ấy, để nói về… {ding}*Bà Triệu*, | mới ngoài hai mươi tuổi.", "So the Wu soldiers whispered about Lady Trieu, barely past twenty."],
 ["Anh trai", "| Em ơi, *lấy chồng* đi cho yên thân!", "Sister, just get married and live in peace!"],
 ["Bà Triệu", "| Em chỉ muốn {gio}*cưỡi cơn gió mạnh*, | đạp luồng *sóng dữ*, | chém *cá kình* ở biển Đông!", "I want to ride the strong wind, tread the wild waves and slay the whales of the Eastern Sea!"],
 ["kc", "| Năm 248, bà phất cờ khởi nghĩa ở Thanh Hoá. | Tương truyền bà mặc *áo giáp vàng*, cưỡi {voi}*voi trắng một ngà*.", "In 248 she raised her flag in Thanh Hoa. Legend gives her golden armour and a one-tusked white elephant."],
 ["kc", "| Các thành của giặc {phao}*lần lượt vỡ*. | Vua Ngô hoảng quá, phải điều thêm *tám nghìn quân*!", "One citadel after another fell. The alarmed Wu king had to send eight thousand more men!"],
 ["kc", "| Cuộc khởi nghĩa rồi cũng tắt. | Nhưng câu nói ấy thì {reo}*sống mãi*.", "The uprising was put down. But her words live on."],
 ["kc", "| Ước mơ to nhất của bạn là gì? Dám nói không?", "What is your biggest dream? Dare to say it?"]])

C(62, "Thầy giáo xin chém bảy ông quan", "The Teacher Who Asked for Seven Heads", 7, 13, [W + "Chu_Văn_An", W + "Thất_trảm_sớ"], "hung", [], "THẦY GIÁO XIN|CHÉM 7 ÔNG QUAN", [
 ["kc", "Một thầy giáo tới gặp vua, | xin {boom}*chém bảy ông quan*! | Chuyện gì vậy?", "A teacher goes to the king and asks him to behead seven officials! What's going on?"],
 ["kc", "| Thầy là {ding}*Chu Văn An*, người từng dạy thái tử thời Trần.", "He was Chu Van An, once tutor to a Tran crown prince."],
 ["kc", "| Bấy giờ, vua Trần Dụ Tông mải mê *ăn chơi*. | Bảy ông quan nịnh thần tha hồ {xu}*vơ vét*.", "King Tran Du Tong was busy feasting, while seven flattering officials lined their pockets."],
 ["Chu Văn An", "| Xin bệ hạ *chém bảy kẻ ấy*, cho dân đỡ khổ!", "Your Majesty, behead those seven and ease the people's misery!"],
 ["kc", "| Cả triều đình *nín thở*. | Vua cầm lá sớ… | rồi {truot}*lờ đi*.", "The whole court held its breath. The king took the letter… and ignored it."],
 ["kc", "| Không ồn ào, thầy {lap}*trả mũ áo*, | về núi Chí Linh dạy học, sống giữa rừng thông.", "Quietly, he handed back his hat and robe and went to teach among the pines of Chi Linh."],
 ["kc", "| Người đời gọi đó là *Thất trảm sớ*. | Bản gốc đã mất, nhưng ai cũng nhớ: có một người thầy {ding}*dám nói thẳng*.", "People call it the Seven-Heads Petition. The original is lost, but everyone remembers a teacher who dared speak the truth."],
 ["kc", "| Là bạn, bạn có dám viết lá sớ ấy không?", "Would you have dared to write it?"]])

C(63, "Hai chữ trên cánh tay", "Two Words on Every Arm", 7, 14, [W + "Chiến_tranh_Nguyên_Mông_–_Đại_Việt_lần_2", W + "Hội_nghị_Diên_Hồng"], "hung", [], "CẢ ĐỘI QUÂN|RỦ NHAU XĂM TAY!", [
 ["kc", "Cả một đội quân rủ nhau… {truot}*xăm tay*! | Mà ai cũng xăm đúng *hai chữ*.", "A whole army getting tattoos! And every man chose the same two words."],
 ["kc", "| Đầu năm 1285, quân Nguyên kéo tới, đông hơn {trong}*năm mươi vạn*. | Thượng hoàng Trần Thánh Tông mời các cụ già khắp nước về *điện Diên Hồng*, hỏi: hoà, hay đánh?", "Early 1285: the Yuan came, over half a million strong. The retired king Tran Thanh Tong invited elders to Dien Hong Hall. Peace or war?"],
 ["Các bô lão", "| {boom}*Đánh!* *Đánh!* *Đánh!*", "Fight! Fight! Fight!"],
 ["kc", "| Còn lính thì lấy kim, lấy mực, | {coc}*châm* lên cánh tay hai chữ: {ding}*Sát Thát*. | Nghĩa là: diệt giặc Mông Cổ!", "The soldiers took needles and ink and pricked two words into their arms: 'Sat That'. Destroy the Mongols!"],
 ["Lính Trần", "| Đau tí thôi! Nhìn vào là *hết sợ*!", "It only stings! One look and the fear is gone!"],
 ["kc", "| Giặc thấy hai chữ ấy thì {bich}*tức điên*. | Nhưng chỉ vài tháng sau, chính chúng phải {reo}*tháo chạy*!", "The sight drove the enemy mad. But within months they were the ones running!"],
 ["kc", "| Trước kì thi, nếu được viết *hai chữ* lên tay, bạn viết gì?", "Before an exam, which two words would you write on your hand?"]])

C(64, "Con voi khóc bên bờ sông", "The Elephant That Wept", 7, 14, [W + "Trần_Hưng_Đạo", W + "Sông_Hóa"], "nho", ["song"], "CON VOI KHÓC|BÊN BỜ SÔNG", [
 ["kc", "Một con voi *sa lầy*. | Cả đoàn quân không kéo nổi. | Và con voi… {giot}*chảy nước mắt*.", "An elephant sinks in the mud. A whole army can't pull it out. And the elephant… weeps."],
 ["kc", "| Tương truyền, năm 1288, trên đường ra trận {trong}*Bạch Đằng*, | voi của *Trần Hưng Đạo* lún xuống bùn sông Hoá.", "Legend says that in 1288, on the way to Bach Dang, Tran Hung Dao's elephant sank in the mud of the Hoa river."],
 ["kc", "| Nước triều thì {gio}*đang lên*. | Kéo, đẩy, chèn gỗ… | đều *vô ích*. | Đành phải đi tiếp.", "The tide was rising. They pulled, pushed, wedged logs… all in vain. They had to march on."],
 ["kc", "| Vị chủ tướng rút gươm, {dao}*chỉ xuống dòng sông* mà thề:", "The commander drew his sword, pointed at the river and swore:"],
 ["Chủ tướng", "| Trận này không thắng giặc, ta *không về* bến sông này nữa!", "If we do not win this battle, I shall never return to this river!"],
 ["kc", "| Quân sĩ gạt nước mắt, đi thẳng. | Ít ngày sau, {um}*Bạch Đằng* đại thắng!", "The men wiped their tears and marched. Days later: a great victory at Bach Dang!"],
 ["kc", "| Bến sông ấy nay vẫn mang tên {lap}*bến Tượng*. | Tượng nghĩa là voi.", "That landing is still called Ben Tuong today. 'Tuong' means elephant."],
 ["kc", "| Con vật nào từng làm bạn thương nhất?", "Which animal has touched your heart the most?"]], "Chuyện voi sa lầy là truyền thuyết ở vùng A Sào.")

C(65, "Ông vua cầm cọ vẽ", "The King Who Picked Up a Brush", 8, 18, [W + "Hàm_Nghi", "https://tuoitre.vn/co-mot-hoa-si-da-tung-lam-vua-20210804090159767.htm", "https://nhandan.vn/chuyen-ve-tranh-cua-ong-vua-hoa-si-post843477.html"], "nho", ["con_trung_dem"], "ÔNG VUA|THÀNH HOẠ SĨ?", [
 ["kc", "Hoạ sĩ này | từng là… {ding}*vua nước Việt*!", "This painter was once… king of Vietnam!"],
 ["kc", "| Vua {trong}*Hàm Nghi* lên ngôi lúc mới mười ba tuổi. | Năm sau, ông rời kinh thành, ra chiếu *Cần Vương*, kêu gọi cả nước chống Pháp.", "King Ham Nghi took the throne at thirteen. A year later he left the capital and called the country to resist the French."],
 ["kc", "| Ba năm *ăn rừng ngủ núi*. | Rồi một kẻ {da}*phản bội* dẫn giặc tới.", "Three years living in the forest. Then a traitor led the enemy to him."],
 ["Sĩ quan Pháp", "| Có phải ngài là vua Hàm Nghi?", "Are you King Ham Nghi?"],
 ["kc", "| Vua {truot}*không thèm đáp*. | Họ đày ông sang {um}*An-giê-ri*, tận châu Phi. | Năm ấy, ông chưa đầy mười tám.", "He would not answer. They exiled him to Algeria, in Africa. He was not yet eighteen."],
 ["kc", "| Ở đó ông học vẽ, học *nặn tượng*, | có cả thầy là {chuong}*Rô-đanh* lừng danh nước Pháp.", "There he learned to paint and to sculpt, even with the famous Rodin."],
 ["kc", "| Nhưng ông vẫn *búi tóc*, mặc áo dài Việt. | Tranh ông hay có một cái cây {lap}*đứng một mình* trong chiều tà.", "Yet he kept his hair in a bun and wore Vietnamese robes. His paintings often show a lone tree at dusk."],
 ["kc", "| Nếu phải xa quê thật lâu, bạn mang theo thứ gì?", "If you had to leave home for years, what would you take?"]])

C(66, "Hùm thiêng Yên Thế", "The Tiger of Yen The", 8, 18, [W + "Hoàng_Hoa_Thám", W + "Khởi_nghĩa_Yên_Thế"], "hung", ["con_trung_dem"], "GẦN 30 NĂM|KHÔNG DẸP NỔI!", [
 ["kc", "Gần *ba mươi năm*, | cả đội quân hiện đại của Pháp | không {boom}*dẹp nổi* một vùng đồi ở… Yên Thế!", "For nearly thirty years a modern French army could not subdue one hilly corner called… Yen The!"],
 ["kc", "| Vùng đất ấy nay thuộc tỉnh *Bắc Ninh*. | Thủ lĩnh ở đây được gọi là “hùm thiêng”: {trong}*Đề Thám*!", "It is now part of Bac Ninh province. The rebels were led by the man they called the Sacred Tiger: De Tham!"],
 ["Sĩ quan Pháp", "| Rõ ràng vừa thấy ở đây… {truot}*biến đâu mất* rồi?", "They were right here… where did they go?"],
 ["kc", "| Nghĩa quân đắp đồn giữa *rừng rậm*: | tường đất dày, hào sâu, | {xoet}*lối thoát bí mật* tứ phía.", "The rebels built forts deep in the jungle: thick earth walls, deep ditches, secret ways out on every side."],
 ["kc", "| Đánh mãi không xong, Pháp đành chịu {ding}*giảng hoà*. | Không phải một, mà… *hai lần*!", "After failing again and again, the French had to make peace. Not once, but twice!"],
 ["kc", "| Hoà rồi, ban ngày nghĩa quân *cày ruộng*, | ban đêm… {dao}*luyện võ*.", "In peacetime the rebels ploughed by day and trained by night."],
 ["kc", "| Mãi tới năm 1913, cuộc khởi nghĩa mới tắt. | Ngày nay, tháng Ba về, hội {reo}*Yên Thế* vẫn đông nghịt.", "Only in 1913 did the uprising end. Today, every March, the Yen The festival is packed."],
 ["kc", "| Quê bạn có vị anh hùng nào? Kể nghe với!", "Which hero comes from your hometown? Tell us!"]])

C(67, "Cụ quan cưỡi bò, đeo mo cau", "The Mandarin Who Rode a Cow", 8, 16, [W + "Nguyễn_Công_Trứ"], "hoi", ["dong_que"], "QUAN VỀ HƯU|CƯỠI BÒ DẠO PHỐ", [
 ["kc", "Quan lớn về hưu, cưỡi… {bo_}*bò*! | Sau đuôi bò còn đeo một cái {bop}*mo cau*!", "A retired high mandarin rides… a cow! And under its tail hangs a palm sheath!"],
 ["Người dân", "| Thưa cụ, đeo mo cau làm gì ạ?", "Sir, what's the palm sheath for?"],
 ["Cụ Trứ", "| Để… *che miệng* thế gian!", "To cover the world's mouth!"],
 ["kc", "| Giai thoại kể thế, về cụ {ding}*Nguyễn Công Trứ*, | người cả đời bị ganh ghét, đồn đại.", "So goes the tale of Nguyen Cong Tru, envied and gossiped about all his life."],
 ["kc", "| Lúc thì làm {trong}*tướng* cầm quân, | lúc bị {bich}*giáng xuống lính thường*. | Cụ vẫn… *cười*.", "One day a general, the next demoted to common soldier. He just kept smiling."],
 ["kc", "| Nhưng việc cụ làm thì không đùa: | dẫn dân ra bãi lầy, {xoet}*lấn biển*, | lập nên đất {reo}*Tiền Hải, Kim Sơn*!", "But his work was no joke: he led people into the marshes, pushed back the sea and founded Tien Hai and Kim Son!"],
 ["kc", "| Bãi bùn năm xưa, | giờ là *ruộng lúa* thẳng cánh cò bay.", "The mudflats of old are now endless rice fields."],
 ["kc", "| Bị nói xấu, bạn cãi lại, hay… đeo mo như cụ?", "When people gossip about you, do you argue… or do as he did?"]], "Chuyện cưỡi bò đeo mo cau là giai thoại.")

C(68, "Thành phố dưới gót giày", "A City Beneath Their Boots", 9, 17, [W + "Địa_đạo_Củ_Chi"], "dat", ["con_trung_dem"], "THÀNH PHỐ|DƯỚI LÒNG ĐẤT!", [
 ["kc", "Ngay dưới chân lính Mỹ | có cả một {ding}*thành phố*! | Mà họ… *không hề biết*.", "Right under the American soldiers' feet lies a whole town! And they have no idea."],
 ["kc", "| Ở {trong}*Củ Chi*, người ta đào hơn hai trăm cây số đường hầm, | chỉ bằng {xoet}*cuốc* và ki xúc đất.", "At Cu Chi, people dug over two hundred kilometres of tunnels with just hoes and baskets."],
 ["kc", "| Ba tầng: tầng trên để đánh, | tầng dưới có {lap}*phòng họp*, trạm xá, bếp, *giếng nước*.", "Three levels: fighting on top, and below, meeting rooms, a clinic, kitchens and wells."],
 ["Lính Mỹ", "| Cửa hầm bé tí thế này… ai *chui lọt*?", "This hole is tiny… who could fit in there?"],
 ["kc", "| Một người Việt nhỏ nhắn thì… {vut}*lọt*! | Còn lỗ thông hơi, họ giấu trong {truot}*ụ mối*.", "A slim Vietnamese could! And the air holes were hidden in termite mounds."],
 ["kc", "| Địch thả {gau}*chó săn*? | Du kích để *xà phòng Mỹ* ở cửa hầm. | Chó ngửi thấy mùi quen, {sai}*quay đi*!", "Tracker dogs? The guerrillas left American soap at the entrances. The dogs smelled something familiar and turned away!"],
 ["kc", "| Ngày nay, ai tới Củ Chi cũng {reo}*được chui thử*.", "Today every visitor to Cu Chi can try crawling through."],
 ["kc", "| Bạn dám sống dưới đất mấy ngày?", "How many days could you live underground?"]])

C(69, "Đôi dép từng là bánh xe", "Sandals That Were Once a Tyre", 9, 15, ["https://nhandan.vn/chinhtri/item/8475602-.html", W + "Dép_lốp"], "dat", ["con_trung_dem"], "ĐÔI DÉP NÀY|TỪNG LÀ BÁNH XE!", [
 ["kc", "Đôi dép này | từng là… {boom}*bánh xe ô tô*!", "These sandals used to be… a car tyre!"],
 ["kc", "| Năm 1947, ở chiến khu Hoà Mỹ, Thừa Thiên, | bộ đội hành quân toàn *đi chân đất*. | Gai đâm, đá cứa…", "In 1947, in the Hoa My war zone, soldiers marched barefoot. Thorns, sharp stones…"],
 ["kc", "| Ông {ding}*Hà Văn Lâu* nhìn đống lốp ô tô cũ, | nảy ra một ý.", "Ha Van Lau looked at a pile of old car tyres and had an idea."],
 ["kc", "| Lốp {cat}*cắt* làm đế, | săm xe làm quai, | xỏ qua *tám cái lỗ*. Xong!", "Cut the tyre for soles, the inner tube for straps, thread them through eight holes. Done!"],
 ["Chiến sĩ", "| Ôi, đi *êm* ru! Mà mãi không hỏng!", "So comfy! And they never wear out!"],
 ["kc", "| Lội bùn? {toe}*Rửa một cái* là sạch. | Tuột quai? {bop}*Rút lại* là đi tiếp.", "Muddy? One rinse. Strap loose? Pull it back and keep walking."],
 ["kc", "| Đôi dép lốp đi suốt {trong}*hai cuộc kháng chiến*. | Giờ đây, nó lại thành… {tay}*món đồ thời trang*!", "Tyre sandals walked through two wars of resistance. And now? They're fashion!"],
 ["kc", "| Bạn dám mang dép lốp tới trường không?", "Would you wear tyre sandals to school?"]])

C(70, "Ông vua dọn cả kinh đô", "The King Who Moved the Capital", 7, 11, [W + "Chiếu_dời_đô", W + "Lý_Thái_Tổ"], "hung", ["song"], "VUA DỌN|CẢ KINH ĐÔ!", [
 ["kc", "Dọn nhà đã mệt. | Ông vua này {boom}*dọn cả kinh đô*!", "Moving house is hard enough. This king moved the whole capital!"],
 ["kc", "| Năm 1010, kinh đô ở {trong}*Hoa Lư*, | bốn bề núi đá. | Giữ thì dễ, nhưng… {truot}*chật quá*!", "In 1010 the capital was Hoa Lu, ringed by rocky hills. Easy to defend, but far too cramped!"],
 ["kc", "| Vua *Lý Công Uẩn* tự tay viết {vach}*Chiếu dời đô*, | chọn thành Đại La:", "King Ly Cong Uan wrote an edict himself, choosing the citadel of Dai La:"],
 ["Vua Lý Thái Tổ", "| Nơi ấy có thế *rồng cuộn hổ ngồi*, đất rộng mà bằng!", "There the land coils like a dragon and sits like a tiger, broad and level!"],
 ["kc", "| Tương truyền, thuyền vua vừa cập bến, | một con {gio}*rồng vàng* bay vút lên trời!", "Legend says that as the royal boat arrived, a golden dragon soared into the sky!"],
 ["kc", "| Vua bèn đặt tên kinh đô mới là {chuong}*Thăng Long*: | rồng bay lên.", "So the king named the new capital Thang Long: the rising dragon."],
 ["kc", "| Hơn một nghìn năm sau, | nơi ấy là {reo}*Hà Nội*, thủ đô của chúng ta!", "Over a thousand years later, it is Hanoi, our capital!"],
 ["kc", "| Được đặt tên cho một thành phố, bạn đặt tên gì?", "If you could name a city, what would you call it?"]])

C(71, "Cơn sóng thần ngọt lịm", "The Great Molasses Flood", 9, 2, [E + "Great_Molasses_Flood"], "nho", ["cho"], "SÓNG THẦN|BẰNG MẬT ĐƯỜNG!", [
 ["kc", "Một cơn *sóng thần* | tràn qua thành phố. | Nhưng nó làm bằng… {um}*mật đường*!", "A tidal wave sweeps through the city. But it's made of… molasses!"],
 ["kc", "| Tháng Một năm 1919, ở *Bô-xtơn*, nước Mỹ. | Một bể chứa hơn {ding}*tám triệu lít* mật | kêu răng rắc rồi… {boom}*nổ tung*!", "Boston, January 1919. A tank holding over eight million litres of molasses creaked… and burst!"],
 ["kc", "| Con sóng nâu sẫm cao mấy mét, | {ram}*nhanh hơn ngựa phi*, cuốn đổ cả nhà cửa.", "The dark brown wave stood metres high, faster than a galloping horse, knocking buildings over."],
 ["Người lính cứu hoả", "| Càng *vùng vẫy* càng dính chặt!", "The more you struggle, the tighter it sticks!"],
 ["kc", "| Hai mươi mốt người *không qua khỏi*. | Cả thành phố dọn hàng tuần liền, | bằng… {toe}*nước biển* và cát.", "Twenty-one people lost their lives. The clean-up took weeks, with sea water and sand."],
 ["kc", "| Vì sao? Bể làm *vội*, thép quá mỏng, rò rỉ mà công ty… {truot}*sơn nâu* để che!", "Why? It was built in a rush, the steel too thin. When it leaked, the company painted it brown to hide it!"],
 ["kc", "| Sau vụ ấy, luật xây dựng *siết chặt* hẳn lên. | Có thứ gì tưởng vô hại mà làm bạn sợ không?", "After that, building laws got much stricter. What harmless thing turned out to scare you?"]])

def P(phan, so, *a, **k): C(so, *a, **k); K.C[f"TT-{so}"]["phan"] = phan

P(1, 72, "Người lính mình đầy lông (phần 1)", "The Furry Soldier (Part 1)", 9, 4, [E + "Wojtek_(bear)"], "hoi", ["con_trung_dem"], "ANH LÍNH NÀY|CÓ GÌ SAI SAI!", [
 ["kc", "Người lính này nặng *hai tạ*, | mình đầy lông, | và là… {boom}*một con gấu*!", "This soldier weighs two hundred kilos, is covered in fur, and is… a bear!"],
 ["kc", "| Năm 1942, ở I-ran, một cậu bé ôm chú gấu con *mồ côi*. | Lính Ba Lan đổi đồ hộp với sô-cô-la, {bop}*đón chú về*.", "Iran, 1942. A boy is holding an orphaned bear cub. Polish soldiers trade tinned food and chocolate for him."],
 ["kc", "| Họ đặt tên chú là {ding}*Vôi-tếch*. | Chú bú sữa bằng chai, ngủ chung lều.", "They named him Wojtek. He drank milk from a bottle and slept in their tent."],
 ["kc", "| Lớn lên, chú mê… {bich}*vật nhau*, | và biết giơ tay {tay}*chào* y như lính thật!", "Growing up, he loved wrestling and even learned to salute!"],
 ["kc", "| Người ta kể, đêm nọ có kẻ trộm lẻn vào trại. | Hắn mở cửa nhà tắm ra thì… {hen}{gau}*gấu*!", "The story goes that one night a thief crept into the camp, opened the bath-house door and… bear!"],
 ["Lính Ba Lan", "| Giỏi lắm! *Thưởng* cho chú chai nước ngọt!", "Well done! A bottle of pop for you!"],
 ["kc", "| Năm 1944, đơn vị lên tàu sang Ý đánh trận. | Từng người lính bước lên. | Rồi tới lượt… *Vôi-tếch*.", "In 1944 the unit boarded a ship for the war in Italy. One by one the soldiers climbed on. Then came… Wojtek."]])

P(2, 73, "Người lính mình đầy lông (phần 2)", "The Furry Soldier (Part 2)", 9, 4, [E + "Wojtek_(bear)"], "hung", ["chien_tran_xa"], "CẤM GẤU|LÊN TÀU!", [
 ["kc", "Con gấu này *không được* ra trận. | Trừ khi nó là… {boom}*lính*!", "This bear may not go to war. Unless he is… a soldier!"],
 ["Lính Ba Lan", "| Báo cáo! Đây là *binh nhì* Vôi-tếch ạ!", "Sir! This is Private Wojtek, sir!"],
 ["kc", "| Họ làm giấy tờ thật: | có tên, có quân hàm, có cả {ding}*số lính*. | Người gác tàu đành… {truot}*cho qua*!", "They made real papers: name, rank, even a service number. The guard had to let him through!"],
 ["kc", "| Rồi tới trận {phao}*Môn-tê Cát-xi-nô*. Đạn bay mù trời. | Thấy đồng đội khuân những thùng đạn nặng, | chú gấu đứng dậy, và… {hen}{trong}*vác giúp*!", "Then came Monte Cassino, shells flying. Seeing his friends lug heavy crates, the bear stood up and… helped carry them!"],
 ["kc", "| Sau trận ấy, chú được lên *hạ sĩ*. | Phù hiệu của đơn vị đổi thành hình {tay}*chú gấu ôm đạn*.", "He was promoted to corporal, and the unit badge became a bear carrying a shell."],
 ["kc", "| Hoà bình, chú sống ở sở thú *Ê-đin-bớc*. | Đồng đội cũ tới thăm, gọi bằng tiếng Ba Lan. | Chú {lap}*giơ tay chào*.", "In peacetime he lived in Edinburgh Zoo. When old comrades called to him in Polish, he waved."],
 ["kc", "| Bạn có muốn một người đồng đội như thế không?", "Would you like a comrade like that?"]])

P(1, 74, "Lỗ nhỏ sau cánh cửa (phần 1)", "The Hole in the Door (Part 1)", 6, 7, [E + "Discovery_of_the_tomb_of_Tutankhamun", E + "Howard_Carter"], "nho", ["hang_dong"], "3 000 NĂM|CHƯA AI NHÌN VÀO", [
 ["kc", "Phía sau cái lỗ nhỏ này | là thứ mà {boom}*hơn ba nghìn năm* | chưa ai nhìn thấy.", "Behind this little hole is something nobody has seen for over three thousand years."],
 ["kc", "| Nhà khảo cổ {ding}*Hao-ớt Ca-tơ* đi tìm lăng một ông vua trẻ: | *Tu-tan-kha-môn*. | Đào suốt mấy năm, {truot}*chẳng thấy gì*.", "Archaeologist Howard Carter was hunting for the tomb of a young king, Tutankhamun. Years of digging, and nothing."],
 ["Ngài tài trợ", "| Tôi chỉ trả tiền thêm *một mùa* nữa thôi!", "I'll pay for one more season, that's all!"],
 ["kc", "| Tháng Mười một năm 1922. Tương truyền, một cậu bé gánh nước | vấp phải… {da}*một bậc đá*.", "November 1922. The story goes that a water boy stumbled on… a stone step."],
 ["kc", "| Họ đào xuống. Mười sáu bậc thang. | Dưới cùng là… {hen}{go}*một cánh cửa*, còn nguyên dấu niêm phong!", "They dug down. Sixteen steps. At the bottom… a door, its seals unbroken!"],
 ["kc", "| Ca-tơ đục một lỗ nhỏ, | đưa {lua}*ngọn nến* vào, rồi ghé mắt nhìn.", "Carter made a small hole, held in a candle and looked."],
 ["Ngài tài trợ", "| Ông có *nhìn thấy gì* không?", "Can you see anything?"]])

P(2, 75, "Lời nguyền của vua Tút (phần 2)", "King Tut's Curse (Part 2)", 6, 7, [E + "Tutankhamun", E + "Curse_of_the_pharaohs"], "hung", ["hang_dong"], "KHO VÀNG|VÀ LỜI NGUYỀN", [
 ["Ca-tơ", "Có! Những thứ… {chuong}*tuyệt vời*!", "Yes! Wonderful things!"],
 ["kc", "| Ngọn nến vừa lọt vào, {lap}*vàng* loé lên khắp nơi. | Hơn {boom}*năm nghìn* món đồ!", "As the candle went in, gold flashed everywhere. More than five thousand objects!"],
 ["kc", "| Xe ngựa, ngai vàng, trò chơi, có cả… {bop}*bánh mì*. | Phải gần mười năm mới dọn xong.", "Chariots, a throne, board games, even… bread. It took nearly ten years to clear."],
 ["kc", "| Trong cùng là chiếc quan tài bằng {ding}*vàng ròng*, nặng hơn *một tạ*.", "Innermost of all was a coffin of solid gold weighing over a hundred kilos."],
 ["kc", "| Nhưng vài tháng sau, người tài trợ *qua đời*. | Báo chí la lên: {truot}*lời nguyền pha-ra-ông*!", "But months later the sponsor died. The papers screamed: the pharaoh's curse!"],
 ["kc", "| Sự thật là… {hen}{sai}*muỗi đốt*, rồi nhiễm trùng. | Còn Ca-tơ, chính người mở lăng, sống thêm {ding}*mười sáu năm*!", "The truth? A mosquito bite that got infected. Carter himself, who opened the tomb, lived sixteen more years!"],
 ["kc", "| Là bạn, bạn có dám ghé mắt vào cái lỗ ấy không?", "Would you have dared to look through that hole?"]])

P(1, 76, "Mẩu nhựa đen trên sàn (phần 1)", "The Black Bit of Plastic (Part 1)", 9, 21, [E + "Apollo_11"], "nho", [], "HẾT NHIÊN LIỆU|TRƯỚC KHI ĐÁP?", [
 ["kc", "Nhiên liệu chỉ còn *chưa đầy một phút*. | Mà họ vẫn {boom}*chưa đáp được* xuống Mặt Trăng!", "Less than a minute of fuel left, and they still haven't landed on the Moon!"],
 ["kc", "| Tháng Bảy năm 1969, tàu {ding}*A-pô-lô 11*. | Máy tính kêu {bip}*báo lỗi* liên tục.", "July 1969, Apollo 11. The computer keeps flashing alarms."],
 ["kc", "| Chỗ định đáp toàn *đá tảng*! | Am-xtơ-rông đành {may}*tự tay lái* đi chỗ khác.", "The landing spot is full of boulders! Armstrong has to fly on by hand."],
 ["Mặt đất", "| Sáu mươi giây… | Ba mươi giây…", "Sixty seconds… Thirty seconds…"],
 ["kc", "| Và… {hen}{bich}*chạm đất*! | Cả thế giới {reo}*vỡ oà*.", "And… touchdown! The whole world erupts."],
 ["kc", "| Họ đi bộ, cắm cờ, nhặt đá, | rồi chui vào khoang, chuẩn bị *về nhà*.", "They walk, plant a flag, collect rocks, then climb back in to go home."],
 ["kc", "| Bỗng một người nhìn xuống sàn. | Ở đó có một mẩu nhựa đen… {truot}*gãy rời*.", "Then one of them looks at the floor. There lies a bit of black plastic… snapped off."]])

P(2, 77, "Cây bút dạ trên Mặt Trăng (phần 2)", "The Pen That Saved the Moon Landing (Part 2)", 9, 21, [E + "Apollo_11"], "hung", [], "KẸT TRÊN|MẶT TRĂNG?!", [
 ["kc", "Hai người suýt {boom}*kẹt lại Mặt Trăng*, | chỉ vì gãy… {truot}*một cái nút*!", "Two men were nearly stranded on the Moon because of… one broken switch!"],
 ["kc", "| Đó là nút để {phong}*nổ máy bay về*. | Cách nhà gần *bốn trăm nghìn* cây số, gọi thợ nào đây?", "It's the switch that fires the engine home. Nearly four hundred thousand kilometres away, who do you call?"],
 ["Phi hành gia", "| Trái Đất nghe rõ không? Chúng tôi… *gãy nút* rồi.", "Earth, do you copy? We've… broken a switch."],
 ["kc", "| Thò ngón tay vào? Có {xet}*điện*! | Dùng đồ kim loại? {sai}*Càng không*!", "Poke a finger in? Live current! Use something metal? Even worse!"],
 ["kc", "| Rồi một người lục túi áo, rút ra… {hen}{chuong}*cây bút dạ*! | Ấn vào lỗ: {tich}*tách*!", "Then one of them reached into his pocket and pulled out… a felt-tip pen! Pushed it in: click!"],
 ["kc", "| Động cơ bùng cháy, | họ {phong}*bay về nhà*!", "The engine roared, and they flew home!"],
 ["kc", "| Trong hộp bút của bạn, thứ gì có thể cứu cả thế giới?", "Which thing in your pencil case could save the world?"]], "Câu nói của phi hành gia là lời kể minh hoạ.")

P(1, 78, "Bức tường trống ở Lu-vrơ (phần 1)", "The Empty Wall (Part 1)", 7, 3, [E + "Vincenzo_Peruggia", E + "Mona_Lisa"], "hoi", ["cho"], "AI TRỘM BỨC TRANH|NỔI TIẾNG NHẤT?", [
 ["kc", "Bức tranh nổi tiếng nhất thế giới… {truot}*biến mất*! | Mà hơn *một ngày* sau mới có người biết.", "The world's most famous painting… gone! And it took over a day for anyone to notice."],
 ["kc", "| Tháng Tám năm 1911, bảo tàng {ding}*Lu-vrơ*, Pa-ri. | Trên tường, chỗ nàng *Mô-na Li-sa* chỉ còn… bốn cái móc.", "August 1911, the Louvre in Paris. Where the Mona Lisa hung there were only four hooks."],
 ["Bảo vệ", "| Chắc người ta mang đi *chụp ảnh* ấy mà!", "They must have taken her to be photographed!"],
 ["kc", "| Không phải! Lục tung cả bảo tàng, | chỉ thấy cái *khung* vứt ở {go}*cầu thang*.", "They hadn't! After searching the whole museum, all they found was the frame, dumped on a staircase."],
 ["kc", "| Danh hoạ {bop}*Pi-cát-xô* cũng bị gọi lên hỏi! | Còn dân Pa-ri thì xếp hàng dài, chỉ để ngắm… {hen}{sai}*bức tường trống*!", "Even Picasso was questioned! And Parisians queued for hours just to look at… an empty wall!"],
 ["kc", "| Một năm. | Hai năm. Không một tin tức.", "One year. Two years. Not a word."],
 ["kc", "| Rồi một nhà buôn tranh ở Ý | nhận được… {go}*một lá thư*.", "Then an art dealer in Italy received… a letter."]])

P(2, 79, "Kẻ kí tên Lê-ô-na-đô (phần 2)", "Signed, Leonardo (Part 2)", 7, 3, [E + "Vincenzo_Peruggia", E + "Mona_Lisa"], "hoi", ["cho"], "KẺ TRỘM KÍ TÊN|LÊ-Ô-NA-ĐÔ!", [
 ["Tên trộm", "Tôi đang giữ *nàng Mô-na Li-sa*. | Kí tên: {boom}*Lê-ô-na-đô*!", "I have the Mona Lisa. Signed: Leonardo!"],
 ["kc", "| Nhà buôn tranh tưởng trò đùa, nhưng vẫn *hẹn gặp*, | trong một phòng trọ ở Phlo-ren-xơ.", "The dealer thought it was a joke, but agreed to meet in a hotel room in Florence."],
 ["kc", "| Gã đàn ông kéo ra một cái *rương*, | lôi áo cũ, giày cũ, | rồi gỡ… {hen}{go}*tấm đáy giả*!", "The man pulled out a trunk, tossed out old clothes and shoes, then lifted… a false bottom!"],
 ["kc", "| {lap}*Nàng* ở đó, vẫn mỉm cười, gần như nguyên vẹn!", "There she was, still smiling, almost unharmed!"],
 ["kc", "| Hoá ra gã từng là {ding}*thợ làm trong Lu-vrơ*. | Gã gỡ tranh, giấu dưới áo khoác, rồi… {truot}*đi thẳng ra cửa*!", "It turned out he had once worked at the Louvre. He took her down, hid her under his coat and walked straight out!"],
 ["Tên trộm", "| Tôi chỉ muốn đưa nàng *về quê* thôi mà!", "I only wanted to take her home!"],
 ["kc", "| Nhưng chính Lê-ô-na-đô đã mang tranh sang Pháp, từ {vach}*bốn trăm năm* trước rồi! | Còn nàng, nhờ vụ trộm, lại nổi tiếng {reo}*hơn bao giờ hết*.", "But Leonardo himself had taken her to France four hundred years earlier! And thanks to the theft she became more famous than ever."],
 ["kc", "| Bạn có chịu xếp hàng để ngắm một bức tường không?", "Would you queue to look at a wall?"]])

P(1, 80, "Đường hầm dưới chân địch (phần 1)", "The Tunnel Beneath the Enemy (Part 1)", 9, 15, ["https://special.nhandan.vn/chiem-thanh-cong-doi-a1/index.html", "https://nhandan.vn/anh-hung-nao-duoi-day-diem-hoa-khoi-boc-pha-gan-1-tan-thuoc-no-danh-vao-doi-a1-post807700.html"], "hung", ["con_trung_dem"], "ĐÀO HẦM NGAY|DƯỚI CHÂN ĐỊCH!", [
 ["kc", "Suốt *mười lăm đêm*, | họ đào một đường hầm | ngay {boom}*dưới chân quân địch*!", "For fifteen nights they dug a tunnel right beneath the enemy's feet!"],
 ["kc", "| Điện Biên Phủ, năm 1954. Đồi {trong}*A1* là chốt chặn quan trọng nhất. | Đánh mãi vẫn {truot}*chưa chiếm được*.", "Dien Bien Phu, 1954. Hill A1 is the key position, and attack after attack has failed."],
 ["kc", "| Dưới hầm tối om, *ngạt thở*, đèn cũng tắt. | Đất đào ra phải đựng trong {lap}*túi vải dù*, kéo đi giấu.", "It was pitch dark and airless; even lamps went out. The soil was dragged away in bags sewn from parachute cloth."],
 ["kc", "| Trên đầu, địch vẫn {go}*đi lại*. | Chỉ một tiếng động mạnh là *lộ hết*.", "Overhead the enemy walked about. One loud noise and all was lost."],
 ["kc", "| Bốn mươi chín mét! | Cuối hầm, họ xếp vào… {hen}{boom}*gần một tấn thuốc nổ*.", "Forty-nine metres! At the far end they stacked… nearly a ton of explosives."],
 ["Chỉ huy", "| Thử *điểm hoả* bằng điện!", "Test the electric firing!"],
 ["kc", "| Nối dây. Quay máy… | {sai}*Không nổ*!", "Wires connected. Crank the generator… Nothing!"]])

P(2, 81, "Người giật kíp nổ (phần 2)", "The Man Who Pulled the Fuse (Part 2)", 9, 15, ["https://nhandan.vn/anh-hung-nao-duoi-day-diem-hoa-khoi-boc-pha-gan-1-tan-thuoc-no-danh-vao-doi-a1-post807700.html", "https://www.vietnamplus.vn/ngay-6-5-1954-moi-dieu-kien-deu-da-day-du-de-chuyen-sang-tong-cong-kich-post943813.vnp"], "hung", ["con_trung_dem"], "AI DÁM CHUI VÀO|GIẬT KÍP NỔ?", [
 ["kc", "Gần *một tấn thuốc nổ*, | mà phải có người chui vào, {boom}*giật bằng tay*!", "Nearly a ton of explosives, and someone has to crawl in and set it off by hand!"],
 ["Anh Bạch", "| Để *tôi*!", "Let me do it!"],
 ["kc", "| Anh là tiểu đội trưởng {ding}*Nguyễn Văn Bạch*. | Đêm mồng sáu tháng Năm, anh bò vào đường hầm tối đen.", "He was squad leader Nguyen Van Bach. On the night of the sixth of May he crept into the dark tunnel."],
 ["kc", "| Ngoài này, cả mặt trận nằm sát chiến hào, *nín thở*. | Hai mươi giờ ba mươi…", "Outside, the whole front pressed flat in the trenches and held its breath. Half past eight…"],
 ["kc", "| {hen}{ram}*Ùm!* | Một tiếng nổ trầm. Cả quả đồi *rung lên*.", "Boom! A deep, heavy blast. The whole hill shook."],
 ["kc", "| Đó chính là {trong}*hiệu lệnh* tổng công kích! | Bộ đội từ khắp chiến hào ào lên.", "It was the signal for the general assault! Soldiers surged from every trench."],
 ["kc", "| Rạng sáng, ta chiếm được đồi A1. | Chiều hôm ấy, cờ {reo}*Quyết chiến quyết thắng* tung bay!", "By dawn Hill A1 was taken. That afternoon the flag 'Determined to Fight, Determined to Win' was flying!"],
 ["kc", "| Cái hố khổng lồ ấy nay vẫn còn trên đồi. Bạn tới đó chưa?", "The huge crater is still there on the hill. Have you been?"]])

P(1, 82, "Vụ án 5 300 năm tuổi (phần 1)", "A 5,300-Year-Old Case (Part 1)", 6, 5, [E + "Ötzi"], "nho", ["gio"], "XÁC NGƯỜI|TRONG BĂNG!", [
 ["kc", "Giữa núi tuyết, | hai người leo núi bỗng thấy… {boom}*một xác người*!", "High on a snowy mountain, two hikers suddenly find… a body!"],
 ["kc", "| Năm 1991, trên dãy *An-pơ*. | Cảnh sát tưởng đó là một nhà leo núi *mới gặp nạn*.", "1991, in the Alps. The police think it's a climber who died recently."],
 ["kc", "| Nhưng khoan… sao ông ấy đi giày nhồi {truot}*cỏ khô*, | bên cạnh lại có {ding}*rìu đồng*?", "But wait… why are his shoes stuffed with hay, and why is there a copper axe?"],
 ["Nhà khoa học", "| Trời ơi! Ông này… {hen}*hơn năm nghìn tuổi*!", "Good heavens! This man is… over five thousand years old!"],
 ["kc", "| Người ta gọi ông là {chuong}*Ốt-di*. | Băng giữ nguyên cả làn da, | cả {bop}*bữa ăn cuối*: thịt dê núi và lúa mì.", "They named him Ötzi. The ice had preserved his skin and even his last meal: mountain goat and wheat."],
 ["kc", "| Suốt mười năm, ai cũng nghĩ ông *chết cóng*.", "For ten years everyone thought he had frozen to death."],
 ["kc", "| Cho tới khi bác sĩ xem lại {xet}*phim X-quang*, | và thấy trong vai trái có… *một vệt lạ*.", "Until doctors looked again at an X-ray and saw, in his left shoulder… a strange mark."]])

P(2, 83, "Ai đã bắn Ốt-di? (phần 2)", "Who Shot Ötzi? (Part 2)", 6, 5, [E + "Ötzi"], "nho", ["gio"], "THỦ PHẠM|LÀ AI?", [
 ["kc", "Trong vai ông là… {boom}*một mũi tên đá*! | Ông bị *bắn từ sau lưng*!", "In his shoulder was… a stone arrowhead! He was shot from behind!"],
 ["kc", "| Vụ án hơn *năm nghìn năm*, | giờ mới lộ.", "A case more than five thousand years old, only now revealed."],
 ["kc", "| Manh mối một: tay ông có vết cắt sâu, từ mấy ngày trước. | Ông vừa {dao}*đánh nhau* với ai đó.", "Clue one: a deep cut on his hand, days old. He had just been in a fight."],
 ["kc", "| Manh mối hai: ông vừa ăn {bop}*rất no*. | Chắc ông tưởng mình đã *trốn thoát*.", "Clue two: he had just eaten his fill. He must have thought he had escaped."],
 ["kc", "| Manh mối ba: chiếc rìu đồng quý giá… {hen}{sai}*vẫn còn nguyên*! | Kẻ bắn không hề *cướp của*.", "Clue three: his precious copper axe… was still there! The killer stole nothing."],
 ["kc", "| Thù riêng? Tranh đất? Tranh quyền? | {truot}*Không ai biết*.", "A grudge? Land? Power? Nobody knows."],
 ["kc", "| Nhưng nhờ ông, ta biết người thời đồ đồng ăn gì, mặc gì, | và *xăm mình* ra sao: {ding}*sáu mươi mốt* hình xăm!", "But thanks to him we know what people of the Copper Age ate and wore, and how they tattooed: sixty-one tattoos!"],
 ["kc", "| Thám tử ơi, theo bạn, ai là thủ phạm?", "Detective, who do you think did it?"]])

P(1, 84, "Ông vua 16 tuổi trốn khỏi cung (phần 1)", "The Boy King Who Slipped Away (Part 1)", 8, 19, [W + "Duy_Tân", "https://baophapluat.vn/an-vua-duy-tan-nam-1916-ky-1-cuoc-muu-su-cua-vi-vua-tre-post220668.html"], "nho", ["con_trung_dem"], "VUA 16 TUỔI|TRỐN KHỎI CUNG!", [
 ["kc", "Nửa đêm, một ông vua *mười sáu tuổi* | thay áo thường dân, | {truot}*trốn khỏi hoàng cung*!", "Midnight. A sixteen-year-old king puts on commoner's clothes and slips out of the palace!"],
 ["kc", "| Đó là vua {trong}*Duy Tân*. | Người Pháp đưa ông lên ngôi lúc bảy tuổi, tưởng còn bé thì *dễ sai bảo*.", "He was King Duy Tan. The French had put him on the throne at seven, thinking a child would be easy to control."],
 ["kc", "| Giai thoại kể: có lần tay vua dính cát, | người hầu bưng nước tới. Vua hỏi:", "The story goes that once, his hands covered in sand, a servant brought water. The king asked:"],
 ["Vua Duy Tân", "| Tay bẩn thì lấy nước rửa. *Nước bẩn* thì lấy gì mà rửa?", "Dirty hands are washed with water. But when the water, the country, is dirty, what washes that?"],
 ["Vua Duy Tân", "| {hen}Phải lấy {boom}*máu* mà rửa!", "It must be washed with blood!"],
 ["kc", "| Tháng Năm năm 1916, vua bí mật hẹn với *Thái Phiên, Trần Cao Vân*: | nghe {phao}*súng lệnh* là nổi dậy!", "In May 1916 he secretly agreed with Thai Phien and Tran Cao Van: at the signal gun, rise up!"],
 ["kc", "| Đêm ấy, vua ngồi trên thuyền, chờ trong bóng tối. | Mười hai giờ… | Một giờ sáng…", "That night the king sat in a boat, waiting in the dark. Twelve o'clock… One in the morning…"]], "Câu nói về nước bẩn là giai thoại về vua Duy Tân.")

P(2, 85, "Súng lệnh không nổ (phần 2)", "The Gun That Stayed Silent (Part 2)", 8, 19, [W + "Duy_Tân", "https://baophapluat.vn/an-vua-duy-tan-nam-1916-ky-cuoi-doi-mat-post221114.html"], "nho", ["song"], "SÚNG LỆNH|KHÔNG NỔ!", [
 ["kc", "Súng lệnh {truot}*không nổ*. | Vì có kẻ đã {boom}*mật báo*!", "The signal gun never fired. Someone had informed!"],
 ["kc", "| Pháp thu hết súng của lính Việt, {go}*đóng chặt* cổng thành. | Khởi nghĩa vỡ từ trong trứng.", "The French took the Vietnamese soldiers' guns and locked the gates. The uprising was crushed before it began."],
 ["kc", "| Vài ngày sau, họ {da}*bắt được vua*.", "A few days later they caught the king."],
 ["Khâm sứ Pháp", "| Ngài có *hài lòng* với chuyến phiêu lưu này không?", "Are you pleased with your little adventure, sir?"],
 ["Vua Duy Tân", "| {hen}*Không*. Vì tôi đã thất bại!", "No. Because I failed!"],
 ["kc", "| Họ dụ ông nhận lỗi để làm vua tiếp. | Ông {sai}*không chịu*.", "They offered him the throne back if he would repent. He refused."],
 ["kc", "| Ông bị đày ra một hòn đảo {um}*giữa Ấn Độ Dương*. | Mãi năm 1987, ông mới được {lap}*về yên nghỉ ở Huế*.", "He was exiled to an island in the Indian Ocean. Only in 1987 was he brought home to rest in Hue."],
 ["kc", "| Mười sáu tuổi, bạn dám đánh đổi điều gì cho điều mình tin?", "At sixteen, what would you risk for something you believe in?"]])

P(1, 86, "Sát thủ vô hình (phần 1)", "The Invisible Killer (Part 1)", 8, 3, [E + "1854_Broad_Street_cholera_outbreak", E + "John_Snow"], "nho", ["cho"], "SÁT THỦ|VÔ HÌNH!", [
 ["kc", "Chỉ trong mười ngày, | một khu phố mất {boom}*năm trăm người*. | Mà hung thủ thì… *vô hình*.", "In just ten days one neighbourhood lost five hundred people. And the killer was… invisible."],
 ["kc", "| Luân Đôn, năm 1854, thời {may}*cách mạng công nghiệp*. | Đó là bệnh {trong}*tả*.", "London, 1854, the age of the Industrial Revolution. It was cholera."],
 ["Quan chức", "| Tại *khí xấu* đấy! Mùi hôi sinh ra bệnh!", "It's the bad air! Foul smells cause disease!"],
 ["kc", "| Bác sĩ {ding}*Giôn Xnâu* không tin. | Ông gõ cửa {go}*từng nhà*, | mỗi người mất là một chấm đen trên bản đồ.", "Doctor John Snow didn't believe it. He knocked on every door and marked each death as a black dot on a map."],
 ["kc", "| Các chấm đen dồn hết về… {hen}{boom}*một cái máy bơm nước*!", "The black dots all crowded around… one water pump!"],
 ["kc", "| Nhưng có hai chỗ *vô lí*. | Xưởng bia ngay sát máy bơm thì… {truot}*không ai bệnh*.", "But two things made no sense. At the brewery right beside the pump… nobody was ill."],
 ["kc", "| Còn một bà cụ sống *rất xa*, | chưa hề tới phố này, lại mắc bệnh.", "And an old lady living far away, who never came to this street, had caught it."]])

P(2, 87, "Cái tay bơm cứu cả khu phố (phần 2)", "The Pump Handle That Saved a District (Part 2)", 8, 3, [E + "1854_Broad_Street_cholera_outbreak", E + "John_Snow"], "hung", ["cho"], "HUNG THỦ|LÀ CÁI MÁY BƠM?", [
 ["Con trai bà", "Mẹ tôi mê nước ở *cái máy bơm ấy* lắm. | Ngày nào cũng {boom}*sai người đi lấy*!", "My mother loved the water from that pump. She had it fetched every single day!"],
 ["kc", "| Đúng rồi! Bà ở xa, nhưng uống {giot}*cùng một thứ nước*!", "That's it! She lived far away but drank the same water!"],
 ["kc", "| Còn thợ xưởng bia thì sao? | Họ có đồ uống riêng, {hen}{sai}*không đụng tới* nước máy bơm!", "And the brewery men? They had their own drink and never touched the pump water!"],
 ["Bác sĩ Xnâu", "| *Tháo ngay* cái tay bơm ra!", "Take the handle off that pump, now!"],
 ["kc", "| {go}*Cạch!* Tháo một cái tay bơm, | chặn được cả {reo}*ổ dịch*.", "Clunk! One pump handle removed, one outbreak stopped."],
 ["kc", "| Về sau người ta mới biết: | hố chất thải rò rỉ {bich}*ngay sát giếng*.", "Later they discovered that a cesspit had been leaking right beside the well."],
 ["kc", "| Nhờ bài học ấy, các thành phố xây {nghien}*cống ngầm*, lọc nước sạch, | cứu hàng triệu người.", "Because of that lesson, cities built sewers and clean water systems, saving millions."],
 ["kc", "| Hôm nay bạn rửa tay chưa đấy?", "Have you washed your hands today?"]])

P(1, 88, "Chiếc lẫy nỏ bị đánh tráo (phần 1)", "The Stolen Trigger (Part 1)", 6, 14, [W + "Mỵ_Châu", W + "An_Dương_Vương"], "nho", ["song"], "MẤT NƯỚC VÌ|CHÀNG RỂ?", [
 ["kc", "Cả một đất nước | rơi vào tay giặc, | chỉ vì… {truot}*chàng rể*!", "A whole country fell to the enemy, all because of… a son-in-law!"],
 ["kc", "| Truyền thuyết kể, vua {trong}*An Dương Vương* có chiếc nỏ thần. | Một phát bắn ra {vut}*hàng nghìn mũi tên*!", "Legend says King An Duong had a magic crossbow. One shot loosed thousands of arrows!"],
 ["kc", "| Triệu Đà đánh mãi không được, bèn… {ding}*xin cưới* | công chúa Mỵ Châu cho con trai mình.", "Trieu Da could not win, so he asked for Princess My Chau's hand… for his own son."],
 ["Trọng Thuỷ", "| Nàng cho ta xem *nỏ thần* một chút nhé?", "Will you let me see the magic crossbow, just for a moment?"],
 ["kc", "| Nàng tin chồng, lấy cho xem. | Đêm ấy, hắn lẳng lặng… {hen}{bop}*tráo mất lẫy nỏ*!", "She trusted her husband and showed him. That night, silently, he… swapped the trigger!"],
 ["kc", "| Rồi hắn xin về thăm cha. | Nàng dặn:", "Then he asked leave to visit his father. She told him:"],
 ["Mỵ Châu", "| Thiếp có *áo lông ngỗng*. Lạc nhau, cứ theo dấu lông mà tìm!", "I have a cloak of goose feathers. If we are parted, follow the feathers!"],
 ["kc", "| Ít lâu sau, {ngua}*giặc kéo tới* chân thành. | Vua cười, ung dung *đánh cờ*, rồi mới giương nỏ lên…", "Before long the enemy reached the walls. The king laughed, finished his game of chess and only then raised the crossbow…"]], "Truyền thuyết Mỵ Châu – Trọng Thuỷ.")

P(2, 89, "Dấu lông ngỗng trên đường (phần 2)", "The Trail of Feathers (Part 2)", 6, 14, [W + "Mỵ_Châu", W + "Thành_Cổ_Loa"], "nho", ["bien"], "NỎ THẦN|KHÔNG BẮN!", [
 ["kc", "*Tạch!* {truot}Không có gì xảy ra. | Nỏ thần đã thành… {boom}*nỏ thường*!", "Click! Nothing happened. The magic crossbow had become… an ordinary one!"],
 ["kc", "| Vua đỡ Mỵ Châu lên ngựa, {ngua}*phi* về phương nam. | Chạy tới đâu, giặc *bám theo* tới đó. Vì sao?", "The king lifted My Chau onto his horse and galloped south. Wherever they went, the enemy followed. Why?"],
 ["kc", "| Vì dọc đường, nàng vẫn… {hen}{lap}*rắc lông ngỗng*.", "Because all along the way she was… scattering goose feathers."],
 ["kc", "| Cùng đường, trước mặt là biển. | Thần {um}*Rùa Vàng* hiện lên:", "Nowhere left to run, only the sea ahead. The Golden Turtle rose from the waves:"],
 ["Rùa Vàng", "| Giặc ngồi *ngay sau lưng* nhà vua đó!", "The enemy is sitting right behind you, Your Majesty!"],
 ["kc", "| Vua quay lại, và {bich}*hiểu ra tất cả*. | Nhưng nước đã mất rồi.", "The king turned and understood everything. But the country was already lost."],
 ["kc", "| Đó là truyền thuyết. Còn ở {trong}*Cổ Loa*, | người ta đào được hàng vạn {ding}*mũi tên đồng* thật!", "That is legend. But at Co Loa, tens of thousands of real bronze arrowheads were dug up!"],
 ["kc", "| Mỵ Châu đáng thương, hay đáng trách? Bạn chọn đi!", "Is My Chau to be pitied or blamed? You decide!"]], "Truyền thuyết Mỵ Châu – Trọng Thuỷ; kho mũi tên đồng Cổ Loa là hiện vật khảo cổ.")

P(1, 90, "Con chim cuối cùng (phần 1)", "The Last Pigeon (Part 1)", 8, 12, [E + "Cher_Ami", E + "Lost_Battalion_(World_War_I)"], "nho", ["chien_tran_xa"], "500 MẠNG NGƯỜI|1 CON CHIM", [
 ["kc", "Hơn năm trăm người lính {trong}*bị vây chặt*. | Mạng sống của họ trông cả vào… {truot}*một con chim*.", "More than five hundred soldiers are surrounded. Their lives depend on… one bird."],
 ["kc", "| Tháng Mười năm 1918, trong rừng *Ác-gon*, nước Pháp. | Không lương thực, không điện thoại.", "October 1918, the Argonne forest in France. No food, no telephone."],
 ["kc", "| Tệ hơn nữa: pháo *quân mình* lại {phao}*bắn nhầm* vào họ!", "Even worse: their own guns are shelling them by mistake!"],
 ["kc", "| Họ thả bồ câu đưa thư. | Con thứ nhất… {bich}*rơi*. | Con thứ hai… {da}*rơi*.", "They send messenger pigeons. The first… falls. The second… falls."],
 ["Thiếu tá", "| Chỉ còn mày thôi, *Se A-mi*. Bay đi!", "You're our last one, Cher Ami. Fly!"],
 ["kc", "| Chú {vut}*vút lên* giữa làn đạn. | Cả đơn vị ngước nhìn theo…", "Up he goes through the bullets. The whole unit watches…"],
 ["kc", "| {hen}{boom}*Đoàng!* | Chú chim… {truot}*rơi xuống*.", "Bang! The bird… falls."]])

P(2, 91, "Đôi cánh bay lên lần nữa (phần 2)", "Wings That Rose Again (Part 2)", 8, 12, [E + "Cher_Ami", E + "Lost_Battalion_(World_War_I)"], "hung", ["chien_tran_xa"], "TRÚNG ĐẠN RỒI|MÀ VẪN BAY!", [
 ["kc", "Trúng đạn, rơi xuống đất, | vậy mà chú… {gio}*lại bay lên*!", "Shot, fallen to the ground, and yet he… flew again!"],
 ["kc", "| *Bốn mươi cây số*, | trong chưa đầy nửa giờ!", "Forty kilometres in under half an hour!"],
 ["kc", "| Chú về tới nơi, ngực bị thương, một chân gần gãy. | Nhưng ống thư thì… {hen}{ding}*vẫn còn đó*!", "He got there with a wounded breast and a leg nearly severed. But the message tube was… still there!"],
 ["kc", "| Trong thư viết: pháo đang bắn vào chúng tôi. | Xin *ngừng ngay*!", "The note said: our own guns are firing on us. Please stop at once!"],
 ["kc", "| Pháo {xet}*im bặt*. | Gần {reo}*hai trăm người* sống sót trở về.", "The guns fell silent. Nearly two hundred men came home alive."],
 ["kc", "| Quân y cứu chữa cho chú, | đẽo tặng một cái {coc}*chân gỗ* tí hon.", "The medics saved him and carved him a tiny wooden leg."],
 ["kc", "| Chú được trao {tay}*huân chương*, như một người lính thật. | Bạn muốn gửi chú lời gì?", "He was given a medal like a real soldier. What would you say to him?"]])

P(1, 92, "Kéo pháo vào (phần 1)", "Hauling the Guns In (Part 1)", 9, 15, ["https://special.nhandan.vn/keo-phao-vao-keo-phao-ra/index.html", "https://voh.com.vn/tin-tp-ho-chi-minh/dien-bien-phu-khi-nhung-khoi-thep-biet-leo-doc-653719.html"], "hung", ["con_trung_dem"], "TAY KHÔNG KÉO|2 TẤN THÉP LÊN NÚI", [
 ["kc", "Khẩu pháo này nặng {boom}*hơn hai tấn*. | Và họ kéo nó lên núi bằng… {truot}*tay không*!", "This gun weighs over two tons. And they hauled it up the mountain… by hand!"],
 ["kc", "| Điện Biên Phủ, tháng Một năm 1954. | Ô tô không vào được nữa. Vậy thì {trong}*người kéo*!", "Dien Bien Phu, January 1954. The trucks can go no further. So men will pull!"],
 ["Pháo thủ", "| Hai, ba… {reo}*nào!*", "Two, three… heave!"],
 ["kc", "| Dốc dựng đứng. Tay bỏng rát vì dây thừng. | Đêm kéo, ngày giấu. | *Mười ngày đêm* ròng rã.", "The slope was sheer. Ropes burned their hands. Pulling by night, hiding by day. Ten days and nights."],
 ["kc", "| Cuối cùng, pháo cũng vào tới trận địa. | Đạn sẵn sàng. Chỉ còn {tich}*chờ lệnh bắn*.", "At last the guns were in position. Shells ready. Only the order to fire was missing."],
 ["kc", "| Chiều hai mươi sáu tháng Một, | chuông điện thoại… {hen}{chuong_xe}*reo vang*!", "On the afternoon of the twenty-sixth of January the telephone… rang!"],
 ["kc", "| Cả trận địa *nín thở*. | Đó là lệnh của Đại tướng *Võ Nguyên Giáp*.", "Everyone held their breath. It was an order from General Vo Nguyen Giap."]])

P(2, 93, "Kéo pháo ra (phần 2)", "Hauling the Guns Out (Part 2)", 9, 15, ["https://special.nhandan.vn/keo-phao-vao-keo-phao-ra/index.html", W + "Tô_Vĩnh_Diện"], "hung", ["con_trung_dem"], "LỆNH ẤY LÀ…|KÉO PHÁO RA!", [
 ["kc", "Lệnh ấy là… {boom}*kéo pháo ra*! | Vừa kéo vào mười ngày đêm, giờ {truot}*kéo ra hết*?", "The order was… pull the guns out! Ten days and nights hauling them in, and now all the way back?"],
 ["Pháo thủ", "| Sao lại *rút*? Địch ngay trước mắt kia mà!", "Why withdraw? The enemy's right there!"],
 ["kc", "| Vì địch đã đào thêm hầm hào, mạnh hơn trước nhiều. | Đánh vội là {sai}*thua*.", "Because the enemy had dug in and grown far stronger. To rush was to lose."],
 ["kc", "| Đại tướng đổi cách đánh: | từ đánh nhanh, sang… {hen}{trong}*đánh chắc, tiến chắc*!", "The General changed the plan: from a quick strike to… steady attack, steady advance!"],
 ["kc", "| Kéo ra còn khó hơn kéo vào. Dây đứt, pháo {ram}*lao xuống dốc*. | Anh {ding}*Tô Vĩnh Diện* lấy cả thân mình chèn bánh pháo.", "Pulling out was harder still. A rope snapped and a gun hurtled downhill. To Vinh Dien blocked its wheel with his own body."],
 ["kc", "| Hơn một tháng sau, khi đã sẵn sàng, | pháo ta mới {phao}*gầm lên*!", "More than a month later, when all was ready, our guns finally roared!"],
 ["kc", "| Năm mươi sáu ngày đêm, ta {reo}*toàn thắng*. | Đại tướng nói: đó là quyết định *khó khăn nhất* đời cầm quân của ông.", "Fifty-six days and nights, and total victory. The General called it the hardest decision of his command."],
 ["kc", "| Có khi nào lùi một bước lại giúp bạn thắng?", "Has taking one step back ever helped you win?"]])

C(94, "Đội quân… bơm hơi", "The Inflatable Army", 9, 4, [E + "Ghost_Army"], "hoi", ["con_trung_dem"], "4 NGƯỜI KHIÊNG|MỘT CHIẾC XE TĂNG?", [
 ["kc", "Bốn người *khiêng bổng* một chiếc xe tăng! | Vì nó là… {truot}*bóng bay*!", "Four men pick up a tank! Because it's… a balloon!"],
 ["kc", "| Năm 1944, quân Mỹ lập một đội đặc biệt, | toàn *hoạ sĩ*, thợ thiết kế, kĩ sư âm thanh.", "In 1944 the US Army formed a special unit of painters, designers and sound engineers."],
 ["kc", "| Họ thổi phồng {bop}*xe tăng*, | {bop}*pháo*, | cả {bop}*máy bay*!", "They inflated tanks, guns, even aeroplanes!"],
 ["kc", "| Đêm xuống, loa khổng lồ phát tiếng {may}*xe tăng chạy ầm ầm*.", "At night, giant speakers played the roar of moving tanks."],
 ["Lính Đức", "| Nguy rồi! Cả *sư đoàn* địch đang kéo tới!", "Trouble! A whole enemy division is coming!"],
 ["kc", "| Thực ra chỉ có hơn *một nghìn người*, | đóng giả thành {ding}*ba vạn quân*!", "In truth there were barely a thousand men, posing as thirty thousand!"],
 ["kc", "| Họ diễn hơn hai mươi “vở”, đánh lừa địch, cứu hàng nghìn đồng đội. | Chuyện này được {lap}*giữ kín* suốt năm mươi năm.", "They staged over twenty 'shows', fooled the enemy and saved thousands. It stayed secret for fifty years."],
 ["kc", "| Món đồ giả nào từng lừa được bạn?", "What fake thing ever fooled you?"]])

C(95, "Phù thuỷ bóng đêm", "The Night Witches", 9, 4, [E + "Night_Witches"], "nho", ["con_trung_dem"], "PHÙ THUỶ|TRÊN BẦU TRỜI ĐÊM", [
 ["kc", "Nửa đêm. | Một tiếng gió {gio}*rít* qua đầu. | Lính phát xít hét lên: {boom}*phù thuỷ*!", "Midnight. A whoosh of wind overhead. The Nazi soldiers scream: witches!"],
 ["kc", "| “Phù thuỷ” ấy là những {ding}*cô gái Liên Xô*, | mười bảy tới hai mươi sáu tuổi.", "Those witches were Soviet girls aged seventeen to twenty-six."],
 ["kc", "| Máy bay của họ làm bằng *gỗ và vải*, | chậm rề rề, không cả {truot}*dù* để nhảy.", "Their planes were wood and cloth, terribly slow, and they had no parachutes."],
 ["Nữ phi công", "| Tắt máy! *Lướt* thôi, đừng gây tiếng động!", "Engines off! Glide, not a sound!"],
 ["kc", "| Gần tới mục tiêu, họ {tich}*tắt động cơ*, | lướt êm như cú đêm, thả bom, | rồi nổ máy {vut}*vút đi*.", "Near the target they cut the engine, glided like owls, dropped their bombs, then restarted and vanished."],
 ["kc", "| Có đêm mỗi người bay *tám chuyến*. | Cả cuộc chiến: hơn {trong}*hai vạn chuyến*!", "Some nights each flew eight missions. In the whole war: over twenty thousand!"],
 ["kc", "| Hai mươi ba cô được phong {reo}*Anh hùng Liên Xô*. | Bạn thấy “phù thuỷ” này ngầu cỡ nào?", "Twenty-three became Heroes of the Soviet Union. How cool are these witches?"]])

C(96, "Con bọ trong máy tính", "The Bug in the Computer", 9, 21, [E + "Software_bug", "https://americanhistory.si.edu/collections/search/object/nmah_334663"], "hoi", [], "MÁY TÍNH LỖI|VÌ… CON BƯỚM?", [
 ["kc", "Máy tính bị lỗi. | Mở ra xem thì thấy… {truot}*một con bướm đêm*!", "The computer is broken. They open it up and find… a moth!"],
 ["kc", "| Năm 1947, ở đại học *Ha-vớt*, nước Mỹ. | Hồi ấy, một chiếc máy tính {boom}*to bằng cả căn phòng*!", "Harvard University, 1947. Back then a computer filled a whole room!"],
 ["kc", "| Nó cứ {bip}*tính sai* hoài. | Các kĩ sư soi từng ngóc ngách.", "It kept getting things wrong. The engineers checked every corner."],
 ["Kĩ sư", "| Đây rồi! Có *con bọ* kẹt trong này!", "Here it is! There's a bug stuck in here!"],
 ["kc", "| Họ gắp nó ra, {bop}*dán luôn vào sổ*, | rồi viết: lần đầu tiên tìm thấy {ding}*“bug” thật*!", "They plucked it out, taped it into the logbook and wrote: first actual case of bug being found!"],
 ["kc", "| “Bug” là con bọ. Dân kĩ thuật vẫn gọi *lỗi máy* như thế từ trước, | nhưng bắt được bọ {lap}*bằng xương bằng thịt* thì chưa!", "Engineers already called faults 'bugs', but nobody had ever caught a real one!"],
 ["kc", "| Con bướm ấy giờ nằm trong *bảo tàng*. | Điện thoại của bạn từng dính “bọ” gì buồn cười nhất?", "That moth is now in a museum. What's the funniest bug your phone has ever had?"]])

C(97, "Chiếc đồng hồ chỉ có 10 giờ", "The Clock With Only Ten Hours", 8, 2, [E + "Decimal_time", E + "French_Republican_calendar"], "hoi", ["cho"], "ĐỒNG HỒ NÀY|CHỈ CÓ 10 SỐ?", [
 ["kc", "Đồng hồ này chỉ có… {tich}*mười giờ*! | Không, nó *không hỏng* đâu.", "This clock has only… ten hours! No, it isn't broken."],
 ["kc", "| Năm 1793, cách mạng Pháp muốn {trong}*đổi mới tất cả*. | Kể cả… *thời gian*!", "In 1793 the French Revolution wanted to change everything. Even… time!"],
 ["kc", "| Một ngày có mười giờ. | Một giờ một trăm phút. | Một phút {ding}*một trăm giây*.", "Ten hours a day. A hundred minutes an hour. A hundred seconds a minute."],
 ["kc", "| Còn một tuần thì… {boom}*mười ngày*!", "And a week had… ten days!"],
 ["Người thợ", "| Khoan! Làm *chín ngày* mới được nghỉ *một ngày* á?", "Wait! Work nine days for one day off?"],
 ["kc", "| Ai cũng than trời. | Giờ kiểu mới sống được hơn *một năm* thì… {truot}*bị bỏ*.", "Everybody groaned. The new hours lasted little more than a year."],
 ["kc", "| Nhưng cùng thời ấy có thứ khác sống tới tận bây giờ: | {chuong}*mét* và *ki-lô-gam*!", "But something else from that time is still with us: the metre and the kilogram!"],
 ["kc", "| Mười ngày mới có một Chủ nhật, bạn chịu nổi không?", "One Sunday every ten days: could you take it?"]])

C(98, "Câu nói oan của hoàng hậu", "The Queen Who Never Said It", 8, 2, [E + "Let_them_eat_cake"], "hoi", ["cho"], "CÂU NÓI NÀY|LÀ… TIN GIẢ!", [
 ["kc", "“Dân không có bánh mì? | Thì cho họ ăn {truot}*bánh ngọt*!” | Câu này… là {sai}*tin giả*!", "'No bread? Let them eat cake!' This quote… is fake news!"],
 ["kc", "| Hơn hai trăm năm nay, người ta cứ gán nó cho {ding}*Ma-ri Ăng-toa-nét*, | hoàng hậu nước Pháp.", "For over two hundred years it has been pinned on Marie Antoinette, queen of France."],
 ["kc", "| Thật ra, câu ấy nằm trong sách của *Rút-xô*, | kể về một {vach}*bà công chúa* không tên.", "In fact it comes from a book by Rousseau, about an unnamed princess."],
 ["kc", "| Lúc ông viết, Ma-ri còn là… {bop}*cô bé* sống ở nước Áo!", "When he wrote it, Marie was still a little girl in Austria!"],
 ["kc", "| Vậy sao ai cũng tin? | Vì triều đình thì *xa hoa*…", "So why did everyone believe it? Because the court lived in luxury…"],
 ["Bà bán bánh", "| Còn ổ bánh mì thì đắt bằng cả *ngày công*!", "While a loaf of bread cost a whole day's pay!"],
 ["kc", "| Cơn đói ấy góp phần thổi bùng {lua}*cách mạng năm 1789*.", "That hunger helped ignite the Revolution of 1789."],
 ["kc", "| Nghe hợp ý *chưa chắc* đã đúng. | Bạn từng bị câu trích dẫn giả nào lừa chưa?", "Sounding right doesn't make it true. Has a fake quote ever fooled you?"]])

C(99, "Người làm vàng mất giá", "The Man Who Broke the Price of Gold", 7, 21, [E + "Mansa_Musa"], "hoi", ["cho"], "GIÀU TỚI MỨC|VÀNG MẤT GIÁ!", [
 ["kc", "Ông này giàu tới mức | đi xa một chuyến, | làm {truot}*vàng mất giá* suốt hơn mười năm!", "This man was so rich that one trip made gold lose its value for more than ten years!"],
 ["kc", "| Ông là {trong}*Man-xa Mu-xa*, vua xứ Ma-li ở Tây Phi, | thế kỉ mười bốn.", "He was Mansa Musa, king of Mali in West Africa, in the fourteenth century."],
 ["kc", "| Năm 1324, ông băng qua sa mạc *Xa-ha-ra*. | Sử cũ kể đoàn đi tới sáu vạn người, | lạc đà chở toàn {xu}*vàng*!", "In 1324 he crossed the Sahara. Old accounts speak of sixty thousand people and camels loaded with gold!"],
 ["kc", "| Tới Cai-rô, gặp ai ông cũng *tặng*. | Tặng, {xu}tặng, {ding}tặng…", "In Cairo he gave gold to everyone he met. Gave, and gave, and gave…"],
 ["Thương nhân", "| Khoan! Ai cũng có vàng, thì vàng… {hen}*còn quý gì nữa*!", "Wait! If everyone has gold, then gold… isn't precious any more!"],
 ["kc", "| Đúng thế. Giá vàng ở Cai-rô {truot}*rớt thảm*.", "Exactly. The price of gold in Cairo collapsed."],
 ["kc", "| Tiếng đồn bay tới tận châu Âu. Người ta vẽ ông lên bản đồ, tay cầm {chuong}*thỏi vàng*. | Và nhiều người bắt đầu mơ đi tìm *xứ sở vàng*…", "Rumour flew to Europe. Mapmakers drew him holding a gold nugget. And many began to dream of finding the land of gold…"],
 ["kc", "| Giàu như ông, bạn sẽ tặng ai đầu tiên?", "If you were that rich, who would you give to first?"]])

C(100, "Câu chuyện thứ một trăm", "The Hundredth Story", 6, 1, [W + "Lịch_sử"], "nho", [], "CHUYỆN THỨ 100|LÀ CỦA AI?", [
 ["kc", "Đây là câu chuyện {ding}*thứ một trăm*. | Nhân vật chính là người… *bạn biết rất rõ*.", "This is story number one hundred. The hero is someone… you know very well."],
 ["kc", "| Chín mươi chín chuyện trước có vua, có tướng, | có cả {bop}*bồ câu*, {voi}*voi*, | và một {gau}*chú gấu*.", "The first ninety-nine had kings and generals, even a pigeon, an elephant and a bear."],
 ["kc", "| Nhưng khi còn sống, | {truot}*chẳng ai biết* mình sẽ được kể lại.", "Yet while they lived, none of them knew their story would be told."],
 ["kc", "| Anh nuôi chỉ muốn nấu cơm *không khói*. | Cậu bé chỉ {bop}*bóp nát* một quả cam.", "The cook only wanted a kitchen without smoke. The boy only crushed an orange."],
 ["kc", "| Còn bạn, hôm nay cũng đang để lại dấu vết: | một tấm ảnh, một dòng chữ, *một việc tốt*.", "And you too leave traces today: a photo, a line of writing, a good deed."],
 ["kc", "| Một trăm năm sau, có người mở ra xem, và hỏi: | người này… {hen}{boom}*là ai*?", "A hundred years from now someone will open them and ask: who… was this?"],
 ["kc", "| Nhân vật thứ một trăm… {reo}*là bạn* đó!", "The hundredth hero… is you!"],
 ["kc", "| Bạn muốn họ kể chuyện gì về mình?", "What story do you want them to tell about you?"]])
