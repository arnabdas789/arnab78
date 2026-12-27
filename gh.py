import glob
old="im.dataset.f=(+im.dataset.f||0)+1;"
new=old+"\nif(im.src.indexOf('github-readme-stats')>-1&&im.dataset.f>=2&&im.src.indexOf('six')<0){im.src=im.src.replace('github-readme-stats.vercel.app','github-readme-stats-six.vercel.app');return;}"
for f in glob.glob('*.html'):
 if 'backup' in f: continue
 s=open(f).read()
 if old in s and 'six' not in s:
  open(f,'w').write(s.replace(old,new))
  print('github fix',f)
