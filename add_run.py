import glob,re
code='''<style id="run-css">@keyframes runtext{from{transform:translateX(100%)}to{transform:translateX(-100%)}}#runbar{overflow:hidden;background:#000;border-bottom:1px solid #00ff88;padding:8px 0;position:sticky;top:0;z-index:99}#runbar div{display:inline-block;white-space:nowrap;color:#00ff88;font-family:monospace;font-weight:bold;animation:runtext 12s linear infinite}</style><div id="runbar"><div>Assalamu alaikum guys &nbsp;•&nbsp; Hello friends &nbsp;•&nbsp; Kamon acho bhai &nbsp;•&nbsp; From Kolkata, India &nbsp;•&nbsp; ARNAB &nbsp;•&nbsp;</div></div>'''
for f in glob.glob('*.html'):
 if f=='anim.html': continue
 h=open(f).read()
 h=re.sub(r'<style id="run-css">.*?</div></div>','',h,flags=re.S)
 h=re.sub(r'(<body[^>]*>)',r'\1'+code,h,count=1) if '<body' in h else code+h
 open(f,'w').write(h)
 print(f,'running text lagaya')
