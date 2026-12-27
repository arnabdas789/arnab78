import glob,re
apps=[('Kali Linux','#557c94','Ka'),('Wireshark','#1679a7','Wi'),('Nmap','#2e5a88','Nm'),('Metasploit','#2596cd','Ms'),('Burp Suite','#ff6633','Bu'),('OWASP','#000000','Ow'),('Linux','#333333','Li'),('Bash','#4eaa25','Ba'),('Networking','#0078d4','Ne'),('Cryptography','#7d2ae8','Cr'),('Ethical Hacking','#e91e63','EH'),('Performance','#00bfa5','Pf')]
cards=''
for n,c,s in apps:
 cards+=f'<div onclick="window.open(\'https://www.google.com/search?q={n}\',\'_blank\')" style="background:#1a1a1a;border:1px solid #333;border-radius:12px;padding:10px 2px;text-align:center;cursor:pointer;min-height:82px;box-sizing:border-box"><div style="width:30px;height:30px;margin:auto;border-radius:8px;background:{c};color:#fff;font-weight:bold;font-size:12px;line-height:30px">{s}</div><p style="color:#fff;font-size:10px;margin:6px 0 0">{n}</p></div>'
code='<section id="cyber-section" style="max-width:900px;margin:30px auto;padding:0 8px;font-family:sans-serif"><h2 style="color:#fff;font-size:20px">Cybersecurity, Systems &amp; Performance</h2><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px">'+cards+'</div></section>'
for f in glob.glob('*.html'):
 h=open(f).read()
 h=re.sub(r'<section id="cyber-section">.*?</section>','',h,flags=re.S)
 h=h.replace('<!--anim-->',code+'<!--anim-->',1) if '<!--anim-->' in h else (h.replace('</body>',code+'</body>') if '</body>' in h else h+code)
 open(f,'w').write(h)
 print(f,'cyber dala')
