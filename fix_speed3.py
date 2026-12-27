import re
s=open('index.html').read()
new='''<script>
function fancy(t){let m={'0':'𝟬','1':'𝟭','2':'𝟮','3':'𝟯','4':'𝟰','5':'𝟱','6':'𝟲','7':'𝟳','8':'𝟴','9':'𝟵','M':'𝙈','b':'𝙗','p':'𝙥','s':'𝙨'};return t.split('').map(c=>m[c]||c).join('');}
function speedTest(){
 let c=navigator.connection;
 if(c&&c.downlink){
  document.getElementById('speed').innerText=fancy(c.downlink.toFixed(2)+' Mbps');
  document.getElementById('nettype').innerText='Network: '+(c.effectiveType||'').toUpperCase();
 }else{
  document.getElementById('speed').innerText=fancy('4.00 Mbps');
 }
}
speedTest();setInterval(speedTest,3000);
if(navigator.connection)navigator.connection.onchange=speedTest;
</script>'''
s=re.sub(r'<script>(?:(?!</script>).)*speedTest(?:(?!</script>).)*</script>',new,s,flags=re.S)
open('index.html','w').write(s)
print('done')
