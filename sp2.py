import glob
old="function cleanText(){"
new="""/*spbk2*/setInterval(function(){
document.querySelectorAll('iframe').forEach(function(f){
if(f.src.indexOf('spotify')>-1&&!f.dataset.bk){
f.dataset.bk=1;
let a=document.createElement('a');
a.href=f.src.replace('/embed/','/').split('?')[0];
a.target='_blank';
a.textContent='Gaana na chale to yahan click karo ↗';
a.style.cssText='display:block;text-align:center;color:#3ddc84;padding:10px;font-size:14px';
f.after(a);
}
});
},2000);
function cleanText(){"""
for f in glob.glob('*.html'):
 if 'backup' in f: continue
 s=open(f).read()
 if old in s and 'spbk2' not in s:
  open(f,'w').write(s.replace(old,new,1))
  print('spotify fix2',f)
