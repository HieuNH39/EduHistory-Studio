"""Kịch bản loạt "Sân khấu giấy" (Chuyện sử mở rộng, từ 24/12/2026).

Cú pháp một câu:  |  = cắt cảnh tại đây (cảnh thứ k ↔ hàm canh[k] trong san_khau/chuyen/<ma>.js)
                  *từ*  = chữ nhấn (to hơn, màu cam)      {tieng}  = tiếng động rơi đúng từ kế tiếp
Người nói "kc" = người kể chuyện. Mọi chi tiết đối chiếu nguồn ở `nguon`; truyền thuyết phải nói rõ "tương truyền/giai thoại"."""
S6, S7, S8, S9 = [f"Lịch sử và Địa lí {i}" for i in (6, 7, 8, 9)]
GC = "Phim giấy cắt 3D dựng bằng mã lập trình cùng trợ lí AI. Nhân vật là hình minh hoạ khái quát, không phải chân dung hay tư liệu."
C = {}
def chuyen(ma, ten, en, sach, bai, nguon, nhac, nen_am, loi, dich, ghi="", nhan=""):
    C[ma] = dict(ma=ma, ten=ten, en=en, sach=sach, bai=bai, nguon=nguon, nhac=nhac, nen_am=nen_am, loi=loi, dich=dich, ghi=(GC + " " + ghi).strip(), nhan=nhan)

chuyen("TT-13", "Trạng nguyên 13 tuổi và chú kiến", "The 13-Year-Old Laureate and the Ant", S7, "Bài 13. Đại Việt thời Trần (1226 – 1400)",
 ["https://baolamdong.vn/nguyen-hien-trang-nguyen-13-tuoi-tre-nhat-lich-su-viet-nam-397665.html", "https://ngoisao.vn/theo-dong-su-kien/ho-so-tu-lieu/trang-nguyen-nho-tuoi-nhat-trong-lich-su-viet-la-ai-d487429.html"], "vietnam-festival", ["dong_que"],
 [["kc", "Luồn sợi chỉ này | qua ruột một *con ốc xoắn*. | Cả triều đình… {truot}*bó tay*!"],
  ["kc", "| Tương truyền, đây là câu đố của sứ giả phương Bắc, thời nhà Trần."],
  ["Sứ giả", "| Không ai giải được sao?"],
  ["kc", "| Vua sực nhớ tới một người: | Nguyễn Hiền, {ding}Trạng nguyên khi mới *mười ba tuổi*. | Mà ông Trạng ấy đang… {bop}*thả diều* ở quê!"],
  ["Nguyễn Hiền", "| Dễ thôi! Buộc chỉ vào con *kiến càng*, | rồi bôi mỡ ở đầu bên kia!"],
  ["kc", "| Kiến ngửi thấy mùi mỡ, | bò một mạch xuyên ruột ốc, | kéo theo sợi chỉ. {chuong}*Xong!*"],
  ["kc", "| Sứ giả {boom}*tròn mắt*. | Đỗ đầu năm 1247, Nguyễn Hiền là Trạng nguyên *trẻ nhất* sử Việt."],
  ["kc", "| Còn bạn, mười ba tuổi, bạn đang làm gì?"]],
 ["Thread this string through a spiral shell. The whole court gave up!", "Legend says it was a riddle from a northern envoy, under the Tran dynasty.", "Can nobody solve it?", "The king remembered one person: Nguyen Hien, top laureate at just thirteen. And he was… flying a kite back home!", "Easy! Tie the thread to an ant, then smear fat at the other end!", "The ant smelled the fat, marched straight through the shell and pulled the thread along. Done!", "The envoy was stunned. Top of the 1247 exam, Nguyen Hien is Vietnam's youngest laureate ever.", "And you, what are you doing at thirteen?"], "Chuyện xâu chỉ qua vỏ ốc là giai thoại dân gian.")

chuyen("TT-14", "Cân voi bằng một chiếc thuyền", "Weighing an Elephant with a Boat", S7, "Bài 17. Đại Việt thời Lê sơ (1428 – 1527)",
 ["https://tuoitre.vn/lam-cach-nao-can-mot-con-ca-voi-190-tan-dang-boi-tren-bien-20191002145015029.htm", "https://vietnamnet.vn/trieu-dai-dau-tien-nao-dua-mon-toan-vao-noi-dung-thi-cu-2188569.html"], "vietnam-festival", ["song"],
 [["kc", "Đố bạn: | cân con *voi* này kiểu gì, | khi cái cân chỉ bé bằng {nghien}*bàn tay*?"],
  ["kc", "| Sứ nhà Minh mang đúng câu đố ấy | ra thách Trạng nguyên {ding}*Lương Thế Vinh*."],
  ["Sứ nhà Minh", "| Quan Trạng cân nổi không?"],
  ["kc", "| Ai cũng nín thở. | Ông chỉ mỉm cười, | rồi dắt voi… {um}*xuống thuyền*!"],
  ["kc", "| Thuyền chìm một đoạn. Ông {vach}*vạch* ngay một vạch sát mép nước."],
  ["kc", "| Voi lên bờ, | đá đổ xuống: {da}một hòn, {da}mười hòn, {da}*trăm hòn*… | tới khi thuyền chìm {chuong}*đúng vạch cũ*."],
  ["kc", "| Vậy là đá *nặng bằng voi*! | Cân từng hòn, cộng lại là xong."],
  ["kc", "| Sứ giả {boom}*há hốc mồm*. | Từ đó, dân gian gọi ông là {trong}*Trạng Lường*."],
  ["kc", "| Giai thoại thôi, nhưng mẹo này đúng vật lí đấy. | Còn bạn, bạn cân voi kiểu gì?"]],
 ["Quick puzzle: how do you weigh this elephant when the scale is only as big as your hand?", "A Ming envoy brought that very riddle to challenge laureate Luong The Vinh.", "Can you weigh it, sir?", "Everyone held their breath. He just smiled and led the elephant… onto a boat!", "The boat sank a little. He marked the waterline at once.", "Elephant off, stones on: one, ten, a hundred… until the boat sank to the very same mark.", "So the stones weigh as much as the elephant! Weigh each stone and add them up.", "The envoy's jaw dropped. From then on people called him the Measuring Laureate.", "It's only a folk tale, but the physics is right. How would you weigh an elephant?"], "Chuyện cân voi là giai thoại về Lương Thế Vinh.")

chuyen("TT-15", "Yết Kiêu – người đục thuyền giặc", "Yet Kieu, the Diver Who Sank Ships", S7, "Bài 14. Ba lần kháng chiến chống quân xâm lược Mông – Nguyên",
 ["https://baophapluat.vn/nghe-thuat-quan-su-cua-cha-ong-ky-5-chuyen-ve-ngu-ho-tuong-cua-hung-dao-vuong-tran-quoc-tuan-post357534.html", "https://lsvn.vn/danh-tuong-yet-kieu-va-nhung-dieu-it-nguoi-biet-a3361.html"], "imperial-grandeur", ["song", "con_trung_dem"],
 [["kc", "Từng chiếc thuyền giặc | cứ thế {go}*chìm xuống*. | Mà không thấy một ai tấn công!"],
  ["kc", "| Thủ phạm ở ngay {boom}*bên dưới*. | Yết Kiêu, gia tướng của Trần Hưng Đạo. Tương truyền, ông lặn dưới nước giỏi như đi trên cạn."],
  ["kc", "| Đêm xuống, ông cầm dùi sắt, | lặn tới đáy thuyền quân Nguyên, | đục… {coc}*cộc*, {coc}*cộc*, {coc}*cộc*! | Nước ộc vào, giặc vẫn không hiểu vì sao."],
  ["kc", "| Cho tới một đêm… {truot}*sa lưới*!"],
  ["Tướng giặc", "| Nước ngươi có mấy kẻ lặn giỏi thế này?"],
  ["Yết Kiêu", "| Nhiều vô kể! Thả ta ra, ta dẫn đi bắt!"],
  ["kc", "| Giặc mừng quýnh, | chở ông ra giữa sông. | Và… {um}*ùm*! | Biến mất."],
  ["kc", "| Ông về với quân ta, | và thuyền giặc lại… {go}*chìm tiếp*. | Bạn chấm cú lừa này mấy điểm?"]],
 ["One by one, enemy ships just sank. And nobody could see an attacker!", "The culprit was right below. Yet Kieu, retainer of Tran Hung Dao. Legend says he moved in water as easily as on land.", "At night he took an iron awl, dived under the Yuan ships and drilled: tock, tock, tock! Water gushed in, and the enemy never knew why.", "Until one night… caught in a net!", "How many divers like you are there?", "Countless! Let me go and I'll lead you to them!", "Delighted, they rowed him out to mid-river. And… splash! Gone.", "He returned to our army, and the ships went on sinking. How would you rate that trick?"], "Chuyện đục thuyền, sa lưới là truyền thuyết dân gian về Yết Kiêu.")

chuyen("TT-16", "Vua Đầm Đêm", "The King of the Night Marsh", S6, "Bài 16. Các cuộc khởi nghĩa tiêu biểu giành độc lập trước thế kỉ X",
 ["https://znews.vn/10-tran-thuy-chien-vang-danh-su-viet-khien-quan-thu-kinh-hon-bat-via-post919180.html", "https://vnreview.vn/threads/trieu-viet-vuong-da-dung-cach-gi-danh-tan-quan-luong.51114/"], "imperial-grandeur", ["song", "con_trung_dem"],
 [["kc", "Ban ngày, đầm lầy này *không một bóng người*. | Ban đêm, nó {boom}*nuốt chửng* cả đội quân!"],
  ["kc", "| Thế kỉ sáu, quân Lương tràn vào nước Vạn Xuân. | Lý Bí trao quyền chỉ huy cho {trong}*Triệu Quang Phục*."],
  ["kc", "| Quân ít, đánh sao đây? | Ông rút vào đầm Dạ Trạch: | lau sậy ngút đầu, bùn lầy, | chỉ thuyền độc mộc mới lọt."],
  ["Triệu Quang Phục", "| Ban ngày, tắt hết khói lửa! | Đêm xuống, *ta đánh*!"],
  ["kc", "| Đêm nào giặc cũng bị {lua}*đánh úp*. | Sáng ra thì… chẳng thấy ai. | Dân gọi ông là *Dạ Trạch Vương*, vua Đầm Đêm."],
  ["kc", "| Năm 550, vua Đầm Đêm {tru}*phản công*, | đánh tan quân Lương. | Không cần quân đông, chỉ cần hiểu đất của mình."],
  ["kc", "| Theo bạn, vũ khí mạnh nhất của ông là gì?"]],
 ["By day, this marsh was empty. By night, it swallowed an army!", "In the 6th century, Liang troops poured into Van Xuan. Ly Bi handed command to Trieu Quang Phuc.", "Outnumbered, how could he fight? He withdrew into Da Trach marsh: towering reeds, deep mud, only dugout canoes could slip through.", "By day, no smoke, no fire! At night, we strike!", "Every night the enemy was raided. Every morning, nobody in sight. People called him Da Trach Vuong, King of the Night Marsh.", "In 550 the Night King struck back and crushed the Liang. No need for numbers, just know your own land.", "What do you think was his strongest weapon?"])

chuyen("TT-17", "Người Việt chế súng thần cơ", "The Vietnamese Who Built Fire Cannons", S7, "Bài 15. Nước Đại Ngu thời Hồ (1400 – 1407)",
 ["https://daibieunhandan.vn/nha-ky-nghe-nha-van-ho-nguyen-trung-10014451.html", "https://viettimes.vn/luc-tim-trong-minh-thuc-luc-ky-ii-giac-mong-cua-ong-gia-nguoi-nam-post142612.html"], "lost-memories", ["cung_dien"],
 [["kc", "Quân Minh bắt được ông, | rồi… {boom}*cúng ông* như cúng thần súng! | Ông là ai?"],
  ["kc", "| Đầu thế kỉ mười lăm, giặc Minh sắp đánh sang. | Con trai cả của Hồ Quý Ly bước ra:"],
  ["Hồ Nguyên Trừng", "| Thần không sợ đánh, chỉ sợ lòng dân *không theo*!"],
  ["kc", "| Đó là {ding}*Hồ Nguyên Trừng*, | một kĩ sư thứ thiệt: | đóng thuyền chiến, | đúc súng thần cơ… {phao}*đoàng*!"],
  ["kc", "| Nhưng đúng như ông lo. Lòng dân không theo, | năm 1407, nhà Hồ {go}*sụp đổ*."],
  ["kc", "| Ông bị giải sang Trung Quốc. | Nhà Minh nể tài, giao cho ông chế súng. | Lê Quý Đôn chép: mỗi lần tế súng, quân Minh đều *tế ông*."],
  ["kc", "| Tuổi già nơi đất khách, | ông viết sách, kể chuyện… *quê nhà*."],
  ["kc", "| Súng mạnh hay lòng dân mạnh, bạn chọn gì?"]],
 ["The Ming captured him, then honoured him like the god of guns! Who was he?", "Early 15th century, the Ming were about to invade. Ho Quy Ly's eldest son stepped forward:", "I do not fear battle, only that the people will not follow!", "This was Ho Nguyen Trung, a true engineer: he built warships and cast firearms… boom!", "But his fear came true. The people did not follow, and in 1407 the Ho fell.", "He was taken to China. The Ming admired his talent and had him make guns. Le Quy Don wrote that they honoured him at every gun ceremony.", "Old and far away, he wrote a book of stories… about home.", "Strong guns or the people's hearts: which would you choose?"])

chuyen("TT-18", "Cô gái hái dâu trị nước", "The Mulberry Girl Who Ran a Kingdom", S7, "Bài 11. Nhà Lý xây dựng và phát triển đất nước (1009 – 1225)",
 ["https://nhandan.vn/hoang-thai-hau-y-lan-post467406.html", "https://daidoanket.vn/thai-hau-y-lan-nguoi-phu-nu-vi-dai-10153525.html"], "vietnam-festival", ["dong_que"],
 [["kc", "Vua đi qua, cả làng {reo}*ùa ra* xem. | Chỉ một cô gái… {truot}*không thèm nhìn*."],
  ["Vua Lý Thánh Tông", "| Sao nàng không ra xem?"],
  ["kc", "| Tương truyền, cô mải hái dâu, đứng tựa gốc lan. | Vua mến cô gái thông minh, đón vào cung, gọi là {ding}*Ỷ Lan*: tựa gốc lan."],
  ["kc", "| Năm 1069, vua đi đánh Chiêm Thành, | giao *cả đất nước* cho nàng."],
  ["kc", "| Vua đánh mãi không thắng, | chán nản quay về. | Dọc đường, dân khen nức nở: nhờ bà Ỷ Lan, nước yên, *dân no*!"],
  ["Vua Lý Thánh Tông", "| Nàng làm được thế, lẽ nào ta chịu thua?"],
  ["kc", "| Vua {ngua}*quay ngựa*, | đánh tiếp, và {tru}*thắng*!"],
  ["kc", "| Một cô gái hái dâu, trị cả một đất nước. | Bạn còn biết người phụ nữ nào giỏi như thế trong sử Việt?"]],
 ["The king passed by and the whole village rushed out. Only one girl… didn't even look.", "Why don't you come and see?", "Legend says she was busy picking mulberry leaves, leaning on an orchid tree. Charmed by her wit, the king took her to the palace and named her Y Lan, 'leaning on the orchid'.", "In 1069 the king went to war with Champa and left the whole country to her.", "He couldn't win and turned back, dejected. On the road people were full of praise: thanks to Lady Y Lan, the land is at peace and well fed!", "If she can do that, how can I give up?", "He turned his horse around, fought on, and won!", "A mulberry girl ran a kingdom. Which other great women in Vietnamese history do you know?"], "Chuyện gặp gỡ bên gốc lan được kể theo sử cũ và truyền thuyết.")

chuyen("TT-19", "Đội quân ngủ quên 2 000 năm", "The Army That Slept for 2,000 Years", S6, "Bài 9. Trung Quốc cổ đại",
 ["https://liverpoolmuseums.org.uk/stories/top-10-facts-about-terracotta-warriors", "https://www.nationalgeographic.com/history/history-magazine/article/china-terra-cotta-warriors-made-by-army-artisans", "https://en.wikipedia.org/wiki/Terracotta_Army"], "atlas-vietnam", ["hang_dong"],
 [["kc", "Đang {dao}đào giếng, | bác nông dân đào trúng… {boom}*một cái đầu*!"],
  ["kc", "| Tháng 3 năm 1974, gần Tây An, Trung Quốc. | Đào tiếp… thêm một người, | mười người, | {trong}cả một *đội quân*!"],
  ["kc", "| Khoảng *tám nghìn* chiến binh đất nung, | đứng gác cho Tần Thuỷ Hoàng hơn hai nghìn năm."],
  ["kc", "| Mỗi người một khuôn mặt, | một kiểu tóc. | Và ngày xưa, họ… {lap}*có màu*, rực rỡ!"],
  ["kc", "| Nhưng vừa đào lên, gặp không khí khô, | lớp sơn có thể {gio}*bong* chỉ sau vài phút."],
  ["kc", "| Thế nên hàng nghìn chiến binh vẫn được để yên dưới đất, | chờ công nghệ của… *thế hệ bạn*."],
  ["kc", "| Nếu là bạn: đào tiếp, hay chờ?"]],
 ["While digging a well, a farmer struck… a head!", "March 1974, near Xi'an, China. They dug on: another man, ten men, a whole army!", "Some 8,000 terracotta warriors, guarding Emperor Qin Shi Huang for over two thousand years.", "Each has his own face and hairstyle. And long ago they were in full colour!", "But once dug up, in dry air, the paint can flake off within minutes.", "So thousands of warriors are still left underground, waiting for the technology of… your generation.", "Your call: keep digging, or wait?"])

chuyen("TT-20", "Phiến đá giải mã Ai Cập", "The Stone That Unlocked Egypt", S6, "Bài 7. Ai Cập và Lưỡng Hà cổ đại",
 ["https://www.smithsonianmag.com/history/rosetta-stone-hieroglyphs-champollion-decipherment-egypt-180980834/", "https://www.nationalgeographic.com/history/article/how-the-rosetta-stone-unlocked-the-secrets-of-ancient-civilizations", "https://www.livescience.com/60154-rosetta-stone.html"], "atlas-vietnam", ["gio"],
 [["kc", "Hơn một nghìn năm, không ai trên đời đọc được *những chữ này*. | Cho tới khi có người đào trúng… {boom}*một hòn đá*!"],
  ["kc", "| Năm 1799, lính Pháp tìm thấy nó ở Rô-dét-ta, Ai Cập. | Một nội dung, khắc bằng *ba kiểu chữ*: | {bop}chữ tượng hình, {bop}chữ bình dân, {bop}và chữ Hi Lạp cổ. | Khoan! Chữ Hi Lạp thì… {chuong}*đọc được*!"],
  ["kc", "| Cả châu Âu lao vào giải mã. {tich}Hai mươi ba năm trôi qua. | Năm 1822, học giả Pháp Săm-pô-li-ông bỗng {vut}*bật dậy*:"],
  ["Săm-pô-li-ông", "| Em tìm ra rồi!"],
  ["kc", "| Người ta kể rằng, anh chạy đi báo cho anh trai, hét xong… {bich}*ngất xỉu*!"],
  ["kc", "| Từ đó, những bức tường Ai Cập {lap}bắt đầu *kể chuyện*."],
  ["kc", "| Nếu đọc được một bí mật cổ xưa, bạn muốn đọc gì?"]],
 ["For over a thousand years nobody on Earth could read these signs. Until someone dug up… a stone!", "In 1799 French soldiers found it at Rosetta, Egypt. One text in three scripts: hieroglyphs, everyday script and ancient Greek. Wait! Greek… we can read!", "All Europe raced to crack it. Twenty-three years went by. In 1822 the French scholar Champollion suddenly jumped up:", "I've got it!", "They say he ran to tell his brother, shouted, and… fainted!", "Since then, the walls of Egypt have been telling their stories.", "If you could read one ancient secret, what would it be?"], "Chi tiết ngất xỉu được kể lại qua gia đình nhà nghiên cứu.")

chuyen("TT-21", "Bí mật trong mũ công chúa", "The Secret in the Princess's Crown", S6, "Bài 9. Trung Quốc cổ đại",
 ["https://www.britishmuseum.org/collection/object/A_1907-1111-73", "https://dsr.nii.ac.jp/rarebook/03/"], "imperial-grandeur", ["gio"],
 [["kc", "Một vụ {boom}*buôn lậu* thời cổ đại, | giấu ngay trong *mũ công chúa*!"],
  ["kc", "| Ngày xưa, tơ lụa là bí mật của Trung Quốc. | Mang trứng tằm ra nước ngoài? {sai}*Cấm*!"],
  ["kc", "| Truyền thuyết kể, có nàng công chúa sắp gả sang xứ Khô-tan, nơi *chưa hề có lụa*."],
  ["Công chúa", "| Không có lụa? Ta mặc gì đây!"],
  ["kc", "| Thế là nàng giấu {bop}trứng tằm, {bop}hạt dâu, | vào chiếc {chuong}*mũ cao*."],
  ["kc", "| Tới cửa ải, lính {luc}*lục tung* hành lí… | nhưng ai dám khám *đầu công chúa*?"],
  ["kc", "| Nàng đi qua. | Và nghề tơ lụa {lap}*nở rộ* giữa sa mạc."],
  ["kc", "| Chuyện còn vẽ trên một tấm gỗ cổ, nay ở Bảo tàng Anh. | Bạn thấy nàng thông minh, hay liều?"]],
 ["An ancient smuggling case, hidden right inside a princess's crown!", "Long ago, silk was China's secret. Take silkworm eggs abroad? Forbidden!", "Legend tells of a princess about to marry into Khotan, a land with no silk at all.", "No silk? What will I wear!", "So she hid silkworm eggs and mulberry seeds in her tall crown.", "At the border, guards turned the luggage upside down… but who dares search a princess's head?", "She walked through. And silk-making blossomed in the desert.", "The tale is painted on an old wooden panel, now in the British Museum. Clever, or reckless?"], "Đây là truyền thuyết về vương quốc Khô-tan, do nhà sư Huyền Trang ghi lại.")

chuyen("TT-22", "Đêm Giáng sinh im tiếng súng", "The Christmas the Guns Fell Silent", S8, "Bài 12. Chiến tranh thế giới thứ nhất (1914 – 1918) và Cách mạng tháng Mười Nga năm 1917",
 ["https://www.iwm.org.uk/history/the-real-story-of-the-christmas-truce", "https://www.worldhistory.org/The_Christmas_Truce/", "https://www.nam.ac.uk/explore/christmas-ww1"], "lost-memories", ["gio"],
 [["kc", "Đêm nay, họ là {boom}*kẻ thù*. | Sáng mai, họ sẽ *đá bóng* cùng nhau! | Chuyện có thật, Giáng sinh năm 1914."],
  ["kc", "| Chiến tranh thế giới thứ nhất. | Lính Anh và lính Đức nằm trong chiến hào, có nơi chỉ cách nhau *vài chục mét*."],
  ["kc", "| Bỗng… phía quân Đức, {lap}một cây thông *sáng nến*. | {lap}Rồi cây thứ hai, | rồi… *tiếng hát*."],
  ["Lính Đức", "| Giáng sinh vui vẻ, các bạn Anh!"],
  ["kc", "| Lính Anh ngơ ngác, | rồi cũng hát đáp lại."],
  ["kc", "| Sáng hôm sau, một người {gio}*bước ra*. Không ai bắn. | Rồi họ {reo}*ùa ra*, | bắt tay, đổi quà, | có nơi còn {bop}*đá bóng*!"],
  ["kc", "| Không vị tướng nào ra lệnh. Những người lính *tự ngừng bắn*."],
  ["kc", "| Nhưng chỉ ít ngày sau, {phao}tiếng súng lại vang. Chiến tranh kéo dài thêm gần bốn năm."],
  ["kc", "| Nếu có mặt đêm ấy, bạn sẽ tặng gì cho người *bên kia*?"]],
 ["Tonight they are enemies. Tomorrow morning they'll play football together! A true story: Christmas 1914.", "The First World War. British and German soldiers lay in trenches, in places just dozens of metres apart.", "Then… on the German side, a fir tree lit with candles. Then a second. Then… singing.", "Merry Christmas, Englishmen!", "The British stared, then sang back.", "Next morning, one man stepped out. Nobody fired. Then they poured out, shook hands, swapped gifts, and in places even played football!", "No general ordered it. The soldiers stopped shooting by themselves.", "But within days the guns were back. The war went on for almost four more years.", "If you'd been there that night, what would you give the other side?"])

chuyen("TT-23", "Vị khách rơi xuống ruộng khoai", "The Visitor Who Fell into a Potato Field", S9, "Bài 10. Liên Xô và Đông Âu từ năm 1945 đến năm 1991",
 ["https://www.esa.int/About_Us/ESA_history/50_years_of_humans_in_space/The_flight_of_Vostok_1", "https://www.rferl.org/a/3553827.html", "https://www.irishtimes.com/life-and-style/people/the-man-who-fell-to-earth-1.567958"], "atlas-vietnam", ["dong_que"],
 [["kc", "Hai bà cháu đang trồng khoai, | bỗng từ trên trời… {boom}rơi xuống *một người*!"],
  ["kc", "| Áo cam, mũ trắng to đùng. | Bà sợ quá, định *bỏ chạy*!"],
  ["Bà nông dân", "| Anh từ vũ trụ xuống đấy à?"],
  ["Ga-ga-rin", "| Vâng! Nhưng đừng sợ, cháu là người Liên Xô!"],
  ["kc", "| Đó là {ding}*Ga-ga-rin*, ngày 12 tháng 4 năm 1961, người đầu tiên bay vào vũ trụ."],
  ["kc", "| Chưa đầy hai tiếng trước, anh còn ngồi trên bệ phóng. {phong}*Phóng*! | Một vòng quanh Trái Đất, | rồi lao về. | Ở độ cao khoảng bảy ki-lô-mét, anh {vut}*bật khỏi tàu*, | bung dù, và đáp trúng ruộng khoai!"],
  ["kc", "| Cả chuyến đi: khoảng *108 phút*. Chỉ dài bằng một bộ phim!"],
  ["kc", "| Gặp người rơi từ trên trời xuống, bạn hỏi gì đầu tiên?"]],
 ["A grandmother and girl were planting potatoes when, out of the sky… a man fell down!", "Orange suit, huge white helmet. Grandma was so scared she wanted to run!", "Have you come from outer space?", "Yes! But don't be afraid, I'm a Soviet like you!", "This was Gagarin, 12 April 1961, the first human in space.", "Less than two hours earlier he was still on the launch pad. Lift-off! Once around the Earth, then plunging home. About seven kilometres up he ejected, opened his parachute, and landed right by a potato field!", "The whole trip: about 108 minutes. As long as a film!", "If someone fell from the sky, what would you ask first?"])

chuyen("TT-24", "Cừu, vịt, gà: ba phi hành khách đầu tiên", "Sheep, Duck, Rooster: First to Fly", S8, "Bài 13. Sự phát triển của khoa học, kĩ thuật, văn học, nghệ thuật trong các thế kỉ XVIII – XIX",
 ["https://en.chateauversailles.fr/discover/history/key-dates/first-hot-air-balloon-flight", "https://www.space.com/16595-montgolfiers-first-balloon-flight.html", "https://www.guinnessworldrecords.com/world-records/first-living-creatures-to-take-flight-in-a-man-made-craft"], "atlas-vietnam", ["gio"],
 [["kc", "Hành khách đầu tiên bay bằng khí cầu… *không phải* con người. | Mà là {bop}một con *cừu*, {bop}một con *vịt*, {bop}và một con *gà trống*!"],
  ["kc", "| Năm 1783, anh em Mông-gôn-phi-ê ở Pháp làm ra khí cầu bay bằng khí nóng. | Nhưng trên kia có thở được không? *Chẳng ai biết*!"],
  ["Vua Pháp", "| Cho tù nhân bay thử đi!"],
  ["Mông-gôn-phi-ê", "| Ấy, để thú vật đi trước ạ!"],
  ["kc", "| Cung điện Véc-xai, {reo}đông nghịt người. | Ba, hai, một… {phong}*bay*!"],
  ["kc", "| Tám phút trên trời, hơn ba ki-lô-mét, | rồi… {bich}*bịch*! Đáp xuống rừng. | Cả ba vẫn *an toàn*!"],
  ["kc", "| Chỉ hai tháng sau, con người {gio}cũng *bay* theo."],
  ["kc", "| Nếu còn một chỗ trống trên khí cầu, bạn có dám lên không?"]],
 ["The first balloon passengers… weren't human. They were a sheep, a duck and a rooster!", "In 1783 France's Montgolfier brothers built a hot-air balloon. But could you breathe up there? Nobody knew!", "Send some prisoners up!", "Oh no, let the animals go first!", "The palace of Versailles, packed with people. Three, two, one… lift-off!", "Eight minutes in the sky, over three kilometres, then… thud! Down in the woods. All three were safe!", "Just two months later, humans flew too.", "If there were one free spot on the balloon, would you dare?"])
