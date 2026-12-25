"""Kịch bản → giọng đọc → mốc từng từ → lịch dựng (timeline.json): cảnh, phụ đề, tiếng động, khẩu hình.
Chạy: python3 san_khau/lap_lich.py TT-14"""
import os, re, sys, json, hashlib, subprocess, unicodedata, difflib
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path[:0] = [HERE, os.path.join(ROOT, "pipeline")]
import kich_ban
RA = os.path.join(ROOT, "renders/san_khau"); SR = 48000
# người nói → (giọng VieNeu, tốc độ, nâng cao độ theo nửa cung)
GIONG = {"kc": ("Anh Khôi", 1.05, 0), "Sứ giả": ("Minh Đức", 1.08, 0), "Nguyễn Hiền": ("Mạnh Dũng", 1.05, 4.5), "Sứ nhà Minh": ("Minh Triết", 1.05, 0),
         "Tướng giặc": ("Phạm Tuyên", 1.08, -1), "Yết Kiêu": ("Quốc Tuấn", 1.1, 0), "Triệu Quang Phục": ("Xuân Vĩnh", 1.05, 0), "Hồ Nguyên Trừng": ("Hải Đăng", 1.05, 0),
         "Vua Lý Thánh Tông": ("Thiện Minh", 1.06, 0), "Săm-pô-li-ông": ("Adam", 1.1, 1), "Công chúa": ("Đoan Trang", 1.08, 1.5), "Lính Đức": ("Adam", 1.05, 0),
         "Bà nông dân": ("Kim Thanh", 1.08, -1), "Ga-ga-rin": ("Hải Đăng", 1.08, 0), "Vua Pháp": ("Minh Đức", 1.08, 0), "Mông-gôn-phi-ê": ("Đức Trí", 1.1, 0),
         "Quan nhà Minh": ("Minh Triết", 1.08, 0), "Hoàng đế nhà Minh": ("Minh Đức", 1.06, 0), "Pác-măng-chi-ê": ("Đức Trí", 1.08, 0), "Lính nhà Trần": ("Quốc Tuấn", 1.1, 0), "Phạm Ngũ Lão": ("Xuân Vĩnh", 1.06, 0), "Vua Nguyên": ("Phạm Tuyên", 1.06, 0),
         "Mạc Đĩnh Chi": ("Hải Đăng", 1.06, 0), "Phùng Hưng": ("Quốc Tuấn", 1.05, 0), "Vua Trần": ("Thiện Minh", 1.05, 0), "Trần Quốc Toản": ("Mạnh Dũng", 1.06, 3), "Nông dân Úc": ("Kim Thanh", 1.1, 0), "Thiếu tá": ("Minh Đức", 1.1, 0), "Quan thành phố": ("Minh Triết", 1.06, 0),
         "Giáo sư": ("Thiện Minh", 1.05, 0), "Lớt-xtích": ("Adam", 1.1, 0), "Đô đốc Anh": ("Minh Đức", 1.08, -1), "Quốc vương": ("Hải Đăng", 1.08, 0), "Bác nông dân": ("Quốc Tuấn", 1.12, 1), "Lính Bô-lô-nha": ("Đức Trí", 1.1, 0), "Lính Mô-đê-na": ("Mạnh Dũng", 1.1, 0),
         "Đinh Bộ Lĩnh": ("Mạnh Dũng", 1.06, 4), "Bà cụ": ("Kim Thanh", 1.03, -1.5), "Cao Bá Quát": ("Mạnh Dũng", 1.06, 2), "Người xin chức": ("Đức Trí", 1.12, 0), "Trần Thủ Độ": ("Xuân Vĩnh", 1.04, -.5)}

GIONG.update(getattr(kich_ban.kich_ban_2, "GIONG2", {}))   # vai của đợt 2
CHAM, KHUNG_LAI = .93, 0         # 25/12: thầy góp ý nói hơi nhanh → chậm 7%; nhịp khựng {hen} ở giữa phim: thầy yêu cầu bỏ, phim chạy liền mạch (0 = tắt; loạt ôn thi tự đặt lại để đếm ngược)
def tach(cau):
    """→ (chữ đọc, danh sách từ: {w, cat, nhan, tieng})"""
    toks, cat, tieng, nhan = [], 0, [], False
    for m in re.finditer(r"\||\{([^}]*)\}|\*|[^\s|{}*]+", cau):
        s = m.group(0)
        if s == "|": cat += 1
        elif s[0] == "{": tieng.append(m.group(1))
        elif s == "*": nhan = not nhan
        elif re.fullmatch(r"[.,!?…:;]+", s) and toks: toks[-1]["w"] += s
        else: toks.append(dict(w=s, cat=cat, nhan=nhan, tieng=[t for t in tieng if t])); cat, tieng = 0, []
    return " ".join(t["w"] for t in toks), toks

def giong(ng, chu):
    import tts_vieneu as T
    ten, nhanh, cao = GIONG[ng]; nhanh = round(nhanh * CHAM, 4); T.CFG["tts"]["vieneu_voices"]["_sk_" + ten] = ten
    moi = chu.replace("…", ",").replace(" ,", ","); goc = T.line_wav("_sk_" + ten, moi)
    ra = os.path.join(RA, "_giong", hashlib.sha1(f"{goc}{nhanh}{cao}v2".encode()).hexdigest()[:16] + ".wav"); os.makedirs(os.path.dirname(ra), exist_ok=True)
    if not os.path.exists(ra):
        k = 2 ** (cao / 12); f = f"asetrate={int(SR * k)},aresample={SR},atempo={nhanh / k:.4f}," if cao else f"atempo={nhanh},"
        cat = f + "silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse"; ln = "loudnorm=I=-17:TP=-2:LRA=8"; q = f"{ra}.{os.getpid()}.wav"; a = ["ffmpeg", "-y", "-v", "error", "-nostdin", "-i"]; z = ["-ar", str(SR), "-ac", "1"]
        try: subprocess.run([*a, goc, "-af", cat + "," + ln, *z, q], check=True, timeout=25)
        except subprocess.TimeoutExpired: subprocess.run([*a, goc, "-af", cat, *z, q + ".1.wav"], check=True, timeout=60); subprocess.run([*a, q + ".1.wav", "-af", ln, *z, q], check=True, timeout=60); os.remove(q + ".1.wav")   # vài câu làm ffmpeg kẹt khi gộp areverse với loudnorm → tách hai bước
        os.replace(q, ra)   # ghi xong mới đổi tên: bị ngắt giữa chừng không để lại tệp hỏng
    return ra

_w = None
def whisper():
    global _w
    if _w is None:
        from faster_whisper import WhisperModel
        _w = WhisperModel("small", compute_type="int8", cpu_threads=2)
    return _w
def _ch(s): return re.sub(r"[^\w]", "", unicodedata.normalize("NFC", s).lower())
def deu(tu, D):
    """Mốc ước theo độ dài chữ (dấu câu nghỉ lâu hơn) – để soi bản nhận dạng có trôi không."""
    dt = lambda s: len(s) - (d := sum(q.isdigit() for q in s)) + {0: 0, 1: 3, 2: 7, 3: 11}.get(d, 16)   # số viết bằng chữ số đọc dài hơn nhiều so với số kí tự
    c = [dt(_ch(x)) + 1.5 + (3 if x[-1] in ".,!?…:" else 0) for x in tu]; S = sum(c); a = .02; M = []
    for x in c: e = a + (D - .04) * x / S; M.append([a, e - .02]); a = e
    return M
def moc_tu(wav, tu):
    """Mốc (đầu, cuối) của từng từ: khớp bản nhận dạng với lời đã biết, thiếu thì nội suy theo độ dài chữ."""
    x, _ = sf.read(wav, dtype="float32"); D = len(x) / SR; cache = wav[:-4] + ".json"; key = " ".join(tu); U = deu(tu, D)
    dat = lambda M: abs(M[-1][1] - D) < .9 and max(abs(m[0] - u[0]) for m, u in zip(M, U)) < max(.9, .16 * D)
    if os.path.exists(cache) and (c := json.load(open(cache)))["k"] == key and dat(c["m"]): return c["m"], D
    y = np.interp(np.arange(0, D, 1 / 16000), np.arange(len(x)) / SR, x).astype(np.float32); A = [_ch(t) for t in tu]
    for lan, o in enumerate((dict(beam_size=3, initial_prompt=key[:180]), dict(beam_size=5), dict(beam_size=5, initial_prompt=key[:60], temperature=.2))):
        seg, _ = whisper().transcribe(y, language="vi", word_timestamps=True, condition_on_previous_text=False, **o)
        H = [(_ch(p), w.start, w.end) for s in seg for w in s.words for p in [w.word] if _ch(p)]; M = [None] * len(tu)
        for tag, i0, i1, j0, j1 in difflib.SequenceMatcher(None, A, [h[0] for h in H], autojunk=False).get_opcodes():
            if tag == "equal" or (tag == "replace" and i1 - i0 == j1 - j0):
                for a, b in zip(range(i0, i1), range(j0, j1)): M[a] = [H[b][1], H[b][2]]
        i = 0
        while i < len(M):
            if M[i]: i += 1; continue
            j = i
            while j < len(M) and not M[j]: j += 1
            t0 = M[i - 1][1] if i else 0.02; t1 = M[j][0] if j < len(M) else D; w = [len(A[q]) + 1.5 for q in range(i, j)]; a = t0
            for q, ww in zip(range(i, j), w): b = a + max(t1 - t0, .05) * ww / sum(w); M[q] = [a, b]; a = b
            i = j
        for q in range(1, len(M)): M[q][0] = max(M[q][0], M[q - 1][0] + .04); M[q][1] = max(M[q][1], M[q][0] + .05)
        if dat(M): break
    else: print("  mốc từ ước lượng:", key[:60], flush=True); M = U
    json.dump({"k": key, "m": M}, open(cache, "w"), ensure_ascii=False); return M, D

def doc(ng, chu, tk): f = giong(ng, chu); return (f, *moc_tu(f, [x["w"] for x in tk]))   # loạt 2H thay bằng bản có nhấn nhá, ngắt nghỉ
def lap(ma, nghi=.3, C=None):
    nhu = C is not None; C = C or kich_ban.C[ma]; t = .3 if nhu else .12; tu, canh, tieng, noi, mieng, wav, hen = [], [0.0], [], [], {}, [], []
    for k, (ng, cau) in enumerate(C["loi"]):
        chu, tk = tach(cau); f, m, D = doc(ng, chu, tk)
        x, _ = sf.read(f, dtype="float32"); e = np.sqrt(np.convolve(x ** 2, np.ones(1600) / 1600, "same")); e = e / (np.percentile(e, 97) + 1e-6); dau = 0.0
        def doan(s0, s1):   # một đoạn giọng [s0, s1) của câu đặt ở t + s0
            wav.append([f, round(t + s0, 4), ng, round(s0, 4), round(s1, 4)]); noi.append([ng, t + s0, t + s1, k]); mieng.setdefault(ng, []).append([round(t + s0, 3), [round(float(min(v, 1)), 2) for v in e[int(s0 * SR):int(s1 * SR):1600]]])
        for i, (q, (a, b)) in enumerate(zip(tk, m)):
            if KHUNG_LAI and "hen" in q["tieng"]:
                c = max((m[i - 1][1] + a) / 2, a - .09) if i else 0.0
                if i: doan(dau, c)
                hen.append([round(t + c + .02, 3), round(t + c + KHUNG_LAI, 3)]); dau = c; t += KHUNG_LAI
            if q["cat"] and (tu or i): canh.append(round(max(t + a - .07, canh[-1] + (.7 if nhu or int(ma[3:]) > 40 else .25)), 3))
            for s in q["tieng"]:
                if s != "hen": tieng.append([round(t + a, 3), s])
            tu.append(dict(w=q["w"], a=round(t + a, 3), b=round(t + b, 3), n=int(q["nhan"]), g=ng, k=k))
        doan(dau, D)
        t += D + (.34 if k == len(C["loi"]) - 1 else nghi + (.1 if ng != "kc" or (k + 1 < len(C["loi"]) and C["loi"][k + 1][0] != "kc") else 0))
    tong = round(t + 1.0, 3); L = dict(ma=ma, dai=tong, canh=canh, tu=tu, tieng=tieng, noi=noi, mieng=mieng, wav=wav, hen=hen, **({} if nhu else dict(mo=int(int(ma[3:]) > 40), vong=C.get("vong", 0))), nhac=C.get("nhac"), nen_am=C.get("nen_am", []), ten=C.get("ten", ""), ghi=C.get("ghi", ""))
    if L.get('vong'): L['dai'] = round(tu[-1]['b'] + .16, 3)   # hết câu lửng là vòng lại ngay
    if nhu: g = tu[-1]["b"] + .06; L.update(nhu=1, ngat=round(g, 3), dai=round(g + 1.35, 3), phim=C["phim"], chon=C["chon"], lien=C.get("lien", 0), ma=ma)
    os.makedirs(os.path.join(RA, ma), exist_ok=True); json.dump(L, open(os.path.join(RA, ma, "lich.json"), "w"), ensure_ascii=False); return L

def lap_nhu(ma):
    """Đoạn hé tập sau: NHU[ma] = (lời đọc bị cắt ngang ở chỗ gay cấn, [(cảnh, lệch giây)…] mượn từ chính tập <ma>)."""
    chu, chon, *lien = kich_ban.NHU[ma]; return lap("N-" + ma, C=dict(lien=int(bool(lien)), loi=[["kc", chu]], phim=ma, chon=[list(x) if isinstance(x, (list, tuple)) else [x, .15] for x in chon]))

if __name__ == "__main__":
    for ma in sys.argv[1:] or list(kich_ban.C):
        L = lap(ma); d = np.diff(L["canh"] + [L["dai"]]); print(ma, L["dai"], "s |", len(L["canh"]), "cảnh |", " ".join(f"{x:.1f}" for x in d), flush=True)
