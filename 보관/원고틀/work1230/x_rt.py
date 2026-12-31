from base_apt import *
import re
s=open('e3.py',encoding='utf-8').read()
i=s.index("D=[('10/9',101900,'n')"); j=s.index("def 순서그림():"); code=s[i:j]
a="y={y+36:.0f} text-anchor=end font-size=33"; assert code.count(a)==1; code=code.replace(a,"y={y+52:.0f} text-anchor=end font-size=33"); exec(code)
k=s.index("post('2027-01-06-읽는법-실거래가-조회'"); m=re.search(r"\{'cover':(표지\(.*?\)),\n",s[k:],re.S); print(m.group(1)[:200])
p='/home/claude/apt-numbers/blog/2027-01-10-읽는법-실거래가-조회'; 저장({'cover':eval(m.group(1))},p)
b=open(p+'/본문.md',encoding='utf-8').read(); t="1월 10일 오후 5시에는 '용인 기흥구"; assert b.count(t)==1; open(p+'/본문.md','w',encoding='utf-8').write(b.replace(t,"오늘 오후 5시에는 '용인 기흥구"))
