"""Chuyện sử mở rộng, đợt 2 (TT-41 → TT-100). Cùng cú pháp với kich_ban.py; mỗi dòng lời: [người nói, lời Việt, lời Anh]. td = tiêu đề 2 dòng ở giây đầu."""
import sys
K = sys.modules.get("kich_ban") or sys.modules["__main__"]
BAI = {6: {4: "Bài 4. Nguồn gốc loài người", 5: "Bài 5. Xã hội nguyên thuỷ", 7: "Bài 7. Ai Cập và Lưỡng Hà cổ đại", 9: "Bài 9. Trung Quốc cổ đại", 14: "Bài 14. Nhà nước Văn Lang, Âu Lạc", 16: "Bài 16. Các cuộc khởi nghĩa tiêu biểu giành độc lập trước thế kỉ X", 19: "Bài 19. Vương quốc Chăm-pa từ thế kỉ II đến thế kỉ X", 20: "Bài 20. Vương quốc Phù Nam"},
       7: {1: "Bài 1. Quá trình hình thành và phát triển của chế độ phong kiến ở Tây Âu", 2: "Bài 2. Các cuộc phát kiến địa lí và sự hình thành quan hệ sản xuất tư bản chủ nghĩa ở Tây Âu", 3: "Bài 3. Phong trào Văn hoá Phục hưng và Cải cách tôn giáo", 4: "Bài 4. Trung Quốc từ thế kỉ III TCN đến giữa thế kỉ XIX", 10: "Bài 10. Đại Cồ Việt thời Đinh và Tiền Lê (968 – 1009)", 11: "Bài 11. Nhà Lý xây dựng và phát triển đất nước (1009 – 1225)", 13: "Bài 13. Đại Việt thời Trần (1226 – 1400)", 14: "Bài 14. Ba lần kháng chiến chống quân xâm lược Mông – Nguyên", 15: "Bài 15. Nước Đại Ngu thời Hồ (1400 – 1407)", 16: "Bài 16. Khởi nghĩa Lam Sơn (1418 – 1427)", 21: "Chủ đề chung 1. Các cuộc đại phát kiến địa lí", 22: "Chủ đề chung 2. Đô thị: Lịch sử và hiện tại"},
       8: {1: "Bài 1. Cách mạng tư sản Anh và Chiến tranh giành độc lập của 13 thuộc địa Anh ở Bắc Mỹ", 2: "Bài 2. Cách mạng tư sản Pháp cuối thế kỉ XVIII", 3: "Bài 3. Cách mạng công nghiệp (nửa sau thế kỉ XVIII – giữa thế kỉ XIX)", 5: "Bài 5. Cuộc xung đột Nam – Bắc triều và Trịnh – Nguyễn", 4: "Bài 4. Đông Nam Á từ nửa sau thế kỉ XVI đến giữa thế kỉ XIX", 9: "Bài 9. Tình hình kinh tế, văn hoá, tôn giáo trong các thế kỉ XVI – XVIII", 10: "Bài 10. Sự hình thành chủ nghĩa đế quốc ở các nước Âu – Mỹ (cuối thế kỉ XIX – đầu thế kỉ XX)", 12: "Bài 12. Chiến tranh thế giới thứ nhất (1914 – 1918) và Cách mạng tháng Mười Nga năm 1917", 13: "Bài 13. Sự phát triển của khoa học, kĩ thuật, văn học, nghệ thuật trong các thế kỉ XVIII – XIX", 15: "Bài 15. Ấn Độ và Đông Nam Á từ nửa sau thế kỉ XIX đến đầu thế kỉ XX", 16: "Bài 16. Việt Nam dưới thời Nguyễn (nửa đầu thế kỉ XIX)", 18: "Bài 18. Phong trào chống Pháp trong những năm 1885 – 1896", 22: "Chủ đề chung 2. Bảo vệ chủ quyền, các quyền và lợi ích hợp pháp của Việt Nam ở Biển Đông"},
       9: {2: "Bài 2. Châu Âu và nước Mỹ từ năm 1918 đến năm 1945", 4: "Bài 4. Chiến tranh thế giới thứ hai (1939 – 1945)", 11: "Bài 11. Nước Mỹ và Tây Âu từ năm 1945 đến năm 1991", 15: "Bài 15. Việt Nam kháng chiến chống thực dân Pháp xâm lược giai đoạn 1951 – 1954", 17: "Bài 17. Việt Nam kháng chiến chống Mỹ, cứu nước, thống nhất đất nước giai đoạn 1965 – 1975", 21: "Bài 21. Cách mạng khoa học – kĩ thuật và xu thế toàn cầu hoá"}}
S = {6: K.S6, 7: K.S7, 8: K.S8, 9: K.S9}; W = "https://vi.wikipedia.org/wiki/"; E = "https://en.wikipedia.org/wiki/"
NH = {"hoi": "vietnam-festival", "hung": "imperial-grandeur", "nho": "lost-memories", "dat": "atlas-vietnam"}
# vai → (giọng, tốc độ, nâng cao độ theo nửa cung)
GIONG2 = {"Anh nuôi": ("Quốc Tuấn", 1.08, 0), "Sĩ quan Pháp": ("Adam", 1.08, 0), "Trần Khánh Dư": ("Xuân Vĩnh", 1.06, 0), "Tô Hiến Thành": ("Thiện Minh", 1.06, -.5), "Vua Lý": ("Minh Đức", 1.07, 0), "Lê Phụng Hiểu": ("Quốc Tuấn", 1.08, -1), "Ông đánh cá": ("Đức Trí", 1.1, 0), "Vua Lê": ("Xuân Vĩnh", 1.05, 0), "Lính báo tin": ("Mạnh Dũng", 1.14, 0),
  "Bà bán hàng": ("Kim Thanh", 1.1, 0), "Vua Mạc": ("Minh Đức", 1.06, 0), "Nguyễn Thị Duệ": ("Đoan Trang", 1.06, .5), "Lê Hữu Trác": ("Thiện Minh", 1.04, -.5), "Giáo sĩ": ("Adam", 1.08, 0), "Cậu bé": ("Mạnh Dũng", 1.08, 5), "Phạm Hữu Nhật": ("Quốc Tuấn", 1.06, 0), "Nhà khảo cổ": ("Đức Trí", 1.08, 0), "An Tiêm": ("Hải Đăng", 1.08, 0), "Vua Hùng": ("Minh Triết", 1.04, -1), "Trưng Trắc": ("Đoan Trang", 1.05, -.5)}
def C(so, ten, en, lop, bai, nguon, nhac, nen, td, loi, ghi=""):
    ma = f"TT-{so}"; K.chuyen(ma, ten, en, S[lop], BAI[lop][bai], nguon, NH[nhac], nen, [[a, b] for a, b, _ in loi], [c for *_, c in loi], ghi); K.C[ma]["td"] = td

C(41, "Chiếc bếp nuốt khói", "The Stove That Swallowed Smoke", 9, 15, ["https://tienphong.vn/vinh-danh-nguoi-anh-nuoi-sang-tao-ra-bep-hoang-cam-post1877505.tpo", "https://www.vietnamplus.vn/bep-hoang-cam-am-long-nguoi-chien-sy-tien-phuong-post940552.vnp"], "dat", ["con_trung_dem"], "NẤU CƠM MÀ|KHÔNG CÓ KHÓI?", [
 ["kc", "Chỉ một làn *khói bếp*… | là bom {boom}*rơi trúng* đầu!", "Just one wisp of kitchen smoke… and the bombs came down!"],
 ["kc", "| Kháng chiến chống Pháp, bộ đội khổ vì *bữa cơm*. | Ban ngày nấu thì lộ khói, | ban đêm nấu thì… lộ lửa.", "In the war against the French, even a meal was dangerous. Cook by day, smoke gives you away. By night, the fire does."],
 ["Anh nuôi", "| Phải có cách nào… *giấu* được khói chứ?", "There must be a way to hide the smoke!"],
 ["kc", "| Anh nuôi {ding}*Hoàng Cầm* thử hết kiểu này tới kiểu khác. | Rồi anh đào những {xoet}*rãnh dài*, phủ cành lá ẩm lên trên.", "Army cook Hoang Cam tried one design after another. Then he dug long trenches and covered them with damp branches."],
 ["kc", "| Khói chui qua rãnh, nguội dần, | chỉ còn là là như… {lap}*sương sớm*!", "The smoke crept through, cooled down and drifted low, like morning mist!"],
 ["kc", "| Máy bay lượn ngay trên đầu | mà {ding}*không thấy gì*! | Bộ đội thì vẫn có cơm nóng.", "Planes circled right above and saw nothing! The soldiers still had hot rice."],
 ["kc", "| Bếp mang tên anh theo bộ đội tới tận *Điện Biên Phủ*. | Theo bạn, vũ khí này xứng mấy điểm?", "The stove bearing his name followed the troops to Dien Bien Phu. How many points for this weapon?"]])

C(42, "Đoàn xe đạp ra trận", "Bicycles Go to War", 9, 15, ["https://nhandan.vn/post-806601.html", "https://diendandoanhnghiep.vn/70-nam-chien-thang-dien-bien-phu-ky-uc-binh-chung-xe-tho-261841.html"], "hung", ["con_trung_dem"], "MỘT CHIẾC XE ĐẠP|CHỞ HƠN 300 KG?", [
 ["kc", "Một chiếc xe đạp | chở được {boom}*hơn ba trăm cân*! | Bạn tin không?", "One bicycle carrying over three hundred kilos! Can you believe it?"],
 ["kc", "| Năm 1954, quân Pháp ở Điện Biên Phủ yên tâm lắm:", "In 1954, the French at Dien Bien Phu felt quite safe:"],
 ["Sĩ quan Pháp", "| Núi cao thế kia, Việt Minh lấy gì mà *chở gạo*?", "With mountains like that, how could the Viet Minh haul rice?"],
 ["kc", "| Câu trả lời là… {chuong_xe}*xe đạp*! | Hơn hai vạn chiếc!", "The answer: bicycles! More than twenty thousand of them!"],
 ["kc", "| Dân công buộc thêm một *cây tre* làm tay lái, | một cây nữa để đẩy, | quấn vải cho lốp khỏi nổ.", "Porters tied on one bamboo pole to steer, another to push, and wrapped the tyres so they wouldn't burst."],
 ["kc", "| Đêm đêm, họ {go}*đẩy*, chứ không đạp. | Vượt đèo, lội suối, hàng trăm cây số.", "Night after night they pushed, not pedalled, over passes and through streams for hundreds of kilometres."],
 ["kc", "| Có xe chở nặng bằng… {bich}*mười mấy người gánh*! | Gạo ra tới mặt trận, và ta {reo}*thắng*.", "One bike could carry as much as a dozen people! The rice reached the front, and we won."],
 ["kc", "| Bạn đèo được mấy người bằng xe đạp?", "How many people can you carry on your bike?"]])

C(43, "Ông bán than bị vua gọi lại", "The Charcoal Seller the King Called Back", 7, 14, [W + "Trần_Khánh_Dư"], "hung", ["song"], "VUA ĐUỔI THEO|ÔNG BÁN THAN?", [
 ["kc", "Vua đang đi thuyền, | bỗng sai người đuổi theo một… {truot}*ông bán than*!", "The king was on his boat when he suddenly sent men after… a charcoal seller!"],
 ["Vua Trần", "| Người kia… *không phải* người thường!", "That man is no ordinary man!"],
 ["kc", "| Ông đội nón lá, áo ngắn, mặt lấm lem. | Hoá ra là {ding}*Trần Khánh Dư*, một vị tướng giỏi, | từng phạm lỗi nên bị *cách chức*.", "Leaf hat, short coat, sooty face. It was Tran Khanh Du, a fine general once stripped of rank for his wrongs."],
 ["kc", "| Năm 1282, giặc Nguyên sắp tràn sang. | Vua gọi ông lên, ban áo ngự, cho bàn việc nước và… *giao quân*.", "In 1282 the Yuan were coming. The king gave him a royal robe, a seat at the council and an army."],
 ["kc", "| Sáu năm sau, ở {trong}*Vân Đồn*, | đoàn thuyền *lương* của giặc nặng nề kéo tới.", "Six years later, at Van Don, the enemy's heavy grain fleet came along."],
 ["Trần Khánh Dư", "| Đánh! *Không để lọt* hạt gạo nào!", "Attack! Not one grain gets through!"],
 ["kc", "| {um}*Tan tành!* Lương chìm xuống biển. | Giặc đói, đành tính đường rút, | rồi thua to ở *Bạch Đằng*.", "Smashed! The grain went down. Starving, the enemy chose to retreat, then lost badly at Bach Dang."],
 ["kc", "| Từng mắc lỗi, vẫn làm nên chuyện lớn. | Bạn có cho ông cơ hội thứ hai không?", "He had made mistakes, yet did something great. Would you give him a second chance?"]])

C(44, "“Đầu thần chưa rơi xuống đất”", "“My Head Has Not Yet Fallen”", 7, 14, [W + "Trần_Thủ_Độ"], "hung", ["song"], "VUA HỎI: ĐÁNH|HAY HÀNG?", [
 ["kc", "Giặc mạnh nhất thế giới kéo tới. | Vua hỏi: đánh, hay hàng? | Có người trả lời bằng… *một câu* để đời.", "The strongest army on earth was coming. Fight or surrender? One man answered with a line for the ages."],
 ["kc", "| Đầu năm 1258, quân {ngua}*Mông Cổ* tràn vào. | Triều đình phải rời Thăng Long, xuống thuyền lánh giặc.", "Early 1258, the Mongols poured in. The court had to leave Thang Long by boat."],
 ["kc", "| Vua hỏi một vị quan lớn. Ông này run, | lấy tay chấm nước, viết lên mạn thuyền hai chữ: {vach}*Nhập Tống*. | Nghĩa là… *chạy sang nước Tống*!", "The king asked a great lord. Trembling, he wrote two words on the boat with a wet finger: 'Join Song'. Run to China!"],
 ["kc", "| Vua lại hỏi {trong}*Trần Thủ Độ*.", "Then the king asked Tran Thu Do."],
 ["Trần Thủ Độ", "| Đầu thần {boom}*chưa rơi xuống đất*, xin bệ hạ đừng lo!", "My head has not yet fallen to the ground. Your Majesty need not worry!"],
 ["kc", "| Cả thuyền như {lua}*bừng tỉnh*. | Chỉ ít ngày sau, quân Trần phản công ở *Đông Bộ Đầu*, | đuổi giặc khỏi Thăng Long!", "The whole boat came alive. Days later the Tran struck back at Dong Bo Dau and drove the enemy out!"],
 ["kc", "| Một câu nói đúng lúc mạnh bằng cả đạo quân. | Câu nào từng giúp bạn mạnh mẽ lên?", "The right words at the right time are worth an army. Which words once made you stronger?"]])

C(45, "Đàn kiến biết viết chữ", "The Ants That Could Write", 7, 16, [W + "Nguyễn_Trãi", W + "Khởi_nghĩa_Lam_Sơn"], "nho", ["song"], "KIẾN VIẾT CHỮ|TRÊN LÁ CÂY?", [
 ["kc", "Lá cây trôi đầy suối, | trên lá có… {truot}*chữ*! | Ai viết vậy?", "Leaves floated down the stream with words on them! Who wrote them?"],
 ["Bác nông dân", "| Lê Lợi… *làm vua*? Trời báo điềm rồi!", "Le Loi… shall be king? A sign from heaven!"],
 ["kc", "| Tin đồn {lua}*lan* khắp vùng. | Người người kéo về Lam Sơn đánh giặc Minh.", "The rumour spread like fire. People flocked to Lam Son to fight the Ming."],
 ["kc", "| Nhưng tương truyền, đó là mẹo của… {ding}*Nguyễn Trãi*. | Ông lấy *mỡ* viết chữ lên lá.", "But legend says it was a trick by Nguyen Trai. He wrote on the leaves with fat."],
 ["kc", "| Kiến ngửi thấy, {coc}*gặm* đúng theo nét mỡ. | Thế là chữ hiện ra, như *trời viết*!", "Ants smelled it and nibbled along the strokes. The words appeared as if heaven had written them!"],
 ["kc", "| Còn chuyện thật thì sao? | Nguyễn Trãi hiến kế {trong}*đánh vào lòng người*, | viết thư dụ hàng, khiến nhiều thành giặc *tự mở cửa*!", "And the true part? Nguyen Trai's plan was to win hearts. His letters made enemy citadels open their gates!"],
 ["kc", "| Mười năm gian khổ, nghĩa quân {reo}*thắng*. | Theo bạn, bút mạnh hơn, hay gươm mạnh hơn?", "After ten hard years, they won. Which is mightier, the pen or the sword?"]], "Chuyện viết chữ bằng mỡ là truyền thuyết dân gian.")

C(46, "Vàng chất đầy nhà, ông vẫn lắc đầu", "The Man Gold Could Not Buy", 7, 11, [W + "Tô_Hiến_Thành"], "hung", [], "VÀNG ĐẦY NHÀ|VẪN LẮC ĐẦU", [
 ["kc", "Cả {ding}*một mâm vàng* đặt trước mặt. | Ông chỉ… *lắc đầu*.", "A whole tray of gold before him. He just shook his head."],
 ["kc", "| Thời Lý, vua mất, thái tử mới lên ba. | Vua dặn {trong}*Tô Hiến Thành* giúp vua nhỏ.", "Under the Ly, the king died and his heir was a toddler. He entrusted the boy to To Hien Thanh."],
 ["kc", "| Nhưng thái hậu muốn đưa *người con khác* lên ngôi. | Bà sai người mang vàng tới… {lap}*nhà ông*.", "But the queen mother wanted another son on the throne. She sent gold to his house."],
 ["Tô Hiến Thành", "| Nhận vàng mà *phản* lời vua, | sau này ta còn mặt mũi nào?", "If I took gold and broke my word to the king, how could I face him?"],
 ["kc", "| Khi ông ốm nặng, có một ông quan {go}*ngày đêm* hầu hạ. | Thái hậu hỏi: ai thay ông được?", "When he fell gravely ill, one official nursed him day and night. Who can replace you? asked the queen mother."],
 ["kc", "| Ai cũng nghĩ ông sẽ chọn người ấy. | Ông lại chọn… {boom}*Trần Trung Tá*, người bận việc nước, ít khi tới thăm!", "Everyone expected that man. He named Tran Trung Ta, so busy with state work he rarely visited!"],
 ["Tô Hiến Thành", "| Hỏi người *hầu hạ*, thần chọn ông kia. Hỏi người *giúp nước*, phải là Trung Tá!", "For a nurse, I'd pick him. To serve the country, it must be Trung Ta!"],
 ["kc", "| Làm lớp trưởng, bạn chọn bạn thân, hay người giỏi?", "As class monitor, would you pick a friend or the best person?"]])
K.C["TT-46"]["loi"][1][1] = K.C["TT-46"]["loi"][1][1].replace("thái tử mới lên ba", "thái tử còn bé xíu")

C(47, "Ném đao tới đâu, đất tới đó", "Throw a Blade, Win the Land", 7, 11, [W + "Lê_Phụng_Hiểu"], "hoi", ["dong_que"], "NÉM ĐAO TỚI ĐÂU|ĐẤT TỚI ĐÓ!", [
 ["kc", "Lấy đất kiểu này mới lạ: | đứng trên núi, {vut}*ném đao*. | Rơi tới đâu, đất là của ông tới đó!", "A strange way to get land: stand on a hill and throw a blade. Wherever it lands, it's yours!"],
 ["kc", "| Ông là {trong}*Lê Phụng Hiểu*, tướng thời Lý. | Tương truyền từ trẻ đã ăn khoẻ, sức nhổ được cả… {bich}*gốc cây*!", "He was Le Phung Hieu, a Ly dynasty general. As a youth, they say, he could uproot trees!"],
 ["kc", "| Kinh thành có biến loạn, ông xông ra bảo vệ vua. | Rồi theo vua đánh trận, lập công lớn.", "When revolt struck the capital he defended the king. Then he won glory in battle."],
 ["Vua Lý", "| Khanh muốn *thưởng gì*?", "What reward do you want?"],
 ["Lê Phụng Hiểu", "| Thần không cần chức tước. Cho thần… *ném một nhát đao*!", "No titles, sire. Just let me throw my blade once!"],
 ["kc", "| Ông leo lên núi Băng Sơn, lấy đà… {vut}*vù*! | Tương truyền, thanh đao bay {gio}*hơn mười dặm*!", "He climbed Mount Bang Son, took a run and… whoosh! Legend says the blade flew over ten miles!"],
 ["kc", "| Vua giữ lời, ban cả vùng đất ấy, lại *miễn thuế*. | Từ đó, ruộng thưởng công gọi là {ding}*ruộng ném đao*.", "The king kept his word, tax-free. Ever since, reward land has been called 'blade-throwing fields'."],
 ["kc", "| Nếu là bạn, bạn sẽ ném cái gì cho xa?", "What would you throw to go the farthest?"]], "Khoảng cách ném đao là chi tiết truyền kì trong sử cũ.")

C(48, "Con hổ trên thuyền vua", "The Tiger on the King's Boat", 7, 11, [W + "Lê_Văn_Thịnh"], "nho", ["song"], "QUAN LỚN|HOÁ HỔ?!", [
 ["kc", "Sương mù dày đặc. | Trên hồ, một chiếc thuyền lao tới. | Trong thuyền có… {boom}*con hổ*!", "Thick fog. A boat rushes across the lake. In it… a tiger!"],
 ["kc", "| Năm 1096, vua Lý đang chơi thuyền ở *Hồ Tây*. | Ai cũng tái mặt.", "In 1096 the Ly king was boating on West Lake. Everyone turned pale."],
 ["Ông đánh cá", "| Để *tôi*!", "Leave it to me!"],
 ["kc", "| Một người đánh cá {vut}*quăng lưới*, trùm kín con hổ. | Gỡ lưới ra, đó lại là… | quan Thái sư {truot}*Lê Văn Thịnh*!", "A fisherman cast his net over the beast. When they lifted it, it was Grand Preceptor Le Van Thinh!"],
 ["kc", "| Ông là người *đỗ đầu* khoa thi đầu tiên của nước ta, thầy dạy của vua. | Thế mà bị kết tội hoá hổ hại vua, đày lên *miền núi*.", "He topped our country's very first royal exam and had taught the king. Yet he was convicted of turning into a tiger and exiled."],
 ["kc", "| Người *hoá hổ*? Ngày nay không ai tin nữa. | Nhiều nhà nghiên cứu cho rằng ông bị {vach}*oan*.", "A man into a tiger? Nobody believes it today. Many scholars think he was framed."],
 ["kc", "| Ở quê ông, Bắc Ninh, người ta tìm thấy một {da}*con rồng đá* rất lạ: | tự cắn vào thân mình.", "In his home village in Bac Ninh, people found a strange stone dragon, biting its own body."],
 ["kc", "| Bạn nghĩ đêm sương ấy, chuyện gì đã thật sự xảy ra?", "What do you think really happened in that fog?"]])

C(49, "Ông vua xuống ruộng đi cày", "The King Who Took the Plough", 7, 10, [W + "Lê_Hoàn", W + "Lễ_Tịch_điền"], "hoi", ["dong_que"], "VUA XUỐNG RUỘNG|ĐI CÀY?", [
 ["Bác nông dân", "Ơ… ông kia mặc {ding}*áo vua* mà… *đi cày*?", "Hey… that man's in royal robes and he's… ploughing?"],
 ["kc", "| Đúng là vua thật! | Mùa xuân năm 987, vua {trong}*Lê Hoàn* | xuống ruộng ở núi Đọi, nay thuộc Ninh Bình.", "It really was the king! In spring 987, King Le Hoan stepped into a field at Mount Doi, in today's Ninh Binh."],
 ["kc", "| Vị tướng từng {dao}*đánh tan* quân Tống, | giờ xắn quần, tay cầm cày, đi sau con trâu.", "The general who had crushed the Song army now rolled up his trousers and followed a buffalo."],
 ["kc", "| Bỗng lưỡi cày chạm phải cái gì: {nghien}*cạch*! | Bới lên… một {chuong}*hũ vàng*!", "Suddenly the plough hit something: clunk! He dug it up… a jar of gold!"],
 ["kc", "| Lần sau cày ở chỗ khác, lại được… *hũ bạc*! | Ruộng ấy được đặt tên là ruộng {lap}*Kim Ngân*, ruộng vàng bạc.", "Next time, in another field, a jar of silver! So people named them the Gold and Silver fields."],
 ["Vua Lê", "| Vàng này quý, nhưng *hạt lúa* còn quý hơn!", "This gold is precious, but rice is worth even more!"],
 ["kc", "| Lễ ấy gọi là *Tịch điền*: vua cày để khuyên dân chăm việc đồng áng. | Ngày nay, đầu xuân, dưới chân núi Đọi vẫn mở hội {reo}*cày ruộng*.", "It was the Tich dien rite: the king ploughed to encourage farming. The festival is still held at Mount Doi each spring."],
 ["kc", "| Bạn đã bao giờ thử cầm cày chưa?", "Have you ever tried a plough?"]], "Lời thoại của vua là lời kể minh hoạ, không phải trích sử.")

C(50, "Chiếc áo vua trao cho người khác", "She Gave the Royal Robe Away", 7, 10, [W + "Dương_Vân_Nga", W + "Lê_Hoàn"], "hung", [], "BÀ CỞI ÁO VUA|TRAO CHO AI?", [
 ["kc", "Vua mới {ding}*sáu tuổi*. | Giặc thì sắp đánh tới. | Một người mẹ phải chọn: *con mình*, hay *đất nước*?", "The king was only six. The enemy was coming. A mother had to choose: her son or her country?"],
 ["kc", "| Năm 979, vua Đinh bị ám hại. | Con trai nhỏ lên ngôi, thái hậu {trong}*Dương Vân Nga* lo việc nước.", "In 979 King Dinh was murdered. His little son took the throne, with Queen Mother Duong Van Nga beside him."],
 ["Lính báo tin", "| Bẩm! Quân Tống {ngua}*sắp vượt biên giới*!", "My lady! The Song army is about to cross the border!"],
 ["kc", "| Trước giờ ra trận, quân lính nói thẳng: | vua còn nhỏ, chúng tôi liều mình, | sau này *ai* biết cho?", "Before marching out, the soldiers said it plainly: the king is a child. If we risk our lives, who will ever know?"],
 ["kc", "| Tất cả cùng hô: xin tôn tướng {reo}*Lê Hoàn* làm vua!", "And all together: let General Le Hoan be king!"],
 ["kc", "| Bà lặng lẽ cầm chiếc *áo long bào*, | rồi tự tay {boom}*khoác lên vai* Lê Hoàn.", "Quietly she took the dragon robe and laid it on Le Hoan's shoulders with her own hands."],
 ["kc", "| Năm 981, Lê Hoàn đánh {phao}*tan* quân Tống. | Con bà mất ngai vàng, nhưng nước *không mất*.", "In 981 Le Hoan crushed the Song. Her son lost a throne, but the country was not lost."],
 ["kc", "| Nếu là bà, bạn có dám trao chiếc áo ấy không?", "In her place, would you dare give the robe away?"]])

C(51, "Tờ tiền giấy đầu tiên của nước ta", "Vietnam's First Paper Money", 7, 15, [W + "Hồ_Quý_Ly", W + "Thông_bảo_hội_sao"], "hoi", [], "TIỀN GIẤY|TỪ NĂM 1396?", [
 ["kc", "Đang tiêu tiền đồng, | bỗng vua bảo: đổi hết lấy… {boom}*giấy*!", "People were spending copper coins when the court said: swap them all for… paper!"],
 ["kc", "| Năm 1396, {trong}*Hồ Quý Ly* cho in tờ tiền giấy *đầu tiên* của nước ta.", "In 1396 Ho Quy Ly had our country's very first paper money printed."],
 ["kc", "| Mệnh giá nhỏ thì vẽ {bop}*rong biển*, sóng nước. | To hơn thì có rùa, lân, phượng. | Oách nhất là tờ một quan: {ding}*con rồng*!", "Small notes showed seaweed and waves. Bigger ones, a turtle, a unicorn, a phoenix. The grandest had a dragon!"],
 ["Bà bán hàng", "| Tờ giấy này mà mua được *cả thúng gạo* á?", "This bit of paper buys a whole basket of rice?"],
 ["kc", "| Tiền đồng thì phải nộp cho triều đình, | ai *giấu* sẽ bị phạt nặng. | Làm tiền giả thì… {dao}*mất đầu*!", "Coins had to be handed in; hide them and be punished. Forge a note and… lose your head!"],
 ["kc", "| Triều đình được đồng để đúc súng, đúc vũ khí. | Nhưng dân thì {truot}*không tin* giấy.", "The court got copper for guns and weapons. But people did not trust paper."],
 ["kc", "| Mười năm sau, nhà Hồ mất, tiền giấy cũng *mất luôn*.", "About ten years later the Ho fell, and the paper money vanished with it."],
 ["kc", "| Hoá ra, tiền sống được là nhờ {lap}*niềm tin*. | Bạn có dám cầm tờ tiền ấy không?", "It turns out money lives on trust. Would you have dared take that note?"]])

C(52, "Tân khoa là… con gái!", "The Top Scholar Was a Girl", 8, 5, ["https://baophapluat.vn/nu-trang-nguyen-duy-nhat-trong-lich-su-khoa-bang-viet-nam-post196190.html", E + "Nguy%E1%BB%85n_Th%E1%BB%8B_Du%E1%BB%87"], "hoi", [], "NGƯỜI ĐỖ ĐẦU|LÀ CON GÁI?!", [
 ["kc", "Vua mở tiệc mừng người đỗ đầu. | Nhìn kĩ… ủa, | *con gái*?!", "The king feasts the top scholar. He looks closer… wait, a girl?!"],
 ["kc", "| Thời xưa, con gái {go}*không được* đi thi. | Nhưng {ding}*Nguyễn Thị Duệ* mê học lắm.", "Long ago girls could not take exams. But Nguyen Thi Due loved learning."],
 ["kc", "| Chiến tranh loạn lạc, cả nhà theo nhà Mạc lên *Cao Bằng*. | Cô búi tóc, mặc áo nam, {bop}*đổi tên*, xin đi học.", "War drove her family to Cao Bang with the Mac. She tied up her hair, dressed as a boy, changed her name and went to school."],
 ["kc", "| Kì thi năm ấy, tương truyền cô {trong}*đỗ đầu*, | còn thầy dạy của cô thì… {truot}*đứng thứ hai*!", "That year, the story goes, she came first. Her own teacher came second!"],
 ["Vua Mạc", "| Tân khoa sao mà… mảnh mai thế?", "Why is our scholar so… slender?"],
 ["Nguyễn Thị Duệ", "| Thần xin chịu tội. *Thần là nữ*!", "Punish me, sire. I am a woman!"],
 ["kc", "| Cả triều nín thở. | Vua… {reo}*bật cười khen ngợi*, mời cô dạy học trong cung!", "The court held its breath. The king laughed, praised her, and asked her to teach in the palace!"],
 ["kc", "| Sau này, bà còn xin ruộng cho học trò nghèo, giúp chọn người tài. | Bà được coi là {ding}*nữ tiến sĩ đầu tiên* của nước ta.", "Later she won land for poor students and helped choose talent. She is seen as our first woman doctor of letters."],
 ["kc", "| Nếu ngày xưa bị cấm đi học, bạn có dám làm như cô không?", "If school were forbidden to you, would you dare do the same?"]], "Năm thi và chi tiết yến tiệc: các tư liệu chép không giống nhau.")

C(53, "Vì sao cậu chúa nhỏ cứ ốm mãi?", "Why the Little Lord Was Always Ill", 8, 9, [W + "Lê_Hữu_Trác", W + "Thượng_kinh_ký_sự"], "nho", [], "ĂN QUÁ NO|NÊN PHÁT ỐM?", [
 ["kc", "Cậu bé này ở {lap}*phủ chúa*, | ăn sơn hào hải vị, mặc toàn gấm vóc… | mà *ốm yếu* mãi. Vì sao?", "This boy lives in the lord's palace, with the finest food and silk… yet he's always ill. Why?"],
 ["kc", "| Bao nhiêu thầy thuốc bó tay. | Chúa Trịnh cho gọi {ding}*Lê Hữu Trác*, tức Hải Thượng Lãn Ông.", "Doctor after doctor gave up. Lord Trinh sent for Le Huu Trac, known as Hai Thuong Lan Ong."],
 ["kc", "| Ông đi qua hết cửa này đến cửa khác, | {bop}màn the, {bop}đệm gấm, {bop}nến thắp giữa ban ngày.", "He passed gate after gate: silk curtains, brocade cushions, candles burning in daytime."],
 ["kc", "| Bắt mạch xong, ông nói một câu *không ai ngờ*:", "He felt the pulse and said something nobody expected:"],
 ["Lê Hữu Trác", "| Vì ở trong màn che trướng phủ, *ăn quá no*, *mặc quá ấm*!", "Because he lives behind curtains, eats too much and dresses too warmly!"],
 ["kc", "| Ông khó xử lắm: chữa khỏi thì bị {truot}*giữ lại* làm quan, | mà ông chỉ mê núi rừng.", "He was torn: cure the boy and he'd be kept at court, while he only loved his mountains."],
 ["kc", "| Nhưng lương tâm thầy thuốc *thắng*. | Ông vẫn kê đơn {chuong}*đúng bệnh*.", "But a doctor's conscience won. He still wrote the right prescription."],
 ["kc", "| Ông để lại cả một bộ sách thuốc khổng lồ, | người đời gọi là {trong}*ông tổ nghề y* nước ta.", "He left a huge set of medical books, and people honour him as a father of Vietnamese medicine."],
 ["kc", "| Hôm nay bạn đã ra ngoài vận động chưa?", "Have you been outside to move today?"]])

C(54, "“Tiếng nước này như chim hót!”", "“They Speak Like Birds Singing!”", 8, 9, [W + "Alexandre_de_Rhodes", W + "Từ_điển_Việt–Bồ–La"], "hoi", ["song"], "TIẾNG VIỆT|NHƯ CHIM HÓT?", [
 ["kc", "Bốn trăm năm trước, | một ông Tây vừa xuống thuyền đã {truot}*ngơ ngác*:", "Four hundred years ago a European stepped off a ship and stood bewildered:"],
 ["Giáo sĩ", "| Họ đang nói chuyện… hay là *chim hót* vậy?", "Are they talking… or are those birds singing?"],
 ["kc", "| Ông là {ding}*A-lếch-xăng đờ Rốt*, một giáo sĩ người Pháp. | Tiếng Việt lên xuống sáu thanh, ông nghe mà… *chóng mặt*!", "He was Alexandre de Rhodes, a French missionary. Six rising and falling tones made him dizzy!"],
 ["Cậu bé", "| Ông ơi, {bop}*ma*, {bop}*má*, {bop}*mả*… khác nhau hết đó!", "Sir, ma, má, mả… they're all different!"],
 ["kc", "| Người dạy ông giỏi nhất lại là… {ding}*một cậu bé*. | Ông kể: chỉ ba tuần, ông đã phân biệt được các thanh.", "His best teacher was… a little boy. In three weeks, he wrote, he could tell the tones apart."],
 ["kc", "| Ông và nhiều giáo sĩ, cùng *người Việt*, | dùng chữ La-tinh {vach}*ghi lại* tiếng nói ấy, thêm dấu cho từng thanh.", "He and other missionaries, together with Vietnamese helpers, wrote the language in Latin letters with a mark for each tone."],
 ["kc", "| Năm 1651, cuốn từ điển {boom}*Việt – Bồ – La* được in ở Rô-ma.", "In 1651 a Vietnamese, Portuguese and Latin dictionary was printed in Rome."],
 ["kc", "| Mấy trăm năm sau, thứ chữ ấy thành {trong}*chữ Quốc ngữ*, | chữ bạn đang đọc trên màn hình *đây này*!", "Centuries later those letters became our national script, the very words on your screen!"],
 ["kc", "| Từ nào trong tiếng Việt khó dạy người nước ngoài nhất?", "Which Vietnamese word is hardest to teach a foreigner?"]])

C(55, "Tấm biển gỗ giữa biển khơi", "Wooden Markers in the Open Sea", 8, 22, [W + "Phạm_Hữu_Nhật", W + "Quần_đảo_Hoàng_Sa"], "dat", ["song"], "ÔNG MANG 10 TẤM GỖ|RA BIỂN LÀM GÌ?", [
 ["kc", "Đi thuyền ra giữa biển lớn, | mà hành lí lại là… {go}*mười tấm gỗ*?", "Sailing out into the open sea with… ten wooden boards?"],
 ["kc", "| Năm 1836, vua Minh Mạng giao việc cho thuỷ quân: | ra {trong}*Hoàng Sa*, đo đạc, vẽ bản đồ.", "In 1836 King Minh Mang gave the navy a task: sail to Hoang Sa, survey it and draw maps."],
 ["kc", "| Người chỉ huy là {ding}*Phạm Hữu Nhật*, quê đảo Lý Sơn.", "Their commander was Pham Huu Nhat, from Ly Son island."],
 ["kc", "| Sóng cao như {um}*mái nhà*, | thuyền gỗ bé như *vỏ trấu*.", "Waves as high as rooftops, a wooden boat as small as a husk."],
 ["Phạm Hữu Nhật", "| Tới đảo nào, *dựng mốc* đảo ấy!", "On every island we reach, we set a marker!"],
 ["kc", "| Mỗi tấm gỗ khắc rõ: {vach}*năm nào*, ai, | vâng lệnh vua ra Hoàng Sa đo đạc, *lưu dấu* để ghi nhớ.", "Each board was carved: the year, the man, sent by royal order to survey Hoang Sa, leaving this mark to be remembered."],
 ["kc", "| Chuyện ấy được chép lại trong *sử sách* triều Nguyễn, | giữ tới tận hôm nay.", "It was all written down in the Nguyen dynasty's records, kept to this day."],
 ["kc", "| Gần hai trăm năm trước, cha ông ta đã {reo}*có mặt* ở đó. | Bạn muốn nói gì với những người lính ấy?", "Nearly two hundred years ago, our forebears were there. What would you say to those sailors?"]], "Hoàng Sa và Trường Sa là của Việt Nam.")

C(56, "Đồng tiền La Mã ở miền Tây", "Roman Gold in the Mekong Delta", 6, 20, [W + "Óc_Eo", "https://vjol.info.vn/ncpt-hue/article/view/4315"], "dat", ["song"], "TIỀN LA MÃ|Ở AN GIANG?!", [
 ["kc", "Cày ruộng ở An Giang, | bỗng nhặt được… {chuong}*vàng của La Mã*!", "Working the fields of An Giang and turning up… Roman gold!"],
 ["kc", "| Khoan! La Mã cách miền Tây cả {truot}*chục nghìn cây số*. | Sao nó lại ở đây?", "Wait! Rome is some ten thousand kilometres away. How did it get here?"],
 ["Nhà khảo cổ", "| Trên này có hình *hoàng đế La Mã*!", "There's a Roman emperor on this!"],
 ["kc", "| Năm 1944, cuộc khai quật ở {ding}*Óc Eo* làm cả giới khảo cổ sửng sốt.", "In 1944 the dig at Oc Eo stunned archaeologists."],
 ["kc", "| Dưới lớp bùn là cả một {trong}*thành phố*: | kênh đào, nhà sàn, xưởng làm trang sức.", "Under the mud lay a whole city: canals, stilt houses, jewellery workshops."],
 ["kc", "| Gần hai nghìn năm trước, nơi này là cảng lớn của vương quốc {lap}*Phù Nam*.", "Nearly two thousand years ago this was a great port of the kingdom of Funan."],
 ["kc", "| Tàu từ Ấn Độ, từ Trung Hoa {um}*ghé vào*, | đổi vàng, ngọc, lụa, hương liệu.", "Ships from India and China called here to trade gold, gems, silk and spices."],
 ["kc", "| Đồng vàng ấy có lẽ đã qua tay {bop}*rất nhiều* lái buôn, | đi nửa vòng trái đất mới tới đây.", "That gold probably passed through many merchants' hands, half a world, before it got here."],
 ["kc", "| Nếu đào được nó, bạn nộp cho bảo tàng, hay… giữ lại?", "If you dug it up, would you give it to a museum… or keep it?"]])

C(57, "Bức tường gạch không thấy vữa", "The Brick Towers With No Mortar", 6, 19, [W + "Thánh_địa_Mỹ_Sơn"], "dat", ["con_trung_dem"], "GẠCH DÍNH NHAU|BẰNG GÌ?", [
 ["kc", "Hơn một nghìn năm, | tháp vẫn đứng. | Mà giữa các viên gạch… {truot}*không thấy vữa*!", "Over a thousand years, and the towers still stand. Yet between the bricks… no mortar to be seen!"],
 ["kc", "| Đây là {trong}*Mỹ Sơn*, thánh địa của người Chăm.", "This is My Son, the holy land of the Cham."],
 ["kc", "| Gạch khít tới mức… {cat}khó lách nổi *tờ giấy*!", "The bricks fit so tightly you can hardly slip in a sheet of paper!"],
 ["Nhà khảo cổ", "| Họ dán bằng cái gì mới được chứ?", "What on earth did they glue them with?"],
 ["kc", "| Người thì đoán là {bop}*nhựa cây* dầu rái. | Người lại bảo: họ {go}*mài* gạch khít vào nhau.", "Some say sap from the dipterocarp tree. Others say they ground the bricks to fit."],
 ["kc", "| Lạ hơn nữa: hoa văn được {coc}*khắc thẳng* lên tường, | *sau khi* xây xong!", "Stranger still: the patterns were carved straight into the wall, after it was built!"],
 ["kc", "| Năm 1969, bom đánh {boom}*sập* ngôi tháp đẹp nhất. | Thợ ngày nay dựng lại, và… vẫn phải {nghien}*học* người xưa.", "In 1969 bombs brought down the finest tower. Today's restorers still have to learn from the ancients."],
 ["kc", "| Đến giờ, bí quyết ấy vẫn còn *tranh cãi*. | Theo bạn, họ đã làm thế nào?", "To this day the secret is debated. How do you think they did it?"]])

C(58, "Cuốn phim 2 000 năm tuổi", "A Film 2,000 Years Old", 6, 14, [W + "Trống_đồng_Ngọc_Lũ", W + "Trống_đồng_Đông_Sơn"], "dat", ["dong_que"], "CUỐN PHIM|2 000 NĂM TUỔI", [
 ["kc", "Tổ tiên mình để lại một *cuốn phim*, | hơn hai nghìn năm tuổi. | Chiếu trên… {trong}*mặt trống đồng*!", "Our ancestors left us a film over two thousand years old. Shown on… a bronze drum!"],
 ["kc", "| Khoảng năm 1893, dân đắp đê ở Hà Nam đào trúng một vật {nghien}*nặng trịch*. | Đó là trống {ding}*Ngọc Lũ*.", "Around 1893, dyke builders in Ha Nam struck something very heavy. It was the Ngoc Lu drum."],
 ["kc", "| Bấm *phát* nhé! | Chính giữa là {lap}*mặt trời*, mười bốn tia.", "Press play! In the centre: the sun, with fourteen rays."],
 ["kc", "| Vòng ngoài: {bop}*chim* bay, {bop}*hươu* chạy, theo nhau một vòng.", "Around it: birds flying, deer running, all in one circle."],
 ["kc", "| Rồi có người {coc}giã gạo, {coc}cả nam cả nữ, | người đội mũ lông chim {reo}*nhảy múa*, | người đánh trống.", "Then people pounding rice, men and women, dancers in feather headdresses, drummers."],
 ["kc", "| Bên thân trống, thuyền chiến {um}*lướt sóng*, | có người cầm giáo, có cả… *con chó* đứng ở mũi!", "On the drum's side, war boats ride the waves, with spearmen and even… a dog at the bow!"],
 ["kc", "| Không có chữ viết, | mà ta vẫn *xem được* người xưa ăn, ở, vui chơi thế nào.", "With no writing, we can still watch how they ate, lived and played."],
 ["kc", "| Nếu khắc một chiếc trống về thời nay, bạn khắc cảnh gì?", "If you carved a drum about today, what would you put on it?"]])

C(59, "Quả lạ trôi trên biển", "Strange Fruit on the Sea", 6, 14, [W + "Mai_An_Tiêm"], "hoi", ["song"], "BỊ ĐÀY RA ĐẢO|VÌ MỘT CÂU NÓI", [
 ["kc", "Vì *một câu nói*, | cả nhà bị {boom}*đày ra đảo hoang*!", "One sentence, and the whole family was banished to a desert island!"],
 ["An Tiêm", "| Của biếu là của lo, của cho là của nợ!", "Gifts are only worries, favours are only debts!"],
 ["kc", "| Chuyện kể, vua Hùng nghe {ding}*Mai An Tiêm* nói thế thì *giận lắm*:", "The tale says King Hung was furious to hear Mai An Tiem say so:"],
 ["Vua Hùng", "| Giỏi thì *tự lo* lấy!", "If you're so clever, look after yourselves!"],
 ["kc", "| Trên đảo chỉ có {gio}cát và gió. | Một hôm, đàn chim nhả xuống mấy {bop}*hạt đen* lạ.", "On the island, only sand and wind. One day some birds dropped strange black seeds."],
 ["kc", "| Hạt nảy mầm, dây bò xanh bãi. | Quả to tròn, bổ ra… {chuong}*đỏ au*, ngọt lịm!", "They sprouted and covered the beach. Big round fruit, cut open… bright red and sweet!"],
 ["kc", "| An Tiêm {vach}*khắc tên* lên vỏ, thả xuống biển. | Thuyền buôn vớt được, tìm tới tận đảo {reo}*đổi gạo*, đổi vải.", "An Tiem carved his name on the rinds and set them afloat. Traders found them and came to swap rice and cloth."],
 ["kc", "| Quả trôi về tới kinh thành. | Vua nếm thử, *hối hận*, cho đón cả nhà về.", "One drifted to the capital. The king tasted it, felt sorry and called them home."],
 ["kc", "| Đó là quả {trong}*dưa hấu* của Tết nay. | Lạc ra đảo hoang, bạn mang theo gì?", "That's the watermelon of our Tet today. On a desert island, what would you bring?"]], "Truyện cổ tích Việt Nam.")

C(60, "Hai người phụ nữ và 65 toà thành", "Two Sisters, Sixty-Five Citadels", 6, 16, [W + "Hai_Bà_Trưng", W + "Khởi_nghĩa_Hai_Bà_Trưng"], "hung", [], "2 PHỤ NỮ|65 TOÀ THÀNH", [
 ["kc", "Hai chị em cưỡi {voi}*voi* ra trận. | Quan giặc sợ quá, | {truot}*cạo râu*, bỏ chạy về nước!", "Two sisters rode elephants into battle. The enemy governor shaved his beard and fled home!"],
 ["kc", "| Mùa xuân năm 40, đất nước nằm dưới ách nhà Hán. | Thái thú *Tô Định* tham lam, tàn bạo.", "Spring, the year 40. The land lay under Han rule, and Governor To Dinh was greedy and cruel."],
 ["Trưng Trắc", "| Đền nợ nước, trả thù nhà. *Đứng lên*!", "For our country, for our families: rise up!"],
 ["kc", "| Ở cửa sông Hát, {trong}*trống đồng* vang lên. | Người khắp nơi kéo về, có cả rất nhiều {ding}*nữ tướng*.", "At the mouth of the Hat river bronze drums rolled. People came from everywhere, among them many women generals."],
 ["kc", "| Mê Linh, Cổ Loa, Luy Lâu… {phao}*lần lượt vỡ*. | *Sáu mươi lăm* thành về tay nghĩa quân!", "Me Linh, Co Loa, Luy Lau… fell one by one. Sixty-five citadels in rebel hands!"],
 ["kc", "| Trưng Trắc {reo}*lên ngôi vua*: | người phụ nữ *đầu tiên* làm vua trong sử Việt.", "Trung Trac took the throne: the first woman to rule in Vietnamese history."],
 ["kc", "| Nền độc lập ấy chỉ kéo dài gần ba năm. | Nhưng nó khiến người sau tin rằng: *làm được*!", "That independence lasted barely three years. But it made those who followed believe: it can be done!"],
 ["kc", "| Nữ tướng nào trong sử Việt làm bạn nể nhất?", "Which woman warrior in our history do you admire most?"]])
