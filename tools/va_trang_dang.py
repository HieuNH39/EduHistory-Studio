"""Vá lỗi trên cây trang tĩnh: chạy như nhau cho web/ (nhánh main) và bản đăng gh-pages."""
import re,sys,os,glob,json,html
root=sys.argv[1]; B='https://hieunh39.github.io/EduHistory-Studio/'
def rw(p,fn):
    s=open(p,encoding='utf-8').read(); t=fn(s)
    if t!=s: open(p,'w',encoding='utf-8').write(t); return 1
    return 0
n=0
def js(s):
    assert '    ve(false);\n' in s or '    ve(true);\n' in s
    s=s.replace('    ve(false);\n','    ve(true);\n')
    return s.replace('Làm lại (đảo thứ tự đáp án)','Làm lại')
print('js',rw(root+'/chung/js/thu-vien.js',js))
print('tt10',rw(root+'/chuyen-su/TT-10.html',lambda s:re.sub(r'<a href="SGK [^"]*"[^>]*>([^<]*)</a>',r'\1',s)))
print('tt08',rw(root+'/chuyen-su/TT-08.html',lambda s:re.sub(r'<li><a href="https://www\.cbc\.ca[^<]*</a></li>','',s)))
print('gooc',rw(root+'/tap/L9-B1-02.html',lambda s:s.replace('Gooc-ba-chốp','Goóc-ba-chốp')))
urls=[]
for p in sorted(glob.glob(root+'/**/*.html',recursive=True)):
    rel=os.path.relpath(p,root)
    if rel=='404.html': continue
    url=B+('' if rel=='index.html' else rel); urls.append(url)
    ma=os.path.basename(rel)[:-5]; anh=f'du-lieu/anh-bia/{ma}.jpg'
    img=B+(anh if os.path.exists(root+'/'+anh) else 'chung/img/chia-se.jpg')
    def og(s):
        if 'property="og:title"' in s: return s
        t=re.search(r'<title>(.*?)</title>',s,re.S)[1].strip(); d=re.search(r'<meta name="description" content="([^"]*)"',s); d=d[1] if d else ''
        g=(f'<link rel="canonical" href="{url}">\n<meta property="og:type" content="website">\n<meta property="og:site_name" content="EduHistory Studio">\n<meta property="og:locale" content="vi_VN">\n'
           f'<meta property="og:title" content="{t.replace(chr(34),"&quot;")}">\n<meta property="og:description" content="{d}">\n<meta property="og:url" content="{url}">\n<meta property="og:image" content="{img}">\n<meta name="twitter:card" content="summary_large_image">\n')
        return s.replace('</head>',g+'</head>',1)
    n+=rw(p,og)
print('og',n,len(urls))
open(root+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+'\n'.join(f'<url><loc>{u}</loc></url>' for u in urls)+'\n</urlset>\n')
G='/EduHistory-Studio/'
open(root+'/404.html','w').write(f'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Không tìm thấy trang | EduHistory Studio</title>
<meta name="robots" content="noindex"><link rel="icon" href="{G}chung/img/favicon-64.png">
<style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#10233F;color:#F2EBDD;font:18px/1.6 system-ui,sans-serif;text-align:center}}main{{padding:24px;max-width:34rem}}h1{{font-size:1.8rem;line-height:1.25}}a{{display:inline-block;margin:6px;padding:12px 20px;border-radius:10px;background:#F2EBDD;color:#10233F;font-weight:700;text-decoration:none}}</style></head>
<body><main><img src="{G}chung/img/logo.svg" alt="" width="88" height="88"><h1>Không tìm thấy trang này</h1><p>Đường dẫn có thể đã gõ sai. Em quay về thư viện rồi tìm theo tên bài hoặc nhân vật nhé.</p><p><a href="{G}">Về thư viện video</a><a href="{G}mo-phong/index.html">Xem mô phỏng</a></p></main></body></html>
''')
