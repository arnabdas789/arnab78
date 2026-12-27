import glob
code=open('index.html').read().split('<section id="llm-section"')[1].split('</section>')[0]
code='<section id="llm-section"'+code+'</section>'
for f in glob.glob('*.html'):
 h=open(f).read()
 if 'llm-section' in h: continue
 h=h.replace('</body>',code+'</body>') if '</body>' in h else h+code
 open(f,'w').write(h)
 print(f,'lagaya')
