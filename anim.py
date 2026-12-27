import glob,re
code=open('anim.html').read()
for f in glob.glob('*.html'):
 h=open(f).read()
 h=re.sub(r'<!--anim-->.*?<!--/anim-->','',h,flags=re.S)
 h=h.replace('</body>',code+'</body>') if '</body>' in h else h+code
 open(f,'w').write(h)
 print(f,'live animation')
