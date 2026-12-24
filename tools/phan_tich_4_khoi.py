"""Chấm và phân tích thực nghiệm 4 khối (6E1/6A1, 7A1/7A3, 8A1/8A3, 9A3/9A4) từ chữ cái chép trên phiếu gốc.

    python3 tools/phan_tich_4_khoi.py <thư mục>     # đọc bai_lam.csv, hung_thu.csv, sus.csv; ghi ket_qua.json, ket_qua.md
bai_lam.csv : lop,ma,de,ngay,c1..c20   (de = 1 | 2 | 7; ô bỏ trống = 0 điểm; de 7 là đề sau 7 ngày, đúng thứ tự in trên phiếu)
hung_thu.csv: lop,ma,lan,c1..c12       (lan = 1 | 2; câu 3 và 8 tự đảo chiều)
sus.csv     : lop,ma,c1..c10
Chỉ tính trên học sinh có đủ các lần đo cần so sánh, và in số bị loại. Script không tạo, không điền thay số liệu.
Mỗi kết quả kiến thức tính hai lần: đủ 20 câu, và sau khi bỏ các câu trùng / gần trùng với câu luyện tập trên website."""
import json, os, sys
import numpy as np, pandas as pd
from scipy import stats

LOP = {'6E1': (6, 'TN'), '6A1': (6, 'ĐC'), '7A1': (7, 'TN'), '7A3': (7, 'ĐC'), '8A1': (8, 'TN'), '8A3': (8, 'ĐC'), '9A3': (9, 'TN'), '9A4': (9, 'ĐC')}
DAP = {6: ('CACDDBABCABCDABBADDC', 'AABDCAADCCBDBCBDABDC'), 7: ('CACDADABABCDCCBBDDAB', 'BADCADBCCDACDAABCDBB'),
       8: ('BCDCADBAABCDCBDADACB', 'DDBCBAACDACCBCAADBBD'), 9: ('BCDBBCDCCDACDAABADAB', 'CDCABBCBDBBADDACDCAA')}
THU_TU_7 = [7, 15, 2, 19, 11, 4, 17, 9, 1, 13, 20, 6, 14, 3, 10, 18, 5, 12, 16, 8]
TRUNG = {6: ({1, 2, 3, 4, 6, 8, 9}, {2, 4, 6}), 7: ({1, 4, 9, 10, 11, 12, 14, 17}, {2, 3, 6, 9, 10, 15}),
         8: ({2, 6, 7, 10}, {10}), 9: ({1, 2, 5, 9, 10}, {1, 10, 12})}


def cham(r, bo_trung):
    k = LOP[r.lop][0]; de = int(r.de); key = DAP[k][1 if de == 2 else 0]; bo = TRUNG[k][1 if de == 2 else 0] if bo_trung else set()
    dung = tong = 0
    for i in range(20):
        goc = THU_TU_7[i] if de == 7 else i + 1
        if goc in bo: continue
        tong += 1; dung += str(r[f'c{i+1}']).strip().upper() == key[goc - 1]
    return 10 * dung / tong


def so(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if min(len(a), len(b)) < 2: return None
    t = stats.ttest_ind(a, b, equal_var=False); s = np.sqrt(((len(a)-1)*a.var(ddof=1) + (len(b)-1)*b.var(ddof=1)) / (len(a)+len(b)-2))
    return dict(n_tn=len(a), n_dc=len(b), tb_tn=a.mean(), dlc_tn=a.std(ddof=1), tb_dc=b.mean(), dlc_dc=b.std(ddof=1), chenh=a.mean()-b.mean(),
                t=float(t.statistic), p=float(t.pvalue), d=float((a.mean()-b.mean())/s) if s else None)


def doc(tm, ten):
    p = os.path.join(tm, ten)
    if not os.path.exists(p): return None
    d = pd.read_csv(p, dtype=str).fillna(''); d['lop'] = d.lop.str.strip().str.upper(); d['ma'] = d.ma.str.strip().str.upper()
    la = set(d.lop) - set(LOP); assert not la, f'{ten}: lớp lạ {la}'
    kh = [c for c in ('lop', 'ma', 'de', 'lan') if c in d]; tr = d[d.duplicated(kh, keep=False)]
    assert tr.empty, f'{ten}: phiếu trùng\n{tr[kh]}'
    d['khoi'] = d.lop.map(lambda x: LOP[x][0]); d['nhom'] = d.lop.map(lambda x: LOP[x][1]); return d


def main():
    tm = sys.argv[1]; kq = {}; b = doc(tm, 'bai_lam.csv')
    def theo(d, cot):
        out = {}
        for k in (6, 7, 8, 9, 'gop'):
            x = d if k == 'gop' else d[d.khoi == k]
            x = x.dropna(subset=[cot]); r = so(x[x.nhom == 'TN'][cot], x[x.nhom == 'ĐC'][cot])
            if r: out[str(k)] = r
        return out
    if b is not None:
        for ten, bo in (('du_20_cau', False), ('bo_cau_trung_web', True)):
            c = b.copy(); c['diem'] = c.apply(cham, axis=1, bo_trung=bo)
            w = c.pivot(index=['khoi', 'lop', 'nhom', 'ma'], columns='de', values='diem').reset_index()
            for x in '127':
                if x not in w: w[x] = np.nan
            w['tien_bo'] = w['2'] - w['1']; w['giam'] = w['2'] - w['7']
            kq[ten] = {n: theo(w, v) for n, v in (('tien_kiem_tra', '1'), ('hau_kiem_tra', '2'), ('tien_bo_H1', 'tien_bo'), ('sau_7_ngay', '7'), ('giam_sau_7_ngay_H2', 'giam'))}
            kq[ten]['thieu_buoi'] = {str(l): int(g[['1', '2']].isna().any(axis=1).sum()) for l, g in w.groupby('lop')}
    h = doc(tm, 'hung_thu.csv')
    if h is not None:
        q = h[[f'c{i}' for i in range(1, 13)]].apply(pd.to_numeric, errors='coerce'); q[['c3', 'c8']] = 6 - q[['c3', 'c8']]
        du = q.dropna(); kq['cronbach_alpha'] = float(12/11*(1-du.var(ddof=1).sum()/du.sum(axis=1).var(ddof=1)))
        h['diem'] = q.mean(axis=1, skipna=False); w = h.pivot(index=['khoi', 'lop', 'nhom', 'ma'], columns='lan', values='diem').reset_index()
        if {'1', '2'} <= set(w): w['tang'] = w['2'] - w['1']; kq['hung_thu_tang_H3'] = theo(w, 'tang')
    s = doc(tm, 'sus.csv')
    if s is not None:
        q = s[[f'c{i}' for i in range(1, 11)]].apply(pd.to_numeric, errors='coerce')
        s['sus'] = sum((q[f'c{i}'] - 1) if i % 2 else (5 - q[f'c{i}']) for i in range(1, 11)) * 2.5; x = s.sus.dropna()
        kq['sus_H4'] = dict(n=len(x), tb=x.mean(), dlc=x.std(ddof=1), theo_khoi={str(k): float(v) for k, v in s.groupby('khoi').sus.mean().items()})
    if not kq: sys.exit('Chưa có tệp số liệu – không phân tích.')
    json.dump(kq, open(os.path.join(tm, 'ket_qua.json'), 'w'), ensure_ascii=False, indent=1, default=float)
    f = lambda v: f'{v:.2f}'.replace('.', ','); L = ['# Kết quả thực nghiệm (tính từ phiếu gốc)']
    for bo in ('du_20_cau', 'bo_cau_trung_web'):
        for ten, v in kq.get(bo, {}).items():
            if ten == 'thieu_buoi': L += ['', f'Thiếu buổi 1 hoặc 3: {v}']; continue
            L += ['', f'## {ten} – {bo}', '| Khối | n TN/ĐC | TN | ĐC | Chênh | p | d |', '|---|---|---|---|---|---|---|']
            L += [f"| {k} | {r['n_tn']}/{r['n_dc']} | {f(r['tb_tn'])} ± {f(r['dlc_tn'])} | {f(r['tb_dc'])} ± {f(r['dlc_dc'])} | {f(r['chenh'])} | {r['p']:.4f} | {f(r['d'] or 0)} |" for k, r in v.items()]
    for k in ('hung_thu_tang_H3', 'cronbach_alpha', 'sus_H4'):
        if k in kq: L += ['', f'## {k}', '```', json.dumps(kq[k], ensure_ascii=False, indent=1, default=float), '```']
    open(os.path.join(tm, 'ket_qua.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[:14]))


if __name__ == '__main__':
    main()
