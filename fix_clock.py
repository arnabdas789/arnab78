s=open('index.html').read()
old="<script>setInterval(()=>{document.getElementById('clock').innerText=new Date().toLocaleTimeString()},1000)</script>"
new="<script>function updClock(){var e=document.getElementById('clock');if(e)e.innerText=new Date().toLocaleTimeString('en-IN');}updClock();setInterval(updClock,1000);</script>"
print('badal gaya' if old in s else 'purana code nahi mila')
s=s.replace(old,new)
open('index.html','w').write(s)
