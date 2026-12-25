"""Bỏ nhịp khựng + thêm cú mở đầu / vòng lặp ở tập đã quay: chỉ quay lại cảnh mở, cảnh từng có nhịp khựng và cảnh cuối của tập vòng lặp, các cảnh khác lấy từ hình đã có, rồi ghép lại như cũ.
python3 san_khau/chua_nhip.py viec TT-41 … → in danh sách cảnh phải quay (mã:cảnh:khung đầu:khung cuối); ghep TT-41 … → nối hình, ghép tiếng, xuất bản."""
import os, sys, json, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); RA = f"{ROOT}/renders/san_khau"; FPS = 24; sys.path.insert(0, HERE)
EP = json.load(open(f'{RA}/sua.json')) if os.path.exists(f'{RA}/sua.json') else {}   # {mã: [cảnh buộc quay lại]} – khi chỉ sửa vài cảnh của tập đã xong
def canh(L):
    n = round(L["dai"] * FPS); C = L["canh"]; R = [[0, 0]]; i0 = 0
    for f in range(n):
        i = max(k for k, x in enumerate(C) if x <= f / FPS + 1e-6)
        while i > i0: R.append([f, f]); i0 += 1
        R[-1][1] = f + 1
    return R
def so(ma):
    """→ [(cảnh, đầu mới, cuối mới, đầu cũ hoặc None nếu phải quay lại)]"""
    m, c = (json.load(open(f"{RA}/{ma}/{t}.json")) for t in ("lich", "lich_cu")); A, B = canh(m), canh(c); T = lambda L, i: (L["canh"][i + 1] if i + 1 < len(L["canh"]) else L["dai"]) - L["canh"][i]; assert len(A) == len(B)
    ep = EP.get(ma); n = len(A) - 1
    def quay_lai(i): return i in ep if ep else i == 0 or (m.get("vong") and i == n) or (abs(T(m, i) - T(c, i)) > .02 if i < n else T(m, i) - T(c, i) > 1.5)
    return [(i, *A[i], None if quay_lai(i) else B[i][0]) for i in range(n + 1)]
def ghep(ma):
    import san_xuat as SX
    D = f"{RA}/{ma}"; S = so(ma); cu = f"{D}/hinh_cu.mp4"
    if not os.path.exists(cu): os.rename(f"{D}/hinh.mp4", cu)
    vao = ["-i", cu]; fc = ""; k = [x for x in S if x[3] is not None]; fc = f"[0:v]split={len(k)}" + "".join(f"[s{x[0]}]" for x in k) + ";"; nhan = ""
    for i, a, z, b in S:
        n = z - a; v = f"[s{i}]trim=start_frame={b}:end_frame={b + n}" if b is not None else f"[{len(vao) // 2}:v]trim=end_frame={n}"
        if b is None: vao += ["-i", f"{D}/c{i:02d}.mp4"]
        fc += f"{v},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop={3},trim=end_frame={n},setpts=PTS-STARTPTS[v{i}];"; nhan += f"[v{i}]"
    SX.ch("ffmpeg", "-y", "-v", "error", *vao, "-filter_complex", fc + f"{nhan}concat=n={len(S)}:v=1:a=0[v]", "-map", "[v]", "-r", str(FPS), "-c:v", "libx264", "-preset", "ultrafast", "-crf", "9", *SX.MAU, f"{D}/hinh.mp4")
    n = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f"{D}/hinh.mp4"], capture_output=True, text=True).stdout.strip(",\n ")); assert abs(n - S[-1][2]) < 2, (ma, n, S[-1][2]); SX.xuat(ma)
if __name__ == "__main__":
    if sys.argv[1] == "viec": print(json.dumps([f"{ma}:{i}:{a}:{z}" for ma in sys.argv[2:] for i, a, z, b in so(ma) if b is None and not os.path.exists(f"{RA}/{ma}/c{i:02d}.mp4")]))
    else:
        for ma in sys.argv[2:]:
            t = time.time()
            try: ghep(ma); open(f"/tmp/sx_{ma}.xong", "w").write("1"); print("XONG", ma, f"chữa {time.time() - t:.0f} giây", flush=True)
            except Exception as e: print("HỎNG", ma, repr(e)[:300], flush=True)
