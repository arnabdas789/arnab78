import glob
for f in glob.glob('*.html'):
 if 'backup' in f: continue
 s=open(f).read()
 i=s.find('</html>')
 if i>-1 and len(s)>i+20:
  open(f,'w').write(s[:i+7]+'\n')
  print('saaf kiya',f,'extra',len(s)-i-7)
