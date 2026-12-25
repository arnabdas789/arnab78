import os,shutil,re
if not os.path.exists('index.html') or os.path.getsize('index.html')<1000:
 shutil.copy('index_backup.html','index.html'); print('blank fixed')
h=open('index.html').read()
h=re.sub(r'<img (?![^>]*onerror)', '<img onerror="this.style.display=\'none\'" ', h)
open('index.html','w').write(h)
for u in sorted(set(re.findall(r'(?:src|href)="([^"#]+)"',h))):
 if not u.startswith(('http','mailto','tel','data:','upi:')) and not os.path.exists(u.split('?')[0].lstrip('/')):
  print('missing:',u)
print('done')
