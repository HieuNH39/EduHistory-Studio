"""Hoà âm + ghép: giọng, tiếng động đúng chữ, vút nhẹ ở mỗi lần cắt, nền không gian, nhạc tự hạ khi có lời.
python3 san_khau/ghep.py TT-14 → renders/san_khau/TT-14/TT-14.mp4 (1080×1920, 30 fps, −14 LUFS)"""
import os, sys, json, subprocess, hashlib
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path[:0] = [HERE, os.path.join(ROOT, "pipeline")]
from am_thanh import su_kien as K, giao_dien as G, nen as N, nguon as Q, dsp as D
SR = 48000; RA = os.path.join(ROOT, "renders/san_khau"); LOGO = os.path.join(ROOT, "brand/logo/final/eduhistory-watermark-pill.png"); SANG = {"TT-14": "eq=gamma=1.1:saturation=1.05", "TT-22": "eq=gamma=1.08:saturation=1.04"}
st = lambda x: x if getattr(x, "ndim", 1) == 2 else np.stack([x, x], 1)
def dinh(x, d=.9): return (x / (np.abs(x).max() + 1e-9) * d).astype(np.float32)
def _t(d): return np.arange(int(d * SR)) / SR
def truot(r):  # còi trượt xuống kiểu hài
    t = _t(.62); f = 880 * np.exp(-t * 2.6); x = np.sin(2 * np.pi * np.cumsum(f * (1 + .02 * np.sin(2 * np.pi * 7 * t))) / SR) * np.minimum(1, t / .02) * np.exp(-t * 2.2); return st(x + .25 * np.sin(2 * np.pi * np.cumsum(2 * f) / SR) * np.exp(-t * 4))
def boom(r):   # nhát đập trầm điện ảnh
    t = _t(1.3); f = 42 + 90 * np.exp(-t * 18); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.6); n = r.standard_normal(len(t)) * np.exp(-t * 26) * .35; return st(np.tanh(1.8 * (x + D.lp(n, 1800))))
def vach(r):   # quệt bút
    t = _t(.42); n = D.bp(r.standard_normal(len(t)), 1700, 6200) * np.sin(np.pi * np.minimum(t / .42, 1)) ** .7 * (1 + .6 * np.sin(2 * np.pi * 34 * t)); return st(n)
def da(r):     # đá rơi
    t = _t(.4); x = sum(np.sin(2 * np.pi * f * t + r.uniform(0, 6)) * np.exp(-t * k) * a for f, k, a in [(95, 16, 1), (230 * r.uniform(.9, 1.1), 28, .7), (610 * r.uniform(.9, 1.1), 46, .4), (1450, 70, .25)]); return st(x + D.bp(r.standard_normal(len(t)), 500, 4000) * np.exp(-t * 55) * .7)
def phong(r):  # tên lửa phụt lửa
    t = _t(3.2); n = D.lp(D.on_nau(len(t), r), 900) + .35 * D.bp(r.standard_normal(len(t)), 300, 2600); return st(n * np.minimum(1, t / .5) * np.exp(-np.maximum(t - 1.6, 0) * 1.6))
def bich(r):
    t = _t(.35); return st(np.sin(2 * np.pi * np.cumsum(60 + 120 * np.exp(-t * 40)) / SR) * np.exp(-t * 14) + D.lp(r.standard_normal(len(t)), 900) * np.exp(-t * 40) * .5)
def cat(r):    # vút rất nhẹ khi cắt cảnh
    t = _t(.26); return st(D.bp(r.standard_normal(len(t)), 700, 5200) * np.sin(np.pi * t / .26) ** 2)
def xoet(r):   # xắn đất
    t = _t(.38); return st(D.bp(r.standard_normal(len(t)), 500, 3800) * np.sin(np.pi * np.minimum(t / .38, 1)) ** .6 * (1 + .5 * np.sign(np.sin(2 * np.pi * 21 * t))) + .5 * D.lp(r.standard_normal(len(t)), 400) * np.exp(-t * 14))
def chuong_xe(r):
    t = _t(.9); e = lambda d: np.where(t > d, np.exp(-np.maximum(t - d, 0) * 9), 0); return st(sum(np.sin(2 * np.pi * f * t) * a for f, a in [(2350, 1), (3170, .6), (4720, .35)]) * (e(0) + e(.13) * .9 + e(.42) + e(.55) * .9))
def coi(r):    # còi hú
    t = _t(1.3); f = 520 + 260 * np.sin(2 * np.pi * 1.15 * t - 1.4); return st(np.tanh(1.5 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.minimum(1, t / .12) * np.minimum(1, (1.3 - t) / .3))
def meo(r):
    t = _t(.6); f = 620 + 340 * np.sin(np.pi * np.minimum(t / .6, 1)) ; x = np.sin(2 * np.pi * np.cumsum(f) / SR) + .5 * np.sin(4 * np.pi * np.cumsum(f) / SR) + .25 * np.sin(6 * np.pi * np.cumsum(f) / SR); return st(x * np.sin(np.pi * np.minimum(t / .6, 1)) ** .8)
def gau(r):    # sủa hai tiếng
    t = _t(.62); x = np.zeros(len(t));
    for d in (0, .3): q = np.maximum(t - d, 0); x += np.where((t > d) & (q < .2), np.sin(2 * np.pi * np.cumsum(430 - 900 * q) / SR) * np.sin(np.pi * np.minimum(q / .2, 1)) + .5 * r.standard_normal(len(t)) * np.exp(-q * 22), 0)
    return st(np.tanh(2 * x))
def xet(r):    # tia điện / nhiễu máy
    t = _t(.5); return st(np.sign(np.sin(2 * np.pi * 110 * t)) * (r.random(len(t)) > .55) * np.exp(-t * 5) + D.bp(r.standard_normal(len(t)), 2500, 9000) * np.exp(-t * 9))
def cat_(r):   # kéo cắt
    t = _t(.3); x = np.zeros(len(t))
    for d in (0, .14): q = np.maximum(t - d, 0); x += np.where(t > d, D.bp(r.standard_normal(len(t)), 3000, 9000) * np.exp(-q * 40), 0)
    return st(x)
def tay(r):    # vỗ tay
    t = _t(1.5); x = np.zeros(len(t)); n = D.bp(r.standard_normal(len(t)), 900, 5200)
    for _ in range(46): i = int(r.uniform(0, 1.3) * SR); k = min(1500, len(t) - i); x[i:i + k] += n[i:i + k] * np.exp(-np.arange(k) / 260) * r.uniform(.4, 1)
    return st(x * np.minimum(1, (1.5 - t) / .4))
def rung_(r):  # đất rung, tiếng ầm dài
    t = _t(2.4); return st(D.lp(D.on_nau(len(t), r), 220) * np.minimum(1, t / .3) * np.exp(-np.maximum(t - 1.1, 0) * 2))
def voi_(r):   # voi rống
    t = _t(1.1); f = 330 + 260 * np.sin(np.pi * np.minimum(t / .9, 1)) ** .6 + 14 * np.sin(2 * np.pi * 27 * t); x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .5 + np.sin(4 * np.pi * np.cumsum(f) / SR) * .5; return st(D.bp(x + .3 * r.standard_normal(len(t)), 300, 3600) * np.minimum(1, t / .05) * np.minimum(1, (1.1 - t) / .3))
def xu(r):     # đồng xu leng keng
    t = _t(.8); x = np.zeros(len(t))
    for d in (0, .09, .17, .3): q = np.maximum(t - d, 0); f = r.uniform(3400, 5200); x += np.where(t > d, (np.sin(2 * np.pi * f * q) + .6 * np.sin(2 * np.pi * f * 1.47 * q)) * np.exp(-q * 16), 0)
    return st(x)
def giot(r):   # giọt nước
    t = _t(.5); x = np.zeros(len(t))
    for d, f in ((0, 900), (.2, 1150)): q = np.maximum(t - d, 0); x += np.where(t > d, np.sin(2 * np.pi * (f * q + 1400 * q * q)) * np.exp(-q * 26), 0)
    return st(x)
def bo_(r):    # bò kêu
    t = _t(1.1); f = 150 + 45 * np.sin(np.pi * np.minimum(t / 1.1, 1)) + 5 * np.sin(2 * np.pi * 6 * t); p = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(k * p) / k ** .8 for k in range(1, 9)); return st(D.lp(x, 1100) * np.sin(np.pi * np.minimum(t / 1.1, 1)) ** .5)
def bip(r):    # máy tính bíp bíp
    t = _t(.5); return st(np.sign(np.sin(2 * np.pi * np.where(t < .2, 880, 1180) * t)) * ((t < .12) | ((t > .2) & (t < .36))) * .7)
def may(r):    # động cơ ầm ì
    t = _t(1.8); f = 58 + 14 * np.minimum(t, 1); p = np.cumsum(f) / SR; return st(D.lp((2 * (p % 1) - 1) + .5 * r.standard_normal(len(t)), 520) * np.minimum(1, t / .25) * np.minimum(1, (1.8 - t) / .5))
def tim(r):    # tim đập: thình-thịch
    t = _t(.5); x = np.zeros(len(t))
    for d, k in ((0, 1), (.17, .75)): q = np.maximum(t - d, 0); x += np.where(t > d, k * np.sin(2 * np.pi * np.cumsum(46 + 60 * np.exp(-q * 45)) / SR) * np.exp(-q * 19), 0)
    return st(np.tanh(2.2 * x))
def am_nhu(ma, L, loi, hu, r):
    """Âm đoạn hé tập sau: vút mở đầu → nền trầm dâng dần → giọng bị cắt → boom."""
    n = len(loi); t = np.arange(n) / SR; g = L["ngat"]; u = np.clip(t / g, 0, 1); tr = np.where(t < g, 1, np.exp(-np.maximum(t - g, 0) * 14)); nen = (np.sin(2 * np.pi * 55 * t) + .7 * np.sin(2 * np.pi * 82.4 * t + .4) + .4 * np.sin(2 * np.pi * 110.6 * t)) * (.10 + .10 * u) * (1 + .3 * np.sin(2 * np.pi * 6 * t)) * tr
    x = D.bp(r.standard_normal(n), 900, 5200) * (u ** 4) * .16 * (t < g); f = 180 + 620 * u ** 3; x += np.sin(2 * np.pi * np.cumsum(f) / SR) * u ** 3 * .07 * (t < g); mix = loi * 1.12 + hu + st(nen.astype(np.float32)) + st(x.astype(np.float32)); q = np.zeros_like(mix)
    cong(q, G.vut(r, .6), .0, .5); cong(q, boom(r), g - .02, 1.05); cong(q, D.bp(r.standard_normal(int(1.2 * SR)), 200, 2400) * np.exp(-_t(1.2) * 5), g, .12); mix = np.tanh((mix + q) * .9) / .9; m = int(.3 * SR); mix[-m:] *= (np.linspace(1, 0, m) ** 1.3)[:, None]; p = f"{RA}/{ma}/am.wav"; sf.write(p, mix, SR, subtype="PCM_24"); return p, L
BANG = {"xu": (xu, .3), "giot": (giot, .4), "bo_": (bo_, .4), "bip": (bip, .16), "may": (may, .6), "toe": (lambda r: K.te_nuoc(r, .6), .5), "voi": (voi_, .3), "xoet": (xoet, .5), "chuong_xe": (chuong_xe, .3), "coi": (coi, .22), "meo": (meo, .3), "gau": (gau, .45), "xet": (xet, .22), "cat": (cat_, .4), "tay": (tay, .4), "ram": (rung_, .9), "nghien": (lambda r: K.cot_ket(r), .28), "ding": (lambda r: G.chuong_bao(r, True), .34), "um": (lambda r: K.te_nuoc(r, 1.4), .85), "vach": (vach, .5), "da": (da, .55), "chuong": (lambda r: G.lap_lanh(r) if r.random() < 0 else G.chuong_bao(r, True), .45), "boom": (boom, .8),
        "trong": (lambda r: K.trong_tran(r, 1., .25), .7), "truot": (truot, .3), "bop": (lambda r: G.bop(r), .4), "go": (lambda r: K.go_nut(r, 1.), .5), "coc": (lambda r: Q.go_go(r), .55), "lua": (lambda r: K.lua_bung(r, 1.), .5), "tru": (lambda r: K.trong_hoi(r, "don", 2.2, .3), .55), "phao": (lambda r: K.phao(r, .3), .85),
        "reo": (lambda r: K.ho_reo(r, "xung_tran", 14, .5), .32), "ngua": (lambda r: K.vo_ngua(r, 1.8, 2), .5), "dao": (lambda r: K.guom(r, 1), .4), "lap": (lambda r: G.lap_lanh(r), .32), "gio": (lambda r: K.gio_cuon(r, 1.8), .45), "tich": (lambda r: G.tich(r), .4), "vut": (lambda r: G.vut(r, .6), .4), "bich": (bich, .6), "sai": (lambda r: G.chuong_bao(r, False), .32), "phong": (phong, .7), "luc": (boom, .5)}
def cong(bus, x, t, g):
    x = dinh(st(np.asarray(x, np.float32)), 1) * g; i = int(t * SR); 
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), len(bus) - i); 
    if n > 0: bus[i:i + n] += x[:n]
def am(ma):
    L = json.load(open(f"{RA}/{ma}/lich.json")); n = int(L["dai"] * SR); loi = np.zeros((n, 2), np.float32); hu = np.zeros_like(loi); r = np.random.default_rng(int(hashlib.md5(ma.encode()).hexdigest()[:8], 16))
    for f, t, ng, *cat_ in L["wav"]:
        x, _ = sf.read(f, dtype="float32"); i = int(t * SR)
        if cat_: x = x[int(cat_[0] * SR):int(cat_[1] * SR)].copy(); q = min(240, len(x) // 4); x[:q] *= np.linspace(0, 1, q); x[-q:] *= np.linspace(1, 0, q)
        m = min(len(x), n - i); loi[i:i + m] += x[:m, None]
    e = np.sqrt(np.convolve((loi[:, 0] ** 2)[::48], np.ones(120) / 120, "same")); d = np.clip(e / .03, 0, 1); k = 0; y = np.zeros_like(d)
    for i, v in enumerate(d): k += (v - k) * (.03 if v > k else .004); y[i] = k
    duck = np.interp(np.arange(n), np.arange(len(y)) * 48, y)[:, None].astype(np.float32)
    for t, ten in L["tieng"]: fn, g = BANG[ten]; cong(hu, fn(r), t - (.03 if ten != "phao" else .02), g)
    gan = [t for t, _ in L["tieng"]]
    for i, t in enumerate(L["canh"][1:]): cong(hu, cat(r), t - .12, .10 if all(abs(t - g) > .3 for g in gan) else .05)
    if L.get("nhu"): return am_nhu(ma, L, loi, hu, r)
    for a, b in L.get("hen", []): [cong(hu, tim(r), a + d, .95) for d in (.06, .62)]
    if L.get("mo"): cong(hu, boom(r), 0, .72); cong(hu, G.vut(r, .6), -.18, .42)   # cú mở đầu
    if L.get("vong"): cong(hu, G.vut(r, .6), L["dai"] - .55, .4)
    lui = .8 if L.get("vong") else 0; raw = subprocess.run(["ffmpeg", "-v", "error", "-stream_loop", "-1", "-i", f"{ROOT}/assets/music/{L['nhac']}.mp3", "-t", str(L["dai"] + lui), "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    nhac = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    if lui: d0 = int(lui * SR); dau_ = nhac[:d0].copy(); nhac = nhac[d0:]; m = min(int(.6 * SR), len(nhac)); g_ = np.linspace(0, 1, m)[:, None]; nhac = nhac[:n]; nhac[-m:] = nhac[-m:] * np.sqrt(1 - g_) + dau_[-m:] * np.sqrt(g_)   # nhạc cuối hoà vào đúng đoạn ngay trước nhạc đầu → vòng lại không gợn
    nhac = nhac[:n]; nhac = np.pad(nhac, ((0, n - len(nhac)), (0, 0))); nhac *= 10 ** ((-21 - D.lufs(nhac)) / 20); nhac *= 1 - .6 * duck
    for a, b in L.get("hen", []): i, j = int(a * SR), int(b * SR); q = int(.12 * SR); im = np.ones(n, np.float32); im[i:j] = .06; im[max(i - q, 0):i] = np.linspace(1, .06, min(q, i)); nhac *= im[:, None]   # nhạc nín lại khi khựng
    nen = np.zeros_like(loi)
    for a in L["nen_am"]: v = N.vong_lap(a); nen += np.resize(v, (n, 2)) * 10 ** (-9 / 20)
    mix = loi * 1.12 + hu * (1 - .15 * duck) + nhac + nen; fo = np.ones(n, np.float32); m = int(.35 * SR); fo[-m:] = 1 if L.get('vong') else np.linspace(1, 0, m) ** 1.5; mix *= fo[:, None]
    mix = np.tanh(mix * .9) / .9; p = f"{RA}/{ma}/am.wav"; sf.write(p, mix, SR, subtype="PCM_24"); return p, L
def ghep(ma):
    p, L = am(ma); q = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "loudnorm=I=-14:TP=-2:LRA=9:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; j = json.loads(q[q.rindex("{"):q.rindex("}") + 1])
    ln = f"loudnorm=I=-14:TP=-2:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    ra = f"{RA}/{ma}/{ma}.mp4"; cuoi = f"{RA}/{ma}/cuoi.mp4"; vao = ["-i", f"{RA}/{ma}/hinh.mp4", "-i", p, "-i", LOGO]; v = "[0:v]"
    if os.path.exists(cuoi):   # hình quay trước 25/12 còn chữ tên kênh + dòng chú thích: xoá chữ, thay cảnh cuối bằng bản quay lại (cuoi.mp4)
        a = int(open(f"{RA}/{ma}/cuoi.txt").read()); vao += ["-i", cuoi]; v = f"[0:v]trim=end_frame={a},setpts=PTS-STARTPTS,delogo=x=50:y=134:w=230:h=58[d];[3:v]setpts=PTS-STARTPTS[e];[d][e]concat=n=2:v=1:a=0[h];[h]"
    v += (SANG[ma] if ma in SANG else "null") + "[s];[2:v]scale=312:-1:flags=lanczos,format=rgba,colorchannelmixer=aa=.94[l];[s][l]overlay=38:108:format=auto[v]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *vao, "-filter_complex", v, "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-maxrate", "12M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-af", ln + ",aresample=48000", "-c:a", "aac", "-b:a", "192k", "-metadata", f"title={L['ten']} – EduHistory Studio", "-movflags", "+faststart", "-shortest", ra], check=True)
    print(ma, subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size", "-of", "csv=p=0", ra], capture_output=True, text=True).stdout.strip(), "| đo:", j["input_i"], "LUFS vào"); return ra
if __name__ == "__main__":
    for m in sys.argv[1:]: ghep(m)
