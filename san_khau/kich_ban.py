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

# ================================================================= đợt 2 (25/12/2026)
TD = "Lời thoại nhân vật là phần dựng lại cho sinh động."
chuyen("TT-25", "Hươu cao cổ hoá… kì lân", "The Giraffe Who Became a Unicorn", S7, "Bài 4. Trung Quốc từ thế kỉ III TCN đến giữa thế kỉ XIX",
 ["https://metmuseum.org/art/collection/search/51649", "https://www.smithsonianmag.com/smart-news/peculiar-story-giraffes-medieval-china-180963737/", "https://www.sciencenews.org/blog/wild-things/giraffes-sailed-medieval-china"], "imperial-grandeur", ["cung_dien"],
 [["kc", "Cả triều đình {boom}*làm thơ ca ngợi*… | một con *hươu cao cổ*! | Chuyện gì vậy?"],
  ["kc", "| Năm 1414, vua xứ Ben-gan gửi tặng hoàng đế nhà Minh | một con vật *chưa ai từng thấy*."],
  ["Quan nhà Minh", "| Cổ dài, chân hươu, lại có sừng! Là {ding}*kì lân*!"],
  ["kc", "| Kì lân là thần thú trong truyền thuyết, | chỉ xuất hiện khi… vua {lap}*tài giỏi*."],
  ["Hoàng đế nhà Minh", "| Ồ, thế thì… *chuẩn rồi*!"],
  ["kc", "| Quan lại thi nhau viết thơ chúc mừng. | Con vật còn được *vẽ tranh*, nhiều bản nay vẫn còn."],
  ["kc", "| Nó đến từ tận *châu Phi*, | vượt cả Ấn Độ Dương, | đúng thời Trịnh Hoà dẫn {trong}*hạm đội khổng lồ* đi biển xa."],
  ["kc", "| Con vật nào lần đầu nhìn thấy làm bạn *sốc* nhất?"]],
 ["A whole court wrote poems praising… a giraffe! What happened?", "In 1414, the king of Bengal sent the Ming emperor an animal nobody there had ever seen.", "Long neck, deer legs, and horns! It's a qilin!", "The qilin is a mythical beast that only appears when the ruler is… brilliant.", "Oh, well then… that must be right!", "Officials raced to write congratulations. The animal was painted too, and many copies survive.", "It came all the way from Africa, across the Indian Ocean, in the age when Zheng He led giant fleets overseas.", "Which animal shocked you most the first time you saw it?"], TD)

chuyen("TT-26", "Muốn dân ăn khoai? Hãy cấm họ!", "The Forbidden Potatoes", S8, "Bài 2. Cách mạng tư sản Pháp cuối thế kỉ XVIII",
 ["https://www.nationalgeographic.com/history/article/potato-history-france-western-europe", "https://en.wikipedia.org/wiki/Antoine-Augustin_Parmentier", "https://en.chateauversailles.fr/discover/history/great-characters/antoine-augustin-parmentier"], "vietnam-festival", ["dong_que"],
 [["kc", "Muốn cả nước ăn khoai tây? | Đừng mời. | Hãy… {sai}*cấm* họ lấy!"],
  ["kc", "| Thế kỉ mười tám, nhiều người Pháp chê khoai tây: | đồ cho… {truot}*lợn ăn*!"],
  ["kc", "| Dược sĩ {ding}*Pác-măng-chi-ê* thì khác. | Hồi làm tù binh, ông từng sống nhờ khoai tây."],
  ["Pác-măng-chi-ê", "| Tâu bệ hạ, xin cho thần một mảnh ruộng!"],
  ["kc", "| Tương truyền, ban ngày, lính {dao}*gác kín* ruộng khoai. | Dân tò mò: chắc phải *quý lắm*! | Đêm xuống, lính rút hết, | và dân… {gio}*lẻn vào đào trộm*!"],
  ["kc", "| Trúng kế! | Khoai tây {bop}*mọc khắp nơi*."],
  ["kc", "| Mẹo lính gác có thể chỉ là giai thoại. | Nhưng món khoai nghiền Pháp *mang tên ông* là có thật."],
  ["kc", "| Càng cấm càng thích. Bạn từng bị thế chưa?"]],
 ["Want a whole country to eat potatoes? Don't invite them. Forbid them!", "In the 18th century many French people sneered at potatoes: food for pigs!", "The pharmacist Parmentier disagreed. As a prisoner of war he had lived on potatoes.", "Your Majesty, please grant me a field!", "Legend says that by day guards surrounded the potato field. People wondered: it must be precious! At night the guards left, and people… sneaked in to steal them!", "It worked! Potatoes spread everywhere.", "The guard trick may be just a tale. But the French potato dish that bears his name is real.", "Forbidden things are tempting. Has that ever happened to you?"], "Mẹo cho lính gác ruộng khoai là giai thoại. " + TD)

chuyen("TT-27", "Bị giáo đâm vẫn ngồi đan sọt", "The Basket Weaver Who Felt No Spear", S7, "Bài 14. Ba lần kháng chiến chống quân xâm lược Mông – Nguyên",
 ["https://mekongasean.vn/ve-phu-ung-nghe-chuyen-ke-ve-danh-tuong-pham-ngu-lao-va-nhung-di-tich-54281.html", "https://vi.wikipedia.org/wiki/Ph%E1%BA%A1m_Ng%C5%A9_L%C3%A3o"], "vietnam-festival", ["dong_que"],
 [["kc", "Bị giáo chọc vào đùi, | chàng trai này vẫn… {truot}*ngồi đan sọt*!"],
  ["kc", "| Thời Trần, đoàn quân của Hưng Đạo Vương đi qua làng Phù Ủng. | Lính hô {trong}*tránh đường*! | Chàng không nhúc nhích."],
  ["Lính nhà Trần", "| Này! Có nghe thấy không?"],
  ["kc", "| Tương truyền, lính lấy giáo {vach}*đâm vào đùi*, | chàng vẫn không hay biết."],
  ["Phạm Ngũ Lão", "| Ấy chết! Tôi mải nghĩ một câu trong *binh thư*."],
  ["kc", "| Hỏi phép dùng binh, chàng đáp {ding}*vanh vách*. | Hưng Đạo Vương mừng quá, mời luôn về kinh."],
  ["kc", "| Chàng đan sọt ấy là {boom}*Phạm Ngũ Lão*, | sau thành danh tướng đánh quân Nguyên."],
  ["kc", "| Lần gần nhất bạn mải mê đến quên cả trời đất là khi nào?"]],
 ["Poked in the thigh with a spear, this young man just kept… weaving his basket!", "Under the Tran, Prince Hung Dao's troops passed through Phu Ung village. Soldiers shouted: make way! He did not move.", "Hey! Can't you hear?", "Legend says a soldier jabbed his thigh with a spear, and he still did not notice.", "Oh dear! I was lost in a line from a book of war.", "Asked about strategy, he answered perfectly. The prince was delighted and took him to the capital.", "That basket weaver was Pham Ngu Lao, later a famous general against the Yuan.", "When were you last so absorbed that you forgot the whole world?"], "Chuyện giáo đâm vào đùi là giai thoại. " + TD)

chuyen("TT-28", "Phố đông nghịt mà chỉ có hai người", "Only Two People on a Crowded Street", S7, "Bài 13. Đại Việt thời Trần (1226 – 1400)",
 ["https://baophapluat.vn/giai-thoai-quan-trang-dau-tri-ca-trieu-dinh-phuong-bac-post179335.html", "https://plo.vn/cau-be-xau-xi-thanh-luong-quoc-trang-nguyen-post388040.html"], "imperial-grandeur", ["cung_dien"],
 [["kc", "Vua Nguyên hỏi: | mỗi ngày có *bao nhiêu người* đi trên phố kinh đô? | Đáp án là… {boom}*hai*!"],
  ["kc", "| Người trả lời là Trạng nguyên nước Việt, {ding}*Mạc Đĩnh Chi*, | đang đi sứ nhà Nguyên."],
  ["Vua Nguyên", "| Phố đông nghịt, sao chỉ có hai?"],
  ["Mạc Đĩnh Chi", "| Tâu, một người vì *danh*, | một người vì *lợi*!"],
  ["kc", "| Ai ra đường mà chẳng vì một trong hai. | Cả triều đình… {truot}*cứng họng*."],
  ["kc", "| Trước đó, ông tới cửa ải muộn, cửa đóng im ỉm. | Quan gác ra một vế đối {tich}*hóc búa*. | Ông đáp ngay, | và… {chuong}*cửa mở*!"],
  ["kc", "| Tương truyền, vua Nguyên phục tài, phong ông là {trong}*Lưỡng quốc Trạng nguyên*."],
  ["kc", "| Theo bạn, trên phố còn có người thứ ba đi vì điều gì?"]],
 ["The Yuan emperor asked: how many people walk the capital's streets each day? The answer: two!", "The man who answered was the Vietnamese laureate Mac Dinh Chi, on a mission to the Yuan court.", "The streets are packed. How can there be only two?", "Sire, one walks for fame, and one walks for profit!", "Who goes out for anything else? The whole court was speechless.", "Earlier he had reached the border gate late and found it shut. The guards set him a fiendish couplet. He answered at once, and… the gate opened!", "Legend says the impressed emperor named him Laureate of Two Nations.", "What do you think a third person on that street would walk for?"], "Chuyện đối đáp là giai thoại về Mạc Đĩnh Chi. " + TD)

chuyen("TT-29", "Người khiến tướng giặc sợ phát ốm", "The Man Who Scared a Governor Sick", S6, "Bài 16. Các cuộc khởi nghĩa tiêu biểu giành độc lập trước thế kỉ X",
 ["https://daibieunhandan.vn/viet-su-giai-thoai-bo-cai-dai-vuong-phung-hung-10039041.html", "https://www.vtcnews.vn/vi-vua-nao-giet-ho-du-khien-tuong-giac-so-hai-phat-benh-ma-chet-ar768798.html"], "imperial-grandeur", ["dong_que"],
 [["kc", "Ông nổi dậy, | tướng giặc sợ quá… {truot}*phát ốm*! | Ông là ai?"],
  ["kc", "| Thế kỉ tám, nước ta bị nhà Đường đô hộ. | Ở Đường Lâm có một người khoẻ lạ thường:"],
  ["kc", "| {bich}*vật được trâu*, | {boom}*đánh được hổ*! | Đó là {ding}*Phùng Hưng*."],
  ["kc", "| Quan đô hộ Cao Chính Bình vơ vét, bắt dân đóng thuế nặng. | Phùng Hưng đứng lên."],
  ["Phùng Hưng", "| Bà con! Theo ta, {reo}*vây thành*!"],
  ["kc", "| Quân Đường thua trận. | Cao Chính Bình lo sợ, đổ bệnh rồi {go}*chết*."],
  ["kc", "| Ông làm chủ thành, lo cho dân. | Sau khi mất, ông được gọi là {trong}*Bố Cái Đại Vương*. | Bố là cha, cái là *mẹ*."],
  ["kc", "| Cả cha lẫn mẹ trong một cái tên. Bạn thấy tên này hay không?"]],
 ["He rose up, and the enemy governor was so scared… he fell ill! Who was he?", "In the 8th century our land was ruled by the Tang. In Duong Lam lived an unusually strong man:", "he could wrestle a buffalo and fight a tiger! This was Phung Hung.", "The governor Cao Chinh Binh plundered the people with heavy taxes. Phung Hung stood up.", "Everyone! Follow me, surround the citadel!", "The Tang troops lost. Cao Chinh Binh, sick with fear, died.", "Phung Hung took the citadel and cared for the people. After his death he was called Bo Cai Dai Vuong. Bo means father, cai means mother.", "Father and mother in one name. Do you like it?"], TD)

chuyen("TT-30", "Quả cam nổi tiếng nhất sử Việt", "The Most Famous Orange in Vietnam", S7, "Bài 14. Ba lần kháng chiến chống quân xâm lược Mông – Nguyên",
 ["https://vi.wikipedia.org/wiki/Tr%E1%BA%A7n_Qu%E1%BB%91c_To%E1%BA%A3n", "https://en.wikipedia.org/wiki/Tr%E1%BA%A7n_Qu%E1%BB%91c_To%E1%BA%A3n"], "imperial-grandeur", ["song"],
 [["kc", "Một quả cam bị bóp nát… | mà hơn {boom}*bảy trăm năm* sau vẫn được nhắc!"],
  ["kc", "| Năm 1282, giặc Nguyên lăm le xâm lược. | Vua Trần họp bàn ở {trong}*Bình Than*."],
  ["kc", "| {ding}*Trần Quốc Toản* cũng tới. | Nhưng cậu còn nhỏ, nên… *không được vào họp*."],
  ["Vua Trần", "| Cháu còn nhỏ, ăn quả cam này đã!"],
  ["kc", "| Vừa tủi, vừa căm giặc, tay cậu siết chặt. | Mở ra, quả cam đã… {bich}*nát bét*!"],
  ["kc", "| Về nhà, cậu gom hơn nghìn người, sắm vũ khí, | dựng cờ thêu sáu chữ:"],
  ["Trần Quốc Toản", "| {tru}*Phá cường địch, báo hoàng ân*!"],
  ["kc", "| Nghĩa là: phá giặc mạnh, đền ơn vua. | Ra trận, cậu luôn {ngua}*xông lên trước*!"],
  ["kc", "| Bị chê còn nhỏ, bạn sẽ làm gì?"]],
 ["A crushed orange… still remembered more than seven hundred years later!", "In 1282 the Yuan threatened to invade. The Tran king held a war council at Binh Than.", "Tran Quoc Toan came too. But he was too young, so… he was not allowed in.", "You are still young. Have this orange first!", "Ashamed and furious at the enemy, he clenched his fist. When he opened it, the orange was… crushed!", "Back home he gathered over a thousand people, prepared weapons and raised a flag with six words:", "Defeat the strong enemy, repay the king!", "In battle, he always charged at the front!", "If people said you were too young, what would you do?"], TD)

chuyen("TT-31", "Khi quân đội thua… đà điểu", "The War Australia Lost to Birds", S9, "Bài 2. Châu Âu và nước Mỹ từ năm 1918 đến năm 1945",
 ["https://www.nationalgeographic.com/history/article/australian-emu-war-history", "https://en.wikipedia.org/wiki/Emu_War", "https://www.historyhit.com/the-great-emu-war/"], "atlas-vietnam", ["dong_que"],
 [["kc", "Quân đội Úc mang *súng máy* | đi đánh… {truot}*đà điểu*. | Và… {boom}*thua*!"],
  ["kc", "| Năm 1932, giữa thời Đại khủng hoảng, | khoảng {reo}*hai vạn* con đà điểu ê-mu tràn vào ruộng lúa mì."],
  ["Nông dân Úc", "| Cứu với! Chúng phá hết lúa rồi!"],
  ["kc", "| Ba người lính, hai khẩu súng máy, *mười nghìn viên đạn*. | Súng vừa nổ, {phao}đàn chim… {gio}*toả ra chạy mất hút*!"],
  ["Thiếu tá", "| Lên xe! Đuổi theo! … Ơ, không kịp!"],
  ["kc", "| Hơn một tháng, báo cáo ghi: hạ được *986* con. | Số còn lại vẫn… {bop}*ung dung ăn lúa*."],
  ["kc", "| Quân đội đành {go}*rút lui*. | Báo chí gọi đó là *Chiến tranh Ê-mu*."],
  ["kc", "| Theo bạn, tỉ số chung cuộc là bao nhiêu?"]],
 ["The Australian army took machine guns to fight… emus. And… lost!", "In 1932, during the Great Depression, about twenty thousand emus poured into the wheat fields.", "Help! They're ruining all the wheat!", "Three soldiers, two machine guns, ten thousand rounds. At the first shot, the birds… scattered and vanished!", "Get in the truck! After them! … Oh, too slow!", "After more than a month, the report said 986 birds. The rest calmly… went on eating wheat.", "The army withdrew. Newspapers called it the Emu War.", "So what do you think the final score was?"], TD)

chuyen("TT-32", "Cả thành phố không thể ngừng nhảy", "The City That Couldn't Stop Dancing", S7, "Bài 3. Phong trào Văn hoá Phục hưng và Cải cách tôn giáo",
 ["https://www.nationalgeographic.com/history/article/dancing-plague-of-1518-strasbourg-choreomania", "https://www.history.com/articles/what-was-the-dancing-plague-of-1518", "https://publicdomainreview.org/essay/the-dancing-plague-of-1518/"], "atlas-vietnam", ["pho"],
 [["kc", "Người ta nhảy múa suốt nhiều ngày… | mà {boom}*không dừng lại được*!"],
  ["kc", "| Mùa hè năm 1518, ở thành phố *Xtra-xbua*, | một phụ nữ bước ra phố, và… {bop}*nhảy*."],
  ["kc", "| Một ngày. {tich}Hai ngày. {tich}Ba ngày. | Rồi hàng chục người {reo}*nhảy theo*. | Có tài liệu ghi tới *bốn trăm* người!"],
  ["Quan thành phố", "| Cứ để họ nhảy, mệt rồi sẽ hết!"],
  ["kc", "| Thế là dựng sân khấu, thuê nhạc công. | Kết quả… {truot}người nhảy *càng đông hơn*!"],
  ["kc", "| Cuối cùng, họ được đưa đi hành hương, | và cơn nhảy múa {gio}*tắt dần*."],
  ["kc", "| Vì sao? Có nhà nghiên cứu cho là *căng thẳng tập thể* sau những năm đói kém, dịch bệnh. | Đến nay vẫn là {lap}*bí ẩn*."],
  ["kc", "| Bài nhạc nào khiến bạn không thể đứng yên?"]],
 ["People danced for days on end… and could not stop!", "In the summer of 1518, in the city of Strasbourg, a woman stepped into the street and… danced.", "One day. Two days. Three days. Then dozens joined in. Some records mention four hundred people!", "Let them dance. They'll tire and stop!", "So they built a stage and hired musicians. The result… even more dancers!", "In the end the dancers were taken on a pilgrimage, and the mania faded away.", "Why? Some researchers blame collective stress after years of hunger and disease. It is still a mystery.", "Which song makes it impossible for you to stand still?"], TD)

# ---------------------------------------------------------------- đợt 3 (TT-33 → TT-40)
chuyen("TT-33", "Chú chó đợi chủ gần mười năm", "The Dog Who Waited Nearly Ten Years", S9, "Bài 3. Châu Á từ năm 1918 đến năm 1945",
 ["https://www.nippon.com/en/japan-glances/jg00137/hachiko-the-faithful-dog.html", "https://en.wikipedia.org/wiki/Hachik%C5%8D", "https://www.worldhistory.org/image/21043/anniversary-of-hachikos-death/"], "lost-memories", ["pho"],
 [["kc", "Chủ đã mất rồi… | mà chú chó này vẫn ra ga đợi, suốt {lap}*gần mười năm*!"],
  ["kc", "| Nhật Bản, năm 1924. Chiều nào, Ha-chi-kô | cũng ra ga Si-bu-y-a *đón chủ*, một giáo sư đại học."],
  ["Giáo sư", "| Ha-chi! Mình về nhà thôi!"],
  ["kc", "| Tháng 5 năm 1925, giáo sư đột ngột *qua đời* khi đang làm việc. | Chiều hôm ấy, {gio}không ai bước ra."],
  ["kc", "| Ha-chi-kô không biết. | Mùa hè, {tich}mùa thu, {tich}mùa đông… | chú vẫn đến, *nhìn từng người* đi qua."],
  ["kc", "| Cả nước xúc động, góp tiền dựng {ding}*tượng đồng* ngay trước ga. | Ngày khánh thành, chú cũng có mặt!"],
  ["kc", "| Nay, bức tượng ấy là chỗ hẹn nổi tiếng của *Tô-ky-ô*. | Còn bạn, bạn từng chờ ai lâu nhất là bao lâu?"]],
 ["His master was gone… yet this dog kept waiting at the station for almost ten years!", "Japan, 1924. Every afternoon Hachiko went to Shibuya Station to meet his master, a university professor.", "Hachi! Let's go home!", "In May 1925 the professor died suddenly at work. That afternoon, no one stepped out.", "Hachiko didn't know. Summer, autumn, winter… he still came, looking at everyone who passed.", "The whole country was moved and raised money for a bronze statue in front of the station. Hachiko was there at the unveiling!", "Today the statue is one of Tokyo's best-known meeting spots. How long have you ever waited for someone?"], TD)

chuyen("TT-34", "Người đem bán… tháp Ép-phen", "The Man Who Sold the Eiffel Tower", S9, "Bài 2. Châu Âu và nước Mỹ từ năm 1918 đến năm 1945",
 ["https://www.toureiffel.paris/en/news/history-and-culture/who-sold-eiffel-tower", "https://www.smithsonianmag.com/history/the-smoothest-con-man-that-ever-lived-29861908/", "https://www.mentalfloss.com/article/12809/smooth-operator-how-victor-lustig-sold-eiffel-tower"], "atlas-vietnam", ["pho"],
 [["kc", "Có kẻ từng đem bán *tháp Ép-phen*! | Mà tháp… {truot}*đâu phải của hắn*!"],
  ["kc", "| Pa-ri, năm 1925. Báo viết: tháp đã cũ, sửa rất tốn tiền. | Kẻ lừa đảo Lớt-xtích đọc xong, {ding}*nảy ra một ý*."],
  ["kc", "| Hắn làm giấy tờ giả, tự xưng là *quan chức*, | mời mấy nhà buôn sắt vụn đến khách sạn sang."],
  ["Lớt-xtích", "| Tháp sắp bị dỡ, bảy nghìn tấn sắt! Nhưng phải *giữ bí mật* nhé!"],
  ["kc", "| Một người tin ngay, {bop}*trả tiền*. | Lớt-xtích ôm tiền… {vut}*biến mất*!"],
  ["kc", "| Nạn nhân xấu hổ quá, không dám báo cảnh sát. | Thế là ít lâu sau, hắn quay lại, {boom}*bán lần nữa*!"],
  ["kc", "| Lần này có người báo cảnh sát, hắn phải {go}*chạy trốn* sang Mỹ."],
  ["kc", "| Món hời khó tin? *Kiểm tra* đã! | Bạn từng suýt bị lừa vụ nào?"]],
 ["A man once put the Eiffel Tower up for sale! Except… it wasn't his!", "Paris, 1925. Newspapers said the ageing tower cost a fortune to maintain. A swindler named Lustig read this and had an idea.", "He forged papers, posed as an official and invited scrap-metal dealers to a grand hotel.", "The tower is coming down. Seven thousand tons of iron! But keep it secret!", "One dealer believed him and paid. Lustig took the money… and vanished!", "The victim was too ashamed to go to the police. So before long he came back and tried to sell it again!", "This time someone told the police, and he fled to America.", "A deal too good to be true? Check first! What scam nearly got you?"], "Chuyện dựa theo các bài viết về Vích-to Lớt-xtích; một số chi tiết chỉ là lời kể. " + TD)

chuyen("TT-35", "Cuộc chiến ngắn hơn một tiết học", "The War Shorter Than a Class Period", S8, "Bài 10. Sự hình thành chủ nghĩa đế quốc ở các nước Âu – Mỹ (cuối thế kỉ XIX – đầu thế kỉ XX)",
 ["https://www.historytoday.com/archive/months-past/anglo-zanzibar-war", "https://www.history.org.uk/student/categories/107/resource/7950", "https://en.wikipedia.org/wiki/Anglo-Zanzibar_War"], "imperial-grandeur", ["song"],
 [["kc", "Có một cuộc chiến ngắn hơn cả… | {truot}*một tiết học*!"],
  ["kc", "| Năm 1896, ở đảo *Dan-di-ba*, ngoài khơi Đông Phi, | quốc vương mới lên ngôi, | mà {sai}*không xin phép* nước Anh."],
  ["Đô đốc Anh", "| Chín giờ sáng mai, phải rời *cung điện*!"],
  ["Quốc vương", "| Ta không tin họ dám bắn!"],
  ["kc", "| Đúng khoảng chín giờ, {boom}tàu chiến Anh *nổ súng*. | Cung điện chìm trong khói. | Cờ bị {gio}*hạ xuống*."],
  ["kc", "| Tất cả chỉ kéo dài khoảng {ding}*ba mươi tám phút*: | cuộc chiến ngắn nhất lịch sử!"],
  ["kc", "| Ngắn, nhưng khoảng *năm trăm người* Dan-di-ba thương vong. | Đó là cách các đế quốc giành thuộc địa."],
  ["kc", "| Theo bạn, kẻ mạnh hơn có phải luôn đúng?"]],
 ["There was once a war shorter than… a class period!", "In 1896, on the island of Zanzibar off East Africa, a new sultan took the throne without asking Britain's permission.", "Leave the palace by nine o'clock tomorrow morning!", "I don't believe they will dare to fire!", "At about nine, British warships opened fire. The palace vanished in smoke. The flag came down.", "It all lasted about thirty-eight minutes: the shortest war in history!", "Short, but about five hundred Zanzibaris were killed or wounded. This is how empires took colonies.", "In your view, is the stronger side always right?"], "Các tài liệu ghi thời gian từ 38 đến 45 phút. " + TD)

chuyen("TT-36", "Ngủ ngày 4, dậy ngày 15", "Asleep on the 4th, Awake on the 15th", S7, "Bài 3. Phong trào Văn hoá Phục hưng và Cải cách tôn giáo",
 ["https://blog.oup.com/2011/10/gregorian-calendar/", "https://encyclopediavirginia.org/entries/the-gregorian-calendar/", "https://www.atlasobscura.com/articles/when-the-pope-made-10-days-disappear"], "vietnam-festival", ["dong_que"],
 [["kc", "Đi ngủ ngày *mồng bốn*. | Sáng dậy, đã là… {boom}*ngày mười lăm*!"],
  ["kc", "| Chuyện có thật, tháng 10 năm 1582, ở I-ta-li-a, Tây Ban Nha, Bồ Đào Nha."],
  ["Bác nông dân", "| Hả? *Mười ngày* của tôi đâu rồi?"],
  ["kc", "| Lịch cũ tính một năm dài hơn thật khoảng {tich}*mười một phút*. | Ít nhỉ? Nhưng cộng dồn hơn một nghìn năm… {da}lệch tới *mười ngày*!"],
  ["kc", "| Thế là Giáo hoàng ra lệnh: {vut}*xoá luôn mười ngày*, | rồi sửa quy tắc năm nhuận."],
  ["kc", "| Đó chính là *dương lịch* chúng ta dùng hôm nay. | Nhiều điện thoại kéo về tháng ấy vẫn thấy… {bop}*thiếu mười ngày*!"],
  ["kc", "| Nếu được xoá một ngày trong năm, bạn xoá ngày nào?"]],
 ["Go to bed on the fourth. Wake up and it's… the fifteenth!", "It really happened, in October 1582, in Italy, Spain and Portugal.", "What? Where did my ten days go?", "The old calendar made each year about eleven minutes too long. Not much? Over more than a thousand years it added up to ten days!", "So the Pope gave the order: delete ten days, and fix the leap-year rule.", "That is the calendar we use today. Scroll back to that month on many phones and ten days are still missing!", "If you could erase one day of the year, which would it be?"], TD)

chuyen("TT-37", "Đánh nhau vì một cái xô?", "A War Over a Bucket?", S7, "Bài 1. Quá trình hình thành và phát triển của chế độ phong kiến ở Tây Âu",
 ["https://www.thecollector.com/medieval-legend-war-bucket/", "https://en.wikipedia.org/wiki/War_of_the_Bucket", "https://thestar.com.my/news/true-or-not/2023/01/30/quickcheck-did-stealing-a-bucket-spark-a-bloody-war"], "atlas-vietnam", ["dong_que"],
 [["kc", "Gần *bốn vạn* quân đánh nhau, | chỉ vì… {truot}*một cái xô*?"],
  ["kc", "| I-ta-li-a, năm 1325. Hai thành phố hàng xóm, | Bô-lô-nha và Mô-đê-na, {bich}*ghét nhau ra mặt*."],
  ["kc", "| Người ta kể: lính Mô-đê-na lẻn vào thành, | lấy trộm {bop}*xô múc nước* ở giếng."],
  ["Lính Bô-lô-nha", "| Trả xô đây!"],
  ["Lính Mô-đê-na", "| Không trả!"],
  ["kc", "| Hơn ba vạn quân Bô-lô-nha kéo đến, gặp *bảy nghìn* quân Mô-đê-na, | và… {boom}*thua to*!"],
  ["kc", "| Nhưng thật ra, họ đánh nhau vì *đất đai, quyền lực*. | Cái xô bị lấy *sau* trận thắng, {ding}để trêu tức thôi!"],
  ["kc", "| Mô-đê-na vẫn giữ một chiếc xô ấy. | Là bạn, bạn có trả không?"]],
 ["Nearly forty thousand soldiers fighting over… a bucket?", "Italy, 1325. Two neighbouring cities, Bologna and Modena, could not stand each other.", "People say Modenese soldiers sneaked into the city and stole the bucket from a well.", "Give back our bucket!", "Never!", "More than thirty thousand Bolognese marched out, met seven thousand Modenese and… lost badly!", "In truth they fought over land and power. The bucket was taken after the victory, just to tease!", "Modena still keeps a bucket like that. Would you give it back?"], TD)

chuyen("TT-38", "Cậu bé cờ lau thành hoàng đế", "The Reed-Flag Boy Who Became Emperor", S7, "Bài 10. Đại Cồ Việt thời Đinh và Tiền Lê (968 – 1009)",
 ["https://luatminhkhue.vn/tai-sao-dinh-bo-linh-thong-nhat-duoc-dat-nuoc.aspx", "https://nhandan.vn/dinh-tien-hoang-post464023.html", "https://daidoanket.vn/tai-hien-man-tap-tran-co-lau-gan-voi-vua-dinh-tien-hoang-10275933.html"], "imperial-grandeur", ["dong_que"],
 [["kc", "Cờ là *bông lau*, | kiệu là… {bop}*tay bạn bè*! | Cậu bé này sẽ trở thành {boom}*hoàng đế*."],
  ["kc", "| Hoa Lư, thế kỉ mười. Đinh Bộ Lĩnh mồ côi cha, | theo mẹ về quê, sống cùng lũ trẻ *chăn trâu*."],
  ["Đinh Bộ Lĩnh", "| Theo tớ! {tru}*Xung phong*!"],
  ["kc", "| Bạn bè khoanh tay làm kiệu rước cậu. | Trẻ làng bên thấy là… {go}*chạy hết*!"],
  ["kc", "| Lớn lên, đất nước rối loạn: *mười hai sứ quân* chia nhau từng vùng."],
  ["kc", "| Đinh Bộ Lĩnh {trong}dẹp yên tất cả, *thống nhất* non sông."],
  ["kc", "| Năm 968, ông lên ngôi, đặt tên nước là {chuong}*Đại Cồ Việt*."],
  ["kc", "| Hồi nhỏ, bạn là thủ lĩnh, hay là… người khiêng kiệu?"]],
 ["His flags were reeds, his throne was… his friends' arms! This boy would become an emperor.", "Hoa Lu, tenth century. Fatherless, Dinh Bo Linh went home with his mother and lived among the buffalo boys.", "Follow me! Charge!", "His friends locked arms to carry him. The boys next door took one look and… ran!", "When he grew up the country was in chaos: twelve warlords had split it among themselves.", "Dinh Bo Linh pacified them all and united the land.", "In 968 he took the throne and named the country Dai Co Viet.", "As a kid, were you the leader, or… the one carrying the chair?"], TD)

chuyen("TT-39", "Thua kiện vì… chữ xấu", "The Case Lost to Bad Handwriting", S8, "Bài 16. Việt Nam dưới thời Nguyễn (nửa đầu thế kỉ XIX)",
 ["https://loigiaihay.com/soan-bai-van-hay-chu-tot-trang-129-sgk-tieng-viet-4-tap-1-a17985.html", "https://vietjack.com/tieng-viet-lop-4/tap-doc-van-hay-chu-tot.jsp", "https://en.wikipedia.org/wiki/Cao_B%C3%A1_Qu%C3%A1t"], "lost-memories", ["dong_que"],
 [["kc", "Văn hay, lí lẽ đúng… | mà vẫn {boom}*hỏng việc*, chỉ vì… {truot}*chữ xấu*!"],
  ["kc", "| Giai thoại kể: thời nhà Nguyễn, có cậu học trò Cao Bá Quát, | văn rất hay, nhưng chữ như {bop}*gà bới*."],
  ["Bà cụ", "| Cậu ơi, viết giúp bà *lá đơn kêu oan*!"],
  ["Cao Bá Quát", "| Bà yên tâm, có cháu đây ạ!"],
  ["kc", "| Quan mở đơn ra… {sai}*không đọc nổi*, | đuổi luôn bà cụ về."],
  ["kc", "| Cao Bá Quát ân hận vô cùng. | Sáng, cậu cầm que {vach}vạch chữ lên *cột nhà*. | Tối, viết xong *mười trang* mới đi ngủ."],
  ["kc", "| Mấy năm sau, khắp nơi khen ông {ding}*văn hay chữ tốt*."],
  ["kc", "| Chữ của bạn bây giờ: gà bới, hay rồng bay?"]],
 ["Well written, well argued… and still it failed, because of… bad handwriting!", "The tale goes that under the Nguyen a student named Cao Ba Quat wrote beautifully, but his letters looked like chicken scratches.", "Young man, please write a petition for me!", "Don't worry, Grandma, leave it to me!", "The mandarin opened it… could not read a word, and sent the old lady away.", "Cao Ba Quat was filled with regret. Mornings, he traced strokes on a house post. Evenings, he wrote ten pages before bed.", "A few years later people everywhere praised both his writing and his hand.", "And your handwriting: chicken scratches, or flying dragons?"], "Chuyện luyện chữ là giai thoại, từng kể trong sách Tiếng Việt lớp 4. " + TD)

chuyen("TT-40", "Muốn làm quan? Chặt ngón chân!", "Want the Job? Lose a Toe!", S7, "Bài 13. Đại Việt thời Trần (1226 – 1400)",
 ["https://loigiaihay.com/soan-bai-thai-su-tran-thu-do-trich-dai-viet-su-ki-toan-thu-ngo-si-lien-a5310.html", "https://en.wikipedia.org/wiki/Tr%E1%BA%A7n_Th%E1%BB%A7_%C4%90%E1%BB%99"], "vietnam-festival", ["dong_que"],
 [["kc", "Muốn làm quan? | Được thôi! Nhưng phải… {boom}*chặt một ngón chân*!"],
  ["kc", "| Người ra điều kiện là *Trần Thủ Độ*, | thái sư đầu triều nhà Trần."],
  ["kc", "| Sử chép: có người nhờ vợ ông xin giúp một chức nhỏ trong xã. | Ông nghe xong, {ding}*gật đầu*!"],
  ["Người xin chức", "| Dạ, con đây ạ! Con cảm ơn thái sư!"],
  ["Trần Thủ Độ", "| Ngươi nhờ phu nhân xin hộ, thì phải khác người ta. *Chặt một ngón chân* làm dấu!"],
  ["kc", "| Anh ta {truot}*tái mặt*, kêu van mãi | mới được {go}*tha về*."],
  ["kc", "| Từ đó, không ai dám đến nhà ông {sai}*xin xỏ việc riêng*."],
  ["kc", "| Bạn chấm cách xử lí này mấy điểm?"]],
 ["Want to be an official? Fine! But first… chop off a toe!", "The man who set that condition was Tran Thu Do, grand chancellor of the Tran court.", "The chronicle says someone asked his wife to get him a small village post. He listened… and nodded!", "Yes, that's me, sir! Thank you, Grand Chancellor!", "My wife asked on your behalf, so you must look different from the others. Cut off a toe as a mark!", "The man went pale and begged and begged until he was let go.", "From then on nobody dared come to his house asking for favours.", "How many points would you give this solution?"], TD)

NHU = {}   # đoạn hé tập sau, xem nhu.py
import kich_ban_2   # TT-41 trở đi (từ 25/12/2026)
import kich_ban_3   # TT-61 → TT-80
import nhu   # nhịp khựng {hen} cho TT-41+ và đoạn hé tập sau
