import glob,re
code='''<style id="card-fix">
#extra-sections .grid,#hack-tools .grid,#llm-section>div,#rooted-apks>div,#root-apps>div{justify-items:stretch!important;align-items:stretch!important}
#extra-sections .card,#hack-tools .card,#llm-section>div>div,#rooted-apks>div>div,#root-apps>div>div{width:100%!important;box-sizing:border-box!important;min-height:82px!important;display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:center!important}
</style>'''
for f in glob.glob('*.html'):
 h=open(f).read()
 h=re.sub(r'<style id="card-fix">.*?</style>','',h,flags=re.S)
 h=h.replace('</body>',code+'</body>') if '</body>' in h else h+code
 open(f,'w').write(h)
 print(f,'dabba thik kiya')
