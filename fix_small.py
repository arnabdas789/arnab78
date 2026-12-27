import glob,re
code='''<style id="four-grid">
#extra-sections,#hack-tools,#llm-section,#rooted-apks,#root-apps{padding:0 8px!important}
#extra-sections .grid,#hack-tools .grid,#llm-section>div,#rooted-apks>div,#root-apps>div{display:grid!important;grid-template-columns:repeat(4,1fr)!important;gap:6px!important}
#extra-sections .card,#hack-tools .card,#llm-section>div>div,#rooted-apks>div>div,#root-apps>div>div{padding:8px 2px!important;width:auto!important;min-width:0!important}
#extra-sections .card p,#hack-tools .card p,#llm-section p,#rooted-apks p,#root-apps p{font-size:10px!important;margin:4px 0 0!important}
#extra-sections .card img,#hack-tools .card img{width:26px!important;height:26px!important}
#extra-sections .icon{font-size:22px!important;line-height:26px!important}
#llm-section>div>div>div,#rooted-apks>div>div>div{width:30px!important;height:30px!important;line-height:30px!important;font-size:12px!important}
</style>'''
for f in glob.glob('*.html'):
 h=open(f).read()
 h=re.sub(r'grid-template-columns:[^;"]+','grid-template-columns:repeat(4,1fr)',h)
 h=re.sub(r'<style id="four-grid">.*?</style>','',h,flags=re.S)
 h=h.replace('</body>',code+'</body>') if '</body>' in h else h+code
 open(f,'w').write(h)
 print(f,'chota 4 wala')
