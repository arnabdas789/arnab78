import glob,re
apps=[('ChatGPT','#10a37f','AI'),('Claude','#d97757','Cl'),('Gemini','#4285f4','Ge'),('Llama','#0467df','Ll'),('Hugging Face','#e6b800','HF'),('LangChain','#1c3c3c','LC'),('Ollama','#333','Ol'),('Pinecone','#0e4a4a','Pc'),('Chroma','#ff6a00','Ch'),('CrewAI','#ff5a5f','Cr'),('AutoGen','#0078d4','AG'),('RAG','#7d2ae8','RAG')]
cards=''
for n,c,s in apps:
 cards+=f'<div style="background:#1a1a1a;border:1px solid #333;border-radius:14px;padding:16px 10px;text-align:center"><div style="width:42px;height:42px;margin:auto;border-radius:10px;background:{c};color:#fff;font-weight:bold;line-height:42px">{s}</div><p style="color:#fff">{n}</p></div>'
code='<section id="llm-section" style="max-width:900px;margin:30px auto;padding:0 16px;font-family:sans-serif"><h2 style="color:#fff">LLMs, RAG and Agentic Systems</h2><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:12px">'+cards+'</div></section>'
for f in glob.glob('*.html'):
 h=open(f).read()
 h=re.sub(r'<section id="llm-section">.*?</section>','',h,flags=re.S)
 h=h.replace('</body>',code+'</body>')
 open(f,'w').write(h)
 print(f,'done')
