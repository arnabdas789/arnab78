import glob,re
pat=re.compile(r'(<iframe[^>]*open\.spotify\.com/embed/(track|album|playlist)/([A-Za-z0-9]+)[^>]*></iframe>)')
for f in glob.glob('*.html'):
 if 'backup' in f: continue
 s=open(f).read()
 if 'open.spotify.com/embed' in s and 'Gaana na chale to yahan' not in s.split('open.spotify.com/embed')[1][:500]:
  def rep(m):
   tag=m.group(1)
   if 'id=' not in tag: tag=tag.replace('<iframe','<iframe id="splayer"',1)
   return tag+'<a href="https://open.spotify.com/'+m.group(2)+'/'+m.group(3)+'" target="_blank" style="display:block;text-align:center;color:#3ddc84;padding:10px;font-size:14px">Gaana na chale to yahan click karo ↗</a>'
  s2,n=pat.subn(rep,s)
  if n:
   open(f,'w').write(s2)
   print('spotify direct',f,n)
