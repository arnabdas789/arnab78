import re
s=open('index.html').read()
js='''<script id="live-time-fix">
function updTime(){
 var t=new Date().toLocaleTimeString('en-IN',{hour:'2-digit',minute:'2-digit',second:'2-digit'});
 var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);var n;
 while(n=w.nextNode()){
  if(n.nodeValue.indexOf('\\uD835\\uDC4F')>-1 || /^\\s*Time:/.test(n.nodeValue)){
   if(n.parentElement && n.parentElement.tagName!='SCRIPT') n.nodeValue='\\uD835\\uDC4F\\uD835\\uDC5E\\uD835\\uDC62\\uD835\\uDC5A: '+t;
  }
 }
}
updTime();setInterval(updTime,1000);
</script>'''
s2=re.sub(r'<script id="live-time-fix">.*?</script>',js,s,flags=re.S)
print('fix lag gaya' if s2!=s else 'purana nahi mila')
open('index.html','w').write(s2)
