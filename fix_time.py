s=open('index.html').read()
js="""<script id="live-time-fix">
function updTime(){
 var t=new Date().toLocaleTimeString('en-IN');
 var els=document.querySelectorAll('[id*=time i],[id*=clock i]');
 if(els.length){els.forEach(function(e){e.textContent=t;});return;}
 document.querySelectorAll('div,p,span,li').forEach(function(e){
  if(e.children.length==0 && /^Time:\\s*$/.test(e.textContent.trim())) e.textContent='Time: '+t;
 });
}
updTime();setInterval(updTime,1000);
</script>"""
if 'live-time-fix' in s:
 print('already hai')
else:
 s=s.replace('</body>',js+'</body>')
 open('index.html','w').write(s)
 print('time fix lag gaya')
