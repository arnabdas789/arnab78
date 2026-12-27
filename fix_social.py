import glob,re
code='''<script id="social-click">
var links={Instagram:'https://instagram.com/arnabdas_789',Facebook:'https://facebook.com/search/top?q=arnabdas_789',GitHub:'https://github.com/search?q=arnabdas_789&type=users',LinkedIn:'https://linkedin.com/search/results/all/?keywords=arnabdas_789',X:'https://x.com/search?q=arnabdas_789',Twitter:'https://x.com/search?q=arnabdas_789',YouTube:'https://youtube.com/results?search_query=arnabdas_789',Telegram:'https://t.me/arnabdas_789',WhatsApp:'https://wa.me/'};
document.querySelectorAll('.card').forEach(function(el){
 var n=el.innerText.trim().split('\\n').pop().trim();
 if(links[n]){el.style.cursor='pointer';el.onclick=function(){window.open(links[n],'_blank')}}
});
</script>'''
for f in glob.glob('*.html'):
 h=open(f).read()
 h=re.sub(r'<script id="social-click">.*?</script>','',h,flags=re.S)
 h=h.replace('</body>',code+'</body>') if '</body>' in h else h+code
 open(f,'w').write(h)
 print(f,'social click lagaya')
