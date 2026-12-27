import glob,re
code='<section id="boot-img" style="max-width:900px;margin:20px auto;padding:0 8px;text-align:center"><img src="boot.webp" style="width:100%;border-radius:16px;border:1px solid #00ff8855;box-shadow:0 0 20px #00ff8833"></section>'
for f in glob.glob('*.html'):
 if f=='anim.html': continue
 h=open(f).read()
 h=re.sub(r'<section id="boot-img">.*?</section>','',h,flags=re.S)
 h=h.replace('<!--anim-->',code+'<!--anim-->',1) if '<!--anim-->' in h else (h.replace('</body>',code+'</body>') if '</body>' in h else h+code)
 open(f,'w').write(h)
 print(f,'boot dala')
