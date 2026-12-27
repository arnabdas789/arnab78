s=open('index.html').read()
fancy="""
function fancy(t){
 let m={'0':'𝟬','1':'𝟭','2':'𝟮','3':'𝟯','4':'𝟰','5':'𝟱','6':'𝟲','7':'𝟳','8':'𝟴','9':'𝟵','M':'𝙈','b':'𝙗','p':'𝙥','s':'𝙨','N':'𝙉','o':'𝙤','e':'𝙚','t':'𝙩'};
 return t.split('').map(c=>m[c]||c).join('');
}
"""
if 'function fancy' not in s:
    s=s.replace('async function speedTest(){',fancy+'async function speedTest(){')
s=s.replace("document.getElementById('speed').innerText=(got*8/sec/1000000).toFixed(2)+' Mbps';","document.getElementById('speed').innerText=fancy((got*8/sec/1000000).toFixed(2)+' Mbps');")
s=s.replace("c.downlink+' Mbps'","fancy(c.downlink+' Mbps')")
open('index.html','w').write(s)
print('font done')
