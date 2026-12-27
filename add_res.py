import glob,re
apps=[('LLMs','#10a37f','LLM'),('RAG','#7d2ae8','RAG'),('Agentic AI','#ff6a00','Ag'),('Machine Learning','#4285f4','ML'),('Deep Learning','#e91e63','DL'),('NLP','#009688','NLP'),('Computer Vision','#3f51b5','CV'),('Data Science','#150458','DS'),('Cybersecurity','#e91e63','Cy'),('Backend Systems','#339933','Be'),('MLOps','#0194e2','MO'),('AI Safety','#f44336','AI')]
cards=''
for n,c,s in apps:
 cards+=f'<div onclick="window.open(\'https://www.google.com/search?q={n}+research\',\'_blank\')" style="background:#1a1a1a;border:1px solid #333;border-radius:12px;padding:10px 2px;text-align:center;cursor:pointer;min-height:82px;box-sizing:border-box"><div style="width:30px;height:30px;margin:auto;border-radius:8px;background:{c};color:#fff;font-weight:bold;font-size:11px;line-height:30px">{s}</div><p style="color:#fff;font-size:10px;margin:6px 0 0">{n}</p></div>'
code='<section id="research-section" style="max-width:900px;margin:30px auto;padding:0 8px;font-family:sans-serif"><h2 style="color:#fff;font-size:20px">Research Interests</h2><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px">'+cards+'</div></section>'
for f in glob.glob('*.html'):
 h=open(f).read()
 h=re.sub(r'<section id="research-section">.*?</section>','',h,flags=re.S)
 h=h.replace('<!--anim-->',code+'<!--anim-->',1) if '<!--anim-->' in h else (h.replace('</body>',code+'</body>') if '</body>' in h else h+code)
 open(f,'w').write(h)
 print(f,'research dala')
