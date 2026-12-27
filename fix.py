import re
js="""
function fixImg(im){
if(im.dataset.f>3)return;
im.dataset.f=(+im.dataset.f||0)+1;
let s=im.src.split('?')[0];
im.src=s+'?t='+Date.now();
}
setInterval(function(){
document.querySelectorAll('img').forEach(function(im){
if(im.complete&&im.naturalWidth==0&&im.src.indexOf('http')==0)fixImg(im);
});
},15000);
document.querySelectorAll('iframe').forEach(function(f){
f.addEventListener('load',function(){f.dataset.ok=1});
setTimeout(function(){if(!f.dataset.ok)f.src=f.src},20000);
});
setInterval(function(){
document.querySelectorAll('iframe').forEach(function(f){
if(f.src.indexOf('spotify')>-1&&!f.dataset.touched)f.src=f.src;
});
},300000);
document.addEventListener('click',function(e){
let f=e.target.closest&&e.target.closest('iframe');
if(f)f.dataset.touched=1;
},true);
function cleanText(){
let w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
let n;while(n=w.nextNode()){
if(n.nodeValue.indexOf('&nbsp;')>-1)n.nodeValue=n.nodeValue.replace(/&nbsp;/g,' ');
if(n.nodeValue.indexOf('upstream')>-1)n.nodeValue='Music dobara load ho raha hai...';
}
}
cleanText();setInterval(cleanText,5000);
"""
js=js.replace("im.src=s+'?t='+Date.now();","im.src=im.src+(im.src.indexOf('?')>-1?'&':'?')+'t='+Date.now();")
h=open('index.html').read()
h=re.sub(r'<script id="watchdog">.*?</script>','',h,flags=re.S)
h=h.replace('</body>','<script id="watchdog">'+js+'</script></body>')
open('index.html','w').write(h)
print('watchdog lag gaya')
