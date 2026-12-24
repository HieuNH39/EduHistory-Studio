"""Đăng một tập "Sân khấu giấy" lên kho học liệu: dữ liệu tập → ảnh bìa → trang web → main + gh-pages.
python3 san_khau/dang_web.py TT-14"""
import os, re, sys, json, shutil, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE); import kich_ban
GHP = os.environ.get("GHP", "/tmp/ghp"); G = ["-c", "user.name=HieuNH39", "-c", "user.email=HieuNH39@users.noreply.github.com"]
DUOI = "\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01XUaCeG6RmrTP1nxBNNZ2CP"
BIA = {"TT-13": 6.9, "TT-14": 1.3, "TT-15": 5.2, "TT-22": .9, "TT-23": 10.6, "TT-24": 5.2, "TT-16": 15.7, "TT-17": 2.2, "TT-18": 9.9, "TT-19": 9.5, "TT-20": 10.9, "TT-21": 2.5, "TT-25": 2.3, "TT-26": 2.7, "TT-27": 2.0, "TT-28": 3.6, "TT-29": 8.95, "TT-30": 14.6, "TT-31": 1.9, "TT-32": 1.2, "TT-33": .7, "TT-34": 1.2, "TT-35": 17.8, "TT-36": 2.7, "TT-37": 2.5, "TT-38": 1.9, "TT-39": 8.0, "TT-40": 2.6}   # giây chụp ảnh bìa
def r(*a, cwd=ROOT, **k): return subprocess.run(a, cwd=cwd, check=True, text=True, capture_output=True, **k).stdout.strip()
sach = lambda s: re.sub(r"\s+", " ", re.sub(r"\{[^}]*\}|[|*]", "", s)).strip()
def du_lieu(ma):
    C = kich_ban.C[ma]; d = dict(ma=ma, ten_tap=C["ten"], ten_tap_en=C["en"], khung="≤60s", huong="doc", loai="san_khau_giay", nguon=dict(sach=C["sach"], bai=C["bai"]), nguon_mo_rong=C["nguon"], nhac=dict(tep=f"assets/music/{C['nhac']}.mp3"), ghi_chu_tai_hien=C["ghi"],
             quy_trinh="san_khau/: kich_ban.py → lap_lich.py (giọng đọc, mốc từng từ) → quay.mjs (three.js) → ghep.py (âm thanh)", canh=[dict(so=i + 1, lop="san_khau", loi=[["Người kể chuyện" if ng == "kc" else ng, sach(c), en]]) for i, ((ng, c), en) in enumerate(zip(C["loi"], C["dich"]))])
    json.dump(d, open(f"{ROOT}/data/tiktok/{ma}.json", "w"), ensure_ascii=False, indent=1)
def chinh(ds):
    for ma in ds:
        du_lieu(ma); shutil.copy2(f"{ROOT}/renders/san_khau/{ma}/{ma}.mp4", f"{ROOT}/renders/tiktok/{ma}.mp4")
        r("node", "san_khau/quay.mjs", ma, "--anh", str(BIA.get(ma, 3)), "--khong-chu", "--co", "0.7", "--ten", "bia"); r("ffmpeg", "-y", "-v", "error", "-i", f"renders/san_khau/{ma}/anh/bia00.jpg", "-vf", "scale=540:960:flags=lanczos", "-q:v", "3", f"web/du-lieu/anh-bia/{ma}.jpg")
    print(r("python3", "web/_cong-cu/tao_thu_vien.py", "--khong-anh-bia")[-300:]); print(r("python3", "tools/va_trang_dang.py", "web")[-200:])
    ten = "; ".join(f"{m} {kich_ban.C[m]['ten']}" for m in ds)
    r("git", "add", "san_khau", "data/tiktok", "web"); r("git", *G, "commit", "-m", f"Chuyện sử mở rộng – phim giấy cắt 3D: {ten}" + DUOI); print(r("git", "push", "origin", "HEAD:main", timeout=600))
    r("git", "read-tree", "HEAD", cwd=GHP); r("bash", "/tmp/ap.sh"); n = len(open("/tmp/doi.txt").read().split("\n")) - 1
    if n > 60: raise SystemExit(f"gh-pages đổi {n} tệp – bất thường, dừng lại để xem")
    print(open("/tmp/doi.txt").read()[:1500])
    for ma in ds:
        t = f"/tmp/{ma}.web.mp4"; r("ffmpeg", "-y", "-v", "error", "-i", f"renders/tiktok/{ma}.mp4", "-vf", "scale=720:-2", "-c:v", "libx264", "-preset", "slow", "-crf", "28", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-aac_is", "0", "-aac_pns", "0", "-movflags", "+faststart", t)
        h = r("git", "hash-object", "-w", t, cwd=GHP); r("git", "update-index", "--add", "--cacheinfo", f"100644,{h},videos/{ma}.mp4", cwd=GHP); print(ma, os.path.getsize(t) // 1024, "KB")
    r("git", *G, "commit", "-m", f"Thêm phim giấy cắt 3D: {ten}" + DUOI, cwd=GHP); print(r("git", "push", "origin", "HEAD:gh-pages", cwd=GHP, timeout=900)); print("đã đăng", ds)
if __name__ == "__main__": chinh(sys.argv[1:])
