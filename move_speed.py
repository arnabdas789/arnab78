import re
s=open('index.html').read()
m=re.search(r'<div id="speedbox".*?</script>',s,re.S)
box=m.group(0)
s=s.replace(box,'')
s=s.replace('>WhatsApp</a></a>','>WhatsApp</a></a>'+box,1)
open('index.html','w').write(s)
print('moved')
