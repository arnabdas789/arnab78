s=open('index.html').read()
box='''
<div id="speedbox" style="background:#161b22;border-radius:15px;padding:15px;margin:15px auto;max-width:480px;text-align:center">
<h2>Live Net Speed</h2>
<div id="speed" style="font-size:34px;font-weight:bold;color:#3ddc84">Checking...</div>
<div id="nettype" style="color:#aaa;font-size:13px"></div>
</div>
<script>
async function speedTest(){
 try{
  let t=Date.now();
  let r=await fetch('demo.mp4?x='+t,{headers:{Range:'bytes=0-299999'}});
  let b=await r.arrayBuffer();
  let sec=(Date.now()-t)/1000;
  document.getElementById('speed').innerText=(b.byteLength*8/sec/1000000).toFixed(2)+' Mbps';
  let c=navigator.connection;
  document.getElementById('nettype').innerText=c?('Network: '+(c.effectiveType||'').toUpperCase()):'';
 }catch(e){document.getElementById('speed').innerText='Error';}
}
speedTest();setInterval(speedTest,3000);
</script>
'''
if 'speedbox' not in s:
    s=s.replace('>WhatsApp</a></a>','>WhatsApp</a></a>'+box,1)
    open('index.html','w').write(s)
print('done', 'speedbox' in open('index.html').read())
