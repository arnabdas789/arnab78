import glob,re
code='''<style id="four-grid">
#extra-sections .grid,#hack-tools .grid,#llm-section>div,#rooted-apks>div,#root-apps>div{grid-template-columns:repeat(4,1fr)!important;gap:8px!important}
#extra-sections .card,#hack-tools .card,#llm-section>div>div,#rooted-apks>div>div,#root-apps>div>div{padding:10px 4px!important}
#extra-sections .card p,#hack-tools .card p,#llm-section p,#rooted-apks p,#root-apps p{font-size:11px!important;word-break:break-word}
#extra-sections .card img,#hack-tools .card img{width:32px!important;height:32px!important}
#extra-sections .icon{font-size:28px!important;line-height:32px!important}
</style>'''
for f in glob.glob('*.html'):
 h=open(f).read()
 h=re.sub(r'<style id="four-grid">.*?</style>','',h,flags=re.S)
 h=h.replace('</body>',code+'</body>') if '</body>' in h else h+code
 open(f,'w').write(h)
 print(f,'4 wala kiya')
