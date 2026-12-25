"""Tiêu đề mở đầu: hai dòng chữ lớn hiện ngay khung hình đầu, giữ khoảng 2 giây rồi trượt lên – người lướt tắt tiếng vẫn biết chuyện gì, và là ảnh bìa trên trang kênh.
python3 san_khau/tieu_de.py TT-14 … → renders/san_khau/TT-14/TT-14.tieude.mp4 (bản đăng mạng xã hội; bản trên web giữ nguyên)"""
import os, sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); RA = os.path.join(ROOT, "renders/san_khau"); F = os.path.join(ROOT, "assets/fonts/be-vietnam-pro-900-normal.ttf")
T = {13: "LUỒN CHỈ QUA|VỎ ỐC XOẮN?", 14: "CÂN VOI|BẰNG GÌ?", 15: "AI ĐÁNH CHÌM|THUYỀN GIẶC?", 16: "ĐẦM LẦY NUỐT|CẢ ĐẠO QUÂN", 17: "GIẶC BẮT ÔNG|RỒI… CÚNG ÔNG?", 18: "CẢ LÀNG XEM VUA|TRỪ MỘT NGƯỜI", 19: "ĐÀO GIẾNG TRÚNG|MỘT CÁI ĐẦU!", 20: "HƠN 1 000 NĂM|KHÔNG AI ĐỌC NỔI", 21: "BUÔN LẬU TRONG|MŨ CÔNG CHÚA", 22: "KẺ THÙ ĐÁ BÓNG|CÙNG NHAU?",
     23: "NGƯỜI RƠI TỪ|TRÊN TRỜI!", 24: "3 HÀNH KHÁCH|KHÔNG PHẢI NGƯỜI", 25: "CẢ TRIỀU ĐÌNH|NHẦM CON NÀY", 26: "MUỐN DÂN ĂN KHOAI?|CẤM HỌ!", 27: "BỊ GIÁO ĐÂM|VẪN ĐAN SỌT", 28: "KINH ĐÔ CHỈ CÓ|2 NGƯỜI?", 29: "TƯỚNG GIẶC|SỢ PHÁT ỐM", 30: "QUẢ CAM|BỊ BÓP NÁT", 31: "QUÂN ĐỘI THUA…|ĐÀ ĐIỂU", 32: "CẢ THÀNH PHỐ|NHẢY KHÔNG DỪNG",
     33: "ĐỢI CHỦ|GẦN 10 NĂM", 34: "HẮN ĐEM BÁN|THÁP ÉP-PHEN", 35: "CHIẾN TRANH NGẮN|HƠN 1 TIẾT HỌC", 36: "NGỦ NGÀY 4|DẬY NGÀY 15", 37: "ĐÁNH NHAU VÌ|MỘT CÁI XÔ", 38: "CẬU BÉ CỜ LAU|THÀNH HOÀNG ĐẾ", 39: "HỎNG VIỆC VÌ|CHỮ XẤU", 40: "MUỐN LÀM QUAN?|CHẶT NGÓN CHÂN!"}
sys.path.insert(0, HERE); import kich_ban
T.update({int(k[3:]): v['td'] for k, v in kich_ban.C.items() if v.get('td')})
CAO = {36: 330, 33: 405, 28: 420, 34: 355}      # tâm tiêu đề (mặc định 440) – né chi tiết quan trọng của cảnh đầu
def dai_chu(chu, nen, muc, rong=900):
    s = 132; f = ImageFont.truetype(F, s)
    while f.getlength(chu) > rong - 84: s -= 2; f = ImageFont.truetype(F, s)
    w = int(f.getlength(chu)) + 84; h = int(s * 1.36); v = 13; im = Image.new("RGBA", (w + 2 * v, h + 2 * v)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w + 2 * v - 1, h + 2 * v - 1), 30, fill="#fbf7ee"); d.rounded_rectangle((v, v, w + v, h + v), 20, fill=nen); d.text((v + w / 2, v + h / 2 - s * .045), chu, font=f, fill=muc, anchor="mm"); return im
def the(ma):
    a, b = T[int(ma[3:])].split("|"); A = dai_chu(a, "#1d1a2b", "#ffffff"); B = dai_chu(b, "#ffd02e", "#1d1a2b"); k = 2; W, H = 1080, A.height + B.height + 60; im = Image.new("RGBA", (W, H))
    for x, y, g in ((A, 16, 2.2), (B, A.height + 2, -1.8)):
        r = x.rotate(g, Image.BICUBIC, expand=True); im.alpha_composite(r, ((W - r.width) // 2, y + (x.height - r.height) // 2 + 10))
    bong = Image.new("RGBA", im.size, (0, 0, 0, 0)); bong.putalpha(im.getchannel("A").point(lambda v: v * 115 // 255)); bong = bong.filter(ImageFilter.GaussianBlur(9)); ra = Image.new("RGBA", (W, H)); ra.alpha_composite(bong, (0, 10)); ra.alpha_composite(im)
    if (ph := kich_ban.C.get(ma, {}).get("siri") or (f"PHẦN {x}" if (x := kich_ban.C.get(ma, {}).get("phan")) else None)):   # chuyện hai phần: nhãn nhỏ phía trên tiêu đề
        n = dai_chu(ph, kich_ban.C[ma].get("mausiri", "#e3213a"), "#ffffff", 420 if "siri" not in kich_ban.C[ma] else 900); n = n.resize((int(n.width * .62), int(n.height * .62)), Image.LANCZOS); q = Image.new("RGBA", (W, H + n.height + 2)); q.alpha_composite(ra, (0, n.height + 2)); q.alpha_composite(n, (min(W - n.width - 8, max((W - n.width) // 2, 385 - (1080 - W) // 2 if 'siri' in kich_ban.C[ma] else 0)), 8)); ra, H = q, H + n.height + 2
    p = f"{RA}/{ma}/tieude.png"; os.makedirs(os.path.dirname(p), exist_ok=True); ra.save(p); return p, H
def lam(ma):
    p, H = the(ma); L = json.load(open(f"{RA}/{ma}/lich.json")); y = CAO.get(int(ma[3:]), 440) - H // 2; ra = f"{RA}/{ma}/{ma}.tieude.mp4"; het = next((x["b"] for x in L["tu"] if x["b"] > 1.75), 2.0); t1 = round(min(max(het, 1.9), 2.4), 2)
    dai = round(min(L["dai"], L["tu"][-1]["b"] + .75), 2)       # cắt đoạn lặng cuối để vòng lại câu mở đầu ngay
    fc = f"[1:v]format=rgba[t];[0:v][t]overlay=x=0:y='{y}+5*sin(t*7)-if(gt(t,{t1}),pow((t-{t1})/.28,2)*{y + H + 60},0)':enable='lt(t,{t1 + .3:.2f})':format=auto[v];[0:a]afade=t=out:st={dai - .22:.2f}:d=0.22[a]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{RA}/{ma}/{ma}.mp4", "-i", p, "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", str(dai), "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "12M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-map_metadata", "0", "-movflags", "+faststart", ra], check=True); print(ma, dai, t1, flush=True)
if __name__ == "__main__":
    for m in sys.argv[1:]: lam(m)
