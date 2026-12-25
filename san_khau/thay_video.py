"""Thay hình của các tập đã đăng (không vẽ lại ảnh bìa): bản 720p ở /tmp/<ma>.web.mp4 → gh-pages; trang web sinh lại → main.
python3 san_khau/thay_video.py "lời ghi" TT-13 TT-14 …"""
import sys, os, dang_web as D
def chinh(loi, ds):
    print(D.r("python3", "web/_cong-cu/tao_thu_vien.py", "--khong-anh-bia")[-300:]); D.r("python3", "tools/va_trang_dang.py", "web")
    D.r("git", "add", "san_khau", "web", "docs/vibe-coding"); D.r("git", *D.G, "commit", "-m", loi + D.DUOI); D.r("git", "push", "origin", "HEAD:main", timeout=600)
    D.r("git", "read-tree", "HEAD", cwd=D.GHP); D.r("bash", "/tmp/ap.sh"); n = len(open("/tmp/doi.txt").read().split("\n")) - 1
    if n > 60: raise SystemExit(f"gh-pages đổi {n} tệp – bất thường, dừng lại để xem")
    for ma in ds: h = D.r("git", "hash-object", "-w", f"/tmp/{ma}.web.mp4", cwd=D.GHP); D.r("git", "update-index", "--add", "--cacheinfo", f"100644,{h},videos/{ma}.mp4", cwd=D.GHP)
    D.r("git", *D.G, "commit", "-m", loi + D.DUOI, cwd=D.GHP); D.r("git", "push", "origin", "HEAD:gh-pages", cwd=D.GHP, timeout=1500); print("đã thay", n, "tệp trang và", len(ds), "video")
if __name__ == "__main__": chinh(sys.argv[1], sys.argv[2:])
