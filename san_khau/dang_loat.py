"""Đăng/thay một loạt tập đã dựng xong bằng san_xuat.py lên kho học liệu (main + gh-pages).
python3 san_khau/dang_loat.py "lời ghi" TT-13 TT-14 TT-41 …"""
import sys, os, shutil, dang_web as D
def tep(ma): return f"{D.ROOT}/renders/san_khau/{ma}/{ma}" + (".moi.mp4" if int(ma[3:]) < 41 else ".mp4")
def chinh(loi, ds):
    for ma in ds:
        if not os.path.exists(f"/tmp/{ma}.web.mp4"): raise SystemExit("thiếu bản web của " + ma)
        if int(ma[3:]) > 40: D.du_lieu(ma)
        shutil.copy2(tep(ma), f"{D.ROOT}/renders/tiktok/{ma}.mp4")
    print(D.r("python3", "web/_cong-cu/tao_thu_vien.py", "--khong-anh-bia")[-400:]); print(D.r("python3", "tools/va_trang_dang.py", "web")[-200:])
    D.r("git", "add", "san_khau", "data/tiktok", "web", "docs/vibe-coding"); D.r("git", *D.G, "commit", "--allow-empty", "-m", loi + D.DUOI); D.r("git", "push", "origin", "HEAD:main", timeout=900)
    D.r("git", "read-tree", "HEAD", cwd=D.GHP); D.r("bash", "/tmp/ap.sh"); T = open("/tmp/doi.txt").read().split(); n = len(T)
    la = [x for x in T if not x.startswith(("chuyen-su/", "du-lieu/", "chung/", "tap/", "lop", "bai/")) and "/" in x]; print("đổi", n, "tệp trang;", "thư mục lạ:" if la else "", la[:8])
    for ma in ds: h = D.r("git", "hash-object", "-w", f"/tmp/{ma}.web.mp4", cwd=D.GHP); D.r("git", "update-index", "--add", "--cacheinfo", f"100644,{h},videos/{ma}.mp4", cwd=D.GHP)
    D.r("git", *D.G, "commit", "--allow-empty", "-m", loi + D.DUOI, cwd=D.GHP); D.r("git", "push", "origin", "HEAD:gh-pages", cwd=D.GHP, timeout=1800); print("đã đăng", len(ds), "video")
if __name__ == "__main__": chinh(sys.argv[1], sys.argv[2:])
