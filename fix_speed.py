import re
s=open('index.html').read()
new='''<script>
async function speedTest(){
 try{
  let t=Date.now(),got=0;
  let r=await fetch('demo.mp4?x='+t,{cache:'no-store'});
  let rd=r.body.getReader();
  while(got<300000){let {done,value}=await rd.read();if(done)break;got+=value.length;}
  rd.cancel();
  let sec=(Date.now()-t)/1000;
  document.getElementById('speed').innerText=(got*8/sec/1000000).toFixed(2)+' Mbps';
  let c=navigator.connection;
  document.getElementById('nettype').innerText=c?('Network: '+(c.effectiveType||'').toUpperCase()):'';
 }catch(e){
  let c=navigator.connection;
  document.getElementById('speed').innerText=c&&c.downlink?c.downlink+' Mbps':'No Net';
 }
}
speedTest();setInterval(speedTest,5000);
</script>'''
s=re.sub(r'<script>\s*async function speedTest\(\).*?</script>',new,s,flags=re.S)
open('index.html','w').write(s)
print('fixed')
