import glob,re
code='''<script id="apk-click">
document.querySelectorAll('#extra-sections .card,#hack-tools .card,#llm-section>div>div,#rooted-apks>div>div,#root-apps>div>div').forEach(function(el){
 el.style.cursor='pointer';
 el.onclick=function(){
  var name=el.innerText.trim().split('\\n').pop().trim();
  window.open('https://apkpure.com/search?q='+encodeURIComponent(name+' apk'),'_blank');
 };
});
</script>'''
for f in glob.glob('*.html'):
 h=open(f).read()
 h=re.sub(r'<script id="apk-click">.*?</script>','',h,flags=re.S)
 h=h.replace('</body>',code+'</body>') if '</body>' in h else h+code
 open(f,'w').write(h)
 print(f,'click lagaya')
