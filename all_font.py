import re
s=open('index.html').read()
def conv(t):
    out=''
    for c in t:
        if 'A'<=c<='Z': out+=chr(0x1D63C+ord(c)-65)
        elif 'a'<=c<='z': out+=chr(0x1D656+ord(c)-97)
        elif '0'<=c<='9': out+=chr(0x1D7EC+ord(c)-48)
        else: out+=c
    return out
parts=re.split(r'(<script.*?</script>|<style.*?</style>|<[^>]+>)',s,flags=re.S)
for i,p in enumerate(parts):
    if p and not p.startswith('<'):
        parts[i]=conv(p)
open('index.html','w').write(''.join(parts))
print('all font done')
