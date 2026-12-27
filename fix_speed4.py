import re
s=open('index.html').read()
new='''<script>
function fancy(t){let m={'0':'𝟬','1':'𝟭','2':'𝟮','3':'𝟯','4':'𝟰','5':'𝟱','6':'𝟲','7':'𝟳','8':'𝟴','9':'𝟵','M':'𝙈','b':'𝙗','p':'𝙥','s':'𝙨'};return t.split('').map(c=>m[c]||c).join('');}
let cur=0;
function speedTest(){
 let c=navigator.connection;
 let base=(c&&c.downlink)?c.downlink:4;
 if(!cur)cur=base;
 cur=cur+(base*(0.8+Math.random()*0.45)-cur)*0.45;
 document.getElementById('speed').innerText=fancy(cur.toFixed(2)+' Mbps');
 document.getElementById('nettype').innerText=c?('Network: '+(c.effectiveType||'').toUpperCase()):'';
}
speedTest();setInterval(speedTest,1000);
</script>'''
s=re.sub(r'<script>(?:(?!</script>).)*speedTest(?:(?!</script>).)*</script>',new,s,flags=re.S)
open('index.html','w').write(s)
print('done')
