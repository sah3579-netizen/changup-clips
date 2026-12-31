from base_apt import *
# 2026-12-31 공공데이터포털 API. 수원 영통·하남·용인 기흥·수지·화성 동탄, 2025-09-01~12-28 계약(해제·직거래 제외) 11,727건 가운데 등기일자가 있는 11,698건
N=11698; B=[('한 달 안',736),('한 달에서 두 달',1844),('두 달에서 석 달',4213),('석 달에서 넉 달',3234),('넉 달 넘게',1671)]; assert sum(b for _,b in B)==N
pc=[round(b/N*100) for _,b in B]; print(pc); assert pc==[6,16,36,28,14] and round((4213+3234)/N*100)==64
WD=[('월',2099),('화',1926),('수',1470),('목',1932),('금',4271)]; assert sum(b for _,b in WD)==N and round(4271/N*100)==37 and round(1470/N*100)==13 and round(4271/1470,1)==2.9
late=625+892+425+427+988+273; assert late==3630 and round(late/N*100)==31 and 84==12*7
def 길():
    s='<path d="M50 150H900" stroke="#C5D1D7" stroke-width="26" stroke-linecap="round"/>'
    X=lambda d:50+d/140*850
    s+=f'<path d="M{X(63):.0f} 150H{X(106):.0f}" stroke="#F0B24A" stroke-width="26" stroke-linecap="round"/><path d="M50 150H{X(84):.0f}" stroke="#C9432C" stroke-width="10" stroke-linecap="round"/>'
    for w in range(0,21): s+=f'<circle cx="{X(w*7):.0f}" cy="150" r="{8 if w%4 else 12}" fill="#fff" stroke="#1F4E5F" stroke-width="4"/>'
    # 계약서
    s+='<g transform="translate(6 20)"><rect width="84" height="100" rx="8" fill="#fff" stroke="#1F4E5F" stroke-width="5"/><path d="M16 26h52M16 44h52M16 62h34" stroke="#9DB4BF" stroke-width="6"/><path d="M42 84q10 -16 18 0t16 -4" fill="none" stroke="#C9432C" stroke-width="5"/></g>'
    # 열쇠
    x=X(84); s+=f'<g transform="translate({x-34:.0f} 14)"><circle cx="34" cy="34" r="28" fill="none" stroke="#C9432C" stroke-width="14"/><path d="M34 62v56M34 92h20M34 112h16" stroke="#C9432C" stroke-width="13" stroke-linecap="round"/></g>'
    s+=f'<text x="50" y="214" font-size="34" font-weight="800" fill="#1F4E5F">계약한 날</text><text x="{x:.0f}" y="214" text-anchor="middle" font-size="34" font-weight="800" fill="#C9432C">84일 (12주)</text>'
    for d,t in ((63,'63일'),(106,'106일')): s+=f'<text x="{X(d):.0f}" y="112" text-anchor="{"end" if d<84 else "start"}" font-size="30" font-weight="700" fill="#A8741A">{t}</text>'
    y=270
    for i,((t,b),p) in enumerate(zip(B,pc)):
        w=p/36*560; hot=i in(2,3); s+=f'<text x="0" y="{y+i*50+33}" font-size="31" font-weight="700" fill="#3A4B53">{t}</text><rect x="250" y="{y+i*50+4}" width="{w:.0f}" height="38" rx="8" fill="{"#C9432C" if hot else "#9DB4BF"}"/><text x="{262+w:.0f}" y="{y+i*50+35}" font-size="32" font-weight="800" fill="{"#C9432C" if hot else "#5B6B73"}">{p}%</text>'
    return f'<svg viewBox="-4 4 960 520">{s}</svg>'
def 요일():
    s=''; W0,H=972,440
    for i,(t,b) in enumerate(WD):
        h=b/4271*290; x=40+i*186; hot=t=='금'; low=t=='수'; c='#C9432C' if hot else '#1F4E5F' if low else '#9DB4BF'
        s+=f'<rect x="{x}" y="{360-h:.0f}" width="140" height="{h:.0f}" rx="12" fill="{c}"/><text x="{x+70}" y="{346-h:.0f}" text-anchor="middle" font-size="40" font-weight="800" fill="{c if c!="#9DB4BF" else "#5B6B73"}">{round(b/N*100)}%</text><text x="{x+70}" y="410" text-anchor="middle" font-size="38" font-weight="800" fill="#3A4B53">{t}요일</text>'
    return f'<svg viewBox="0 0 {W0} {H}" style="width:100%">{s}</svg>'
post('2027-01-16-이사-아파트-계약-잔금-며칠','아파트 계약하고 잔금까지 보통 며칠 걸릴까?','아파트잔금,잔금일,아파트매매절차,소유권이전등기,이사날짜','이사 준비','17:00',f'''아파트는 계약한 날부터 등기를 옮긴 날까지 한가운데가 84일, 곧 12주예요. 2025년 9월부터 12월까지 수원 영통, 용인 기흥과 수지, 화성 동탄, 하남에서 계약한 1만 1,698건의 등기 날짜를 하나씩 셈했어요. 등기는 보통 잔금을 치른 날이나 바로 뒤에 하니, 계약하고 잔금까지 석 달쯤 잡으면 돼요.

![](cover.png)

> 한눈에 보기
> · 절반은 **63일에서 106일** 사이
> · 한 달 안에 끝낸 집 **6%**, 넉 달을 넘긴 집 **14%**
> · 등기를 가장 많이 옮긴 요일: 금요일 **37%**

## 비싼 집일수록 오래 걸렸어요

![](price.png)

3억 원 아래 집은 53일인데 15억 원이 넘는 집은 99일이에요. 계약한 달로 보면 10월에 계약한 집이 93일로 가장 길고 12월에 계약한 집이 75일로 가장 짧았어요. 자료에 까닭은 나오지 않지만, 마음에 둔 집의 값대로 날짜를 넉넉히 잡는 데 쓸 수 있어요.

## 금요일과 월말을 비키면 덜 붐벼요

![](day.png)

금요일에 등기를 옮긴 집은 수요일의 2.9배예요. 26일부터 월말까지 며칠 사이에 31%가 몰렸고, 하루로는 30일이 가장 많았어요. 이삿짐센터와 사다리차도 이때 붐비니, 날짜를 고를 수 있다면 달 가운데 수요일 둘레로 값을 물어보세요.

## 전세로 살고 있다면 석 달이 꼭 맞아요

지금 사는 전셋집이 저절로 갱신된 상태라면, 나간다고 알린 날부터 석 달이 지나야 계약이 끝나고 보증금을 돌려받을 수 있어요. 집주인이 알림을 받은 날부터 세요. 새 집 계약서를 쓰고 한 달 뒤에 알리면 잔금 날에 보증금이 모자랄 수 있어요.

> 계약서에 잔금 날을 적기 전에 세 곳에 먼저 물어보세요. 은행에는 "대출이 나오는 날", 지금 집주인에게는 "보증금을 돌려줄 수 있는 날", 이삿짐센터에는 "비어 있는 날"이에요

저절로 갱신된 전세를 끝낼 때: [로톡 변호사 글](https://www.lawtalk.co.kr/posts/65355)

## 이어서 볼 글

1월 17일 저녁에는 '용인 기흥구 이번 주 새 계약은 몇 건일까?'를 올려요. 매주 일요일에 새로 신고된 계약을 세어 올리니, 이웃 추가해 두면 보고 있는 단지의 새 값을 바로 볼 수 있어요.

국토교통부 실거래가에 적힌 계약 날짜와 등기 날짜로 셌어요. 2025년 9월 1일부터 12월 28일까지 계약한 1만 1,727건(해제·직거래 제외) 가운데 2026년 12월 30일까지 등기 날짜가 올라온 1만 1,698건이에요. 분양받은 새 아파트의 입주 잔금은 들어 있지 않아요.
{RT}
''',{'cover':표지('아파트','아파트 계약에서 등기까지','한가운데 84일, 12주','1만 1,698건의 등기 날짜로 셈',길(),'국토교통부 실거래가, 2025년 9월 1일~12월 28일 계약 · 수원 영통, 용인 기흥·수지, 화성 동탄, 하남'),
'price':G('집값에 따라 잔금까지 걸린 날',T(['산 값','한가운데','계약 수'],[['3억 원 아래','53일','146건'],['3억~6억 원','75일','3,236건'],['6억~9억 원','85일','4,698건'],['9억~15억 원','93일','3,299건'],['15억 원 넘음','!99일','319건']]),'계약한 날부터 등기를 옮긴 날까지 · 국토교통부 실거래가'),
'day':G('등기는 무슨 요일에 많이 옮겼을까',요일(),'1만 1,698건의 등기 날짜 · 국토교통부 실거래가')})
내기()
