import re,glob
h=open('index.html').read()
m=re.search(r'<script id="watchdog">.*?</script>',h,re.S)
code=m.group(0)
for f in glob.glob('*.html'):
 if 'backup' in f: continue
 s=open(f).read()
 s=re.sub(r'<script id="watchdog">.*?</script>','',s,flags=re.S)
 if '</body>' in s:
  s=s.replace('</body>',code+'</body>')
 else:
  s=s+code
 open(f,'w').write(s)
 print('lag gaya',f)
