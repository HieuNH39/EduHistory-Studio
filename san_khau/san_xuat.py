"""Dây chuyền đợt 2: python3 san_khau/san_xuat.py TT-41 TT-42 … → giọng, hình (24 khung/giây), tiếng, tiêu đề mở đầu, bản 720p cho web.
Xong mỗi tập ghi /tmp/sx_<ma>.xong; tệp cuối: renders/san_khau/<ma>/<ma>.mp4 (đã có tiêu đề), /tmp/<ma>.web.mp4"""
import os, sys, json, subprocess, time, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE); import kich_ban, lap_lich, ghep, tieu_de, nhu
def ch(*a): subprocess.run(a, cwd=ROOT, check=True, env={**os.environ, "NM": "/home/claude/sk/node_modules"})
def LAP(ham, ma):
    """Sinh giọng + mốc từ trong tiến trình riêng: xong là trả hết bộ nhớ (2 GB) trước khi quay hình."""
    subprocess.run([sys.executable, "-c", f"import sys; sys.path.insert(0, {HERE!r}); import lap_lich; lap_lich.{ham}({ma!r})"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return json.load(open(f"{ROOT}/renders/san_khau/{'N-' if ham == 'lap_nhu' else ''}{ma}/lich.json"))
def quay_nhu(ma, fps="24"):
    """Đoạn hé tập <ma> (khoảng 6 giây): trả về (hình, tiếng, dài)."""
    import soundfile as sf
    for m in {ma, *(x[2] for x in kich_ban.NHU[ma][1] if isinstance(x, (list, tuple)) and len(x) > 2)}:
        if not os.path.exists(f"{ROOT}/renders/san_khau/{m}/lich.json"): LAP('lap', m)
    L = LAP('lap_nhu', ma); p, _ = ghep.am("N-" + ma); ra = f"hinh{fps}.mp4"; os.path.exists(f"{ROOT}/renders/san_khau/N-{ma}/{ra}") or ch("node", "san_khau/quay.mjs", "N-" + ma, "--fps", fps, "--tile", ".75", "--ra", ra); return f"{ROOT}/renders/san_khau/N-{ma}/{ra}", p, L["dai"]
MAU = ["-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
def do_am(p):
    q = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "loudnorm=I=-14:TP=-2:LRA=9:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; j = json.loads(q[q.rindex("{"):q.rindex("}") + 1])
    return f"loudnorm=I=-14:TP=-2:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000"
RA2 = lambda ma, tep, M, dai: ["-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate", f"{min(8000, int(186000 / dai) - 210)}k", "-bufsize", "9M", "-c:a", "aac", "-b:a", "192k", *M, tep, "-map", "[v2]", "-map", "[a2]", "-c:v", "libx264", "-preset", "medium", "-crf", "30", "-c:a", "aac", "-b:a", "96k", *M, f"/tmp/{ma}.web.mp4"]
WEB = "scale=720:-2:flags=lanczos,hqdn3d=1.5:1.5:5:5"
def bia(ma, tep): ch("ffmpeg", "-y", "-v", "error", "-ss", "0.6", "-i", tep, "-frames:v", "1", "-vf", "scale=540:960:flags=lanczos", "-q:v", "3", f"{ROOT}/web/du-lieu/anh-bia/{ma}.jpg")
def xuat(ma):
    """Một lượt duy nhất: hình + tiếng + logo + tiêu đề + đoạn hé tập sau → bản 1080p và bản 720p cho web."""
    D = f"{ROOT}/renders/san_khau/{ma}"; p, L = ghep.am(ma); td, H = tieu_de.the(ma); y = tieu_de.CAO.get(int(ma[3:]), 440) - H // 2; het = next((x["b"] for x in L["tu"] if x["b"] > 2.3), 2.6); t1 = round(min(max(het, 2.4), 2.85), 2); s = nhu.sau(ma)
    dai = round(L["dai"] if L.get("vong") else min(L["dai"], L["tu"][-1]["b"] + (.42 if s else L.get("duoi", .75))), 2); vao = ["-i", f"{D}/hinh.mp4", "-i", p, "-i", ghep.LOGO, "-loop", "1", "-framerate", "24", "-t", "3.4", "-i", td]
    fc = f"[0:v]trim=0:{dai},setpts=PTS-STARTPTS[g0];[3:v]format=rgba,scale=w='2*trunc(540*(1+.17*exp(-t*10)))':h=-2:flags=bilinear:eval=frame[t];[g0][t]overlay=x='(W-w)/2':y='{y + H / 2}-h/2+5*sin(t*7)-if(gt(t,{t1}),pow((t-{t1})/.28,2)*{y + H + 60},0)':enable='lt(t,{t1 + .3:.2f})':eof_action=pass:format=auto[g];[1:a]atrim=0:{dai},{do_am(p)}{'' if L.get('vong') else f',afade=t=out:st={dai - .16:.2f}:d=0.16'}[b];"
    if s: h2, p2, d2 = quay_nhu(s); vao += ["-i", h2, "-i", p2]; fc += f"[4:v]setpts=PTS-STARTPTS[g2];[5:a]{do_am(p2)}[b2];[g][b][g2][b2]concat=n=2:v=1:a=1[h][m];"; dai = round(dai + d2, 2)
    else: fc += "[g]null[h];[b]anull[m];"
    fc += f"[2:v]scale=312:-1:flags=lanczos,format=rgba,colorchannelmixer=aa=.94[l];[h][l]overlay=38:108:format=auto,split[v][w];[w]{WEB}[v2];[m]asplit[a][a2]"
    ch("ffmpeg", "-y", "-v", "error", *vao, "-filter_complex", fc, *RA2(ma, f"{D}/{ma}.mp4", [*MAU, "-t", str(dai), "-metadata", f"title={L['ten']} – {L.get('hieu', 'EduHistory Studio')}", "-movflags", "+faststart"], dai)); bia(ma, f"{D}/{ma}.mp4")
def tieng_dap(p):
    """Tiếng đập + vút của cú mở đầu, trộn thêm vào các tập đợt 1."""
    import numpy as np, soundfile as sf
    if os.path.exists(p): return
    r = np.random.default_rng(7); q = np.zeros((int(1.6 * ghep.SR), 2), np.float32); ghep.cong(q, ghep.boom(r), 0, .5); ghep.cong(q, ghep.G.vut(r, .6), -.18, .28); sf.write(p, q, ghep.SR)
def lai_cu(ma):
    """Tập đợt 1 (TT-13 → TT-40, 30 khung/giây): chậm lại còn 28/30 (giữ nguyên cao độ), nối đoạn hé tập sau → <ma>.moi.mp4."""
    D = f"{ROOT}/renders/san_khau/{ma}"; goc = f"{D}/{ma}.tieude.mp4"; d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", goc], capture_output=True, text=True).stdout); k = 28 / 30; L = json.load(open(f"{D}/lich.json")); cat = round(min(d, L["tu"][-1]["b"] + .4), 3); dai = cat / k; s = nhu.sau(ma)
    h2, p2, d2 = quay_nhu(s, "28"); dap = f"{ROOT}/renders/san_khau/dap.wav"; tieng_dap(dap)
    fc = f"[0:v]trim=0:{cat},setpts=(PTS-STARTPTS)*{1 / k:.6f},fps=28,scale=w='2*trunc(540*(1+if(lt(t,.9),.10*exp(-t*7.5),0)))':h=-2:flags=bicubic:eval=frame,crop=1080:1920:'(iw-1080)*.3':'(ih-1920)*(.25+.2*sin(t*50))',eq=brightness='if(lt(t,.4),.16*exp(-t*15),0)':eval=frame,setsar=1[g];[0:a]atrim=0:{cat},atempo={k:.6f}[b0];[4:a]apad=whole_dur={dai:.2f}[b1];[b0][b1]amix=inputs=2:normalize=0:duration=first,alimiter=limit=.89:level=0,afade=t=out:st={dai - .16:.2f}:d=0.16[b];[1:v]setpts=PTS-STARTPTS[g2];[2:a]{do_am(p2)}[b2];[3:v]scale=312:-1:flags=lanczos,format=rgba,colorchannelmixer=aa=.94[l];[g2][l]overlay=38:108:format=auto,format=yuv420p[g3];[g][b][g3][b2]concat=n=2:v=1:a=1[v0][a0];[v0]split[v][w];[w]{WEB}[v2];[a0]asplit[a][a2]"
    ch("ffmpeg", "-y", "-v", "error", "-i", goc, "-i", h2, "-i", p2, "-i", ghep.LOGO, "-i", dap, "-filter_complex", fc, *RA2(ma, f"{D}/{ma}.moi.mp4", [*MAU, "-t", f"{dai + d2:.2f}", "-metadata", f"title={L['ten']} – EduHistory Studio", "-movflags", "+faststart"], dai + d2))
if __name__ == "__main__":
    for ma in sys.argv[1:]:
        if os.path.exists(f"/tmp/sx_{ma}.xong"): continue
        t = time.time()
        try:
            if int(ma[3:]) < 41: lai_cu(ma); open(f"/tmp/sx_{ma}.xong", "w").write("1"); print("XONG", ma, f"làm lại {time.time() - t:.0f} giây", flush=True); continue
            LAP('lap', ma); ch("node", "san_khau/quay.mjs", ma, "--fps", "24", "--tile", ".75"); t2 = time.time(); xuat(ma); open(f"/tmp/sx_{ma}.xong", "w").write("1"); print("XONG", ma, f"quay {t2 - t:.0f} + ghép {time.time() - t2:.0f} giây", flush=True)
        except Exception as e: print("HỎNG", ma, repr(e)[:300], flush=True)
