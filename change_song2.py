import re
s=open('index.html').read()
new='2DGa7iaidT5s0qnINlwMjJ'
s2=re.sub(r'(open\.spotify\.com/embed/track/)[A-Za-z0-9]+',r'\g<1>'+new,s)
print('changed' if s2!=s else 'embed nahi mila')
open('index.html','w').write(s2)
