"""Dựng song song trong máy ảo trên Mac (cùng mã, cùng thông số như máy dựng chính).
python3 san_khau/may_mac.py <giây còn được chạy> <số thợ> TT-100 TT-99 …
Mỗi lần gọi chỉ được chạy tối đa ~170 giây, nên hình được quay theo từng cảnh (mỗi cảnh một tệp), cảnh nào xong là giữ lại; đủ cảnh thì ghép."""
import os, sys, json, subprocess, time, glob, shutil, re
HOME = os.path.expanduser("~"); DG = f"{HOME}/dung"; KHO = f"{DG}/kho"; RA = f"{KHO}/renders/san_khau"; XONG = f"{HOME}/mnt/Video Edu"
HAN = time.time() + float(sys.argv[1]); THO = int(sys.argv[2]); DS = sys.argv[3:]; FPS = 24
sys.path[:0] = [f"{KHO}/san_khau", f"{KHO}/pipeline"]
import kich_ban, nhu, chua_nhip as CN
def canh(m): return [(i, a, z) for i, (a, z) in enumerate(CN.canh(json.load(open(f"{RA}/{m}/lich.json"))))]
def doan(ma): s = nhu.sau(ma); return [(ma, "hinh.mp4")] + ([("N-" + s, "hinh24.mp4")] if s else [])
def viec():
    return [f"{m}:{i}:{a}:{z}" for ma in DS if not os.path.exists(f"{RA}/{ma}/xong") for m, _ in doan(ma) for i, a, z in canh(m) if z > a and not os.path.exists(f"{RA}/{m}/c{i:02d}.mp4")]
def main():
    ghep_tap(viec()); V = viec(); json.dump(V, open(f"{DG}/viec.json", "w")); shutil.rmtree(f"{DG}/nhan", ignore_errors=True); os.makedirs(f"{DG}/nhan"); t0 = time.time(); P = []
    if V and HAN - time.time() > 20: P = [subprocess.Popen(["node", f"{KHO}/san_khau/quay_canh.mjs", str(int(HAN * 1000)), f"{DG}/viec.json", f"{DG}/nhan"], cwd=KHO, env={**os.environ, "NM": f"{DG}/node_modules"}, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for _ in range(min(THO, len(V)))]
    for p in P:
        o = p.communicate()[0]
        if o.strip(): print(o.strip()[-600:])
    con = viec(); print(f"cảnh còn lại {len(con)}/{len(V)} | {time.time() - t0:.0f} giây", flush=True)
def ghep_tap(con):
    import san_xuat as SX
    for ma in DS:
        if os.path.exists(f"{RA}/{ma}/xong") or any(v.split(":")[0] in [m for m, _ in doan(ma)] for v in con): continue
        if HAN - time.time() < 75: print("để lần sau ghép", ma); break
        t = time.time()
        for m, ra in doan(ma): noi(m, ra)
        SX.quay_nhu = quay_nhu; SX.ch = ch; SX.bia = lambda m, tep: ch("ffmpeg", "-y", "-v", "error", "-ss", "0.6", "-i", tep, "-frames:v", "1", "-vf", "scale=540:960:flags=lanczos", "-q:v", "3", f"{DG}/ra/{m}.jpg")
        os.makedirs(f"{DG}/ra", exist_ok=True)
        try: SX.xuat(ma)
        except Exception as e: print("HỎNG", ma, str(e)[-200:], flush=True); continue
        shutil.move(f"/tmp/{ma}.web.mp4", f"{DG}/ra/{ma}.web.mp4"); open(f"{RA}/{ma}/xong", "w").write("1")
        ten = re.sub(r"\s+", " ", re.sub(r"[^\w \-]", "", kich_ban.C[ma]["ten"].replace("–", "-"))).strip(); shutil.copyfile(f"{RA}/{ma}/{ma}.mp4", f"{XONG}/{ma} {ten}.mp4")
        for f in glob.glob(f"{RA}/{ma}/c*.mp4") + [f"{RA}/{ma}/hinh.mp4"]: os.remove(f)
        print("XONG", ma, f"ghép {time.time() - t:.0f} giây", flush=True)
def ch(*a):
    a = [x.replace("loudnorm=", "aformat=channel_layouts=stereo,loudnorm=") if x.startswith("[0:v]") else x for x in (y.replace("aresample=48000", "aresample=48000,aformat=channel_layouts=stereo") for y in map(str, a))]   # ffmpeg 4.4: khai rõ hai kênh
    subprocess.run(a, cwd=KHO, check=True, env={**os.environ, "NM": f"{DG}/node_modules"})
def dem(f): return int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip(",\n ") or 0)
def noi(m, ra):
    F = []
    for i, a, z in canh(m):
        if z <= a: continue
        f = f"{RA}/{m}/c{i:02d}.mp4"
        if dem(f) != z - a:   # cảnh giữ lại từ bản trước lệch một khung do làm tròn: bù/cắt cho đúng
            ch("ffmpeg", "-y", "-v", "error", "-i", f, "-vf", f"tpad=stop_mode=clone:stop=3,trim=end_frame={z - a},setpts=PTS-STARTPTS", "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", *__import__("san_xuat").MAU, f + ".mp4"); os.replace(f + ".mp4", f)
        F.append(f)
    open(f"{RA}/{m}/ds.txt", "w").write("".join(f"file '{f}'\n" for f in F)); ch("ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{RA}/{m}/ds.txt", "-c", "copy", f"{RA}/{m}/{ra}")
def quay_nhu(ma, fps="24"):
    import ghep
    p, _ = ghep.am("N-" + ma); return f"{RA}/N-{ma}/hinh24.mp4", p, json.load(open(f"{RA}/N-{ma}/lich.json"))["dai"]
if __name__ == "__main__": main()
