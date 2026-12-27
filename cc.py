import re
js="""function rain(cv,w,h,alpha){
cv.width=w;cv.height=h;
let x=cv.getContext('2d');
let drops=Array(Math.floor(w/24)).fill(0);
let ch='{}<>/\\\\$#01;';
setInterval(function(){
x.clearRect(0,0,w,h);
x.fillStyle='rgba(0,255,136,'+alpha+')';
x.font='14px monospace';
drops.forEach(function(y,i){
x.fillText(ch[Math.floor(Math.random()*ch.length)],i*24,y*16);
drops[i]=y*16>h&&Math.random()>0.97?0:y+1});
},90);
}
function cardCode(){
let els=[...document.querySelectorAll('div,section,a')].filter(function(e){return /ARNAB DAS/i.test(e.textContent)&&/click karke dekho/i.test(e.textContent)&&e.querySelector('img')&&e.textContent.trim().length<100});
if(!els.length||document.getElementById('ccv'))return;
let card=els[0];card.style.position='relative';card.style.overflow='hidden';
let img=card.querySelector('img');
let cv=document.createElement('canvas');cv.id='ccv';
cv.style.cssText='position:absolute;inset:0;width:100%;height:100%;z-index:0;pointer-events:none';
card.prepend(cv);
[...card.children].forEach(function(e){if(e!==cv){e.style.position='relative';e.style.zIndex='1'}});
rain(cv,card.offsetWidth,card.offsetHeight,0.4);
let cv2=document.createElement('canvas');
cv2.style.cssText='position:absolute;border-radius:50%;z-index:2;pointer-events:none';
cv2.style.left=img.offsetLeft+'px';
cv2.style.top=img.offsetTop+'px';
cv2.style.width=img.offsetWidth+'px';
cv2.style.height=img.offsetHeight+'px';
card.appendChild(cv2);
rain(cv2,img.offsetWidth,img.offsetHeight,0.8);
}
cardCode();setInterval(cardCode,800);
"""
h=open('index.html').read()
h=re.sub(r'<script id="card-code">.*?</script>','',h,flags=re.S)
code='<script id="card-code">'+js+'</script>'
h=h.replace('</body>',code+'</body>')
open('index.html','w').write(h)
print('dono pe lag gaya')
