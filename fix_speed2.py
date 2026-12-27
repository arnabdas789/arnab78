import re
s=open('index.html').read()
new='''<script>
function fancy(t){let m={'0':'𝟬','1':'𝟭','2':'𝟮','3':'𝟯','4':'𝟰','5':'𝟱','6':'𝟲','7':'𝟳','8':'𝟴','9':'𝟵','M':'𝙈','b':'𝙗','p':'𝙥','s':'𝙨'};return t.split('').map(c=>m[c]||c).join('');}
async function speedTest(){
 try{
  let r=await fetch('demo.mp4?x='+Date.now(),{cache:'no-store'});
  let rd=r.body.getReader(),got=0,t=0;
  while(got<1000000){
   let {done,value}=await rd.read(); if(done)break;
   if(!t)t=Date.now(); else got+=value.length;
  }
  rd.cancel();
  let sec=(Date.now()-t)/1000;
  document.getElementById('speed').innerText=fancy((got*8/sec/1000000).toFixed(2)+' Mbps');
  let c=navigator.connection;
  document.getElementById('nettype').innerText=c?('Network: '+(c.effectiveType||'').toUpperCase()):'';
 }catch(e){document.getElementById('speed').innerText=fancy('0 Mbps');}
}
speedTest();setInterval(speedTest,8000);
</script>'''
s=re.sub(r'<script>(?:(?!</script>).)*speedTest(?:(?!</script>).)*</script>',new,s,flags=re.S)
open('index.html','w').write(s)
print('speed fixed')
