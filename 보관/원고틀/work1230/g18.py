from g1 import *
import datetime as D
쉬는날={D.date(2027,2,8),D.date(2027,2,9),D.date(2027,3,1)}
def 뒤(d,n):
    while n:
        d+=D.timedelta(1); n-= d.weekday()<5 and d not in 쉬는날
    return d
m=D.date(2027,1,18); s4=D.date(2027,2,4)
assert m.weekday()==0 and [뒤(m,n) for n in (3,4,5)]==[D.date(2027,1,21),D.date(2027,1,22),D.date(2027,1,25)] and [뒤(s4,n) for n in (3,4,5)]==[D.date(2027,2,11),D.date(2027,2,12),D.date(2027,2,15)]
def 길():
    x0,w=186,96; s=''
    for i,t in enumerate('월화수목금토일월'):
        x=x0+i*w; 쉼=i in(5,6)
        s+=f'<rect x="{x+3}" y="20" width="{w-6}" height="470" rx="10" fill="{"#D7DFDC" if 쉼 else "#fff"}"/><text x="{x+w/2}" y="64" text-anchor="middle" font-size="36" font-weight="800" fill="{"#8B9A95" if 쉼 else "#1D2B28"}">{t}</text>'
    for r,(n,e,c) in enumerate((('배민',3,'#0B5D56'),('쿠팡이츠',4,'#C9432C'),('요기요',7,'#8A5A00'))):
        y=150+r*128; a=x0+w/2; b=x0+e*w+w/2
        s+=f'<text x="8" y="{y+13}" font-size="37" font-weight="800" fill="#1D2B28">{n}</text><path d="M{a} {y}H{b-44}" stroke="{c}" stroke-width="10" stroke-linecap="round"/><circle cx="{a}" cy="{y}" r="14" fill="{c}"/><circle cx="{b}" cy="{y}" r="40" fill="{c}"/><text x="{b}" y="{y+15}" text-anchor="middle" font-size="42" font-weight="800" fill="#fff">원</text>'
        if n=='쿠팡이츠': s+=f'<text x="{b}" y="{y+70}" text-anchor="middle" font-size="25" font-weight="800" fill="{c}">출금 눌러야</text>'
    return s
def 시트():
    H=['주문일','앱','매출','내 할인','뗀 돈','들어올 돈','예정일']; X=[0,46,166,312,452,584,710,868,980]; s=''
    R=[(f'{m.month}/{m.day}',n,'300,000','20,000','60,000','220,000',f'{뒤(m,k).month}/{뒤(m,k).day}') for n,k in (('배민',3),('쿠팡이츠',4),('요기요',5))]
    assert 300000-20000-60000==220000 and round(220000/300000*10000)==7333
    for j,(a,b) in enumerate(zip(['']+list('ABCDEFG'),['1']+H)):
        W=X[j+1]-X[j]; s+=f'<rect x="{X[j]}" y="4" width="{W}" height="46" fill="#DCE6E2" stroke="#B7C7C1" stroke-width="2"/><text x="{X[j]+W/2}" y="38" text-anchor="middle" font-size="27" font-weight="700" fill="#5B6B66">{a}</text><rect x="{X[j]}" y="50" width="{W}" height="64" fill="{"#DCE6E2" if j==0 else "#0B5D56"}" stroke="#B7C7C1" stroke-width="2"/><text x="{X[j]+W/2}" y="92" text-anchor="middle" font-size="28" font-weight="800" fill="{"#5B6B66" if j==0 else "#fff"}">{b}</text>'
    for i,r in enumerate(R):
        y=114+i*68
        for j,v in enumerate((str(i+2),)+r):
            W=X[j+1]-X[j]; 식=j in(6,7); s+=f'<rect x="{X[j]}" y="{y}" width="{W}" height="68" fill="{"#DCE6E2" if j==0 else "#FDF1CF" if 식 else "#fff"}" stroke="#C9D6D2" stroke-width="2"/><text x="{X[j]+W/2}" y="{y+45}" text-anchor="middle" font-size="29" font-weight="{800 if 식 else 600}" fill="{"#C9432C" if j==7 else "#1D2B28"}">{v}</text>'
    return f'<svg viewBox="0 0 982 322" style="width:100%">{s}</svg>'
글('2027-01-26-사장님자동화6-배달앱-정산-한장','배달앱 세 곳 정산 내역을 한 장으로 모으려면?','배달앱정산,배민정산,쿠팡이츠정산,요기요정산,엑셀자동화','숫자 읽는 법(연재)','13:00','''배달앱 세 곳의 정산을 한 장으로 모으려면 통장에 들어온 날이 아니라 주문한 날을 기준으로 잡으면 돼요. 같은 월요일 매출이라도 배민은 목요일, 쿠팡이츠는 금요일, 요기요는 다음 주 월요일에 정산돼요. 여기에 앱마다 다른 이름을 네 칸으로 맞추고 식 두 줄을 넣으면, 어느 앱이 얼마를 남기는지와 오늘 들어올 돈이 한 화면에 나와요.

![](cover.png)

> 한눈에 보기 (주말과 공휴일은 빼고 세요)
> · 배민 **3일 뒤**, 쿠팡이츠 **4일 뒤**, 요기요 **5일 뒤**
> · 쿠팡이츠는 저절로 들어오지 않아요. 정산 관리에서 **출금하기**를 눌러야 해요
> · 설 앞 목요일(2월 4일) 매출은 배민 2월 11일, 쿠팡이츠 2월 12일, 요기요 2월 15일

정산일과 출금: [세일즈랩](https://www.saleslab.co.kr/blog/delivery-app-settlement-payment-guide)

## 1단계: 같은 돈, 다른 이름을 맞춰요

![](name.png)

파일은 세 곳에서 받아요. 배민은 배민셀프서비스의 정산내역, 쿠팡이츠는 매출 관리의 매출내역서, 요기요는 정산/세금의 정산내역에 있는 '상세내역 다운로드'예요. 받을 때 기간을 세 곳 모두 같은 날로 맞추세요.

항목 이름: [오터포스 2026.12.23](https://www.tryotter.co.kr/articles/delivery-app-fee-items-2026)
요기요 파일 받기: [요기요 파트너](https://partner.yogiyo.co.kr/content/view/%EB%A7%A4%EC%B6%9C%EB%82%B4%EC%97%AD-%ED%99%95%EC%9D%B8-%EC%A0%95%EC%82%B0%EB%82%B4%EC%97%AD-%EB%A7%A4%EC%B6%9C%EA%B4%80%EB%A6%AC-%EC%A0%95%EC%82%B0%EC%A1%B0%ED%9A%8C-%ED%99%98%EA%B8%89)

## 2단계: 일곱 칸짜리 '모음' 시트를 만들어요

![](sheet.png)

하루에 앱마다 한 줄씩, 다섯 칸(A~E)만 적어요. 중개이용료, 결제 수수료, 배달비, 광고비는 부가세까지 모두 더해 '뗀 돈' 한 칸에 넣으세요. 노란 두 칸은 아래 식이 채워요.

> F2: =C2-D2-E2
> G2: =WORKDAY(A2,IF(B2="배민",3,IF(B2="쿠팡이츠",4,5)),쉬는날!$A$2:$A$20)

'쉬는날' 시트를 하나 더 만들고 A2부터 공휴일을 적어 두세요. 2027년 2월과 3월이라면 2월 8일, 2월 9일, 3월 1일이에요. G칸에 46408 같은 숫자가 나오면 칸 서식을 '날짜'로 바꾸면 돼요.

## 3단계: 두 가지만 물어봐요

만 원어치 팔 때 이 앱에서 얼마가 남았는지 물어보는 식이에요. '배민' 자리에 앱 이름을 바꿔 넣어요.

> =SUMIFS(모음!F:F,모음!B:B,"배민")/SUMIFS(모음!C:C,모음!B:B,"배민")*10000

그날 들어올 돈을 물어보는 식이에요. 통장과 다르면 배민은 상태가 '정산보류'나 '이월'인지, 쿠팡이츠는 출금을 눌렀는지 보세요.

> =SUMIFS(모음!F:F,모음!G:G,DATE(2027,1,21))

보기 숫자로는 만 원에 7,333원이 남고 1월 21일에 220,000원이 들어와요. 여기서 재료값과 월세를 더 빼야 진짜 남는 돈이에요.

## 이어서 볼 글

2월 2일에는 '주휴수당까지 들어간 근무시간표, 엑셀로 어떻게 만들까?'를 올릴게요. 사장님이 손으로 하던 일을 줄이는 방법을 매주 하나씩 올리니, 이웃 추가해 두면 필요한 식만 가져다 쓸 수 있어요.

세 앱 파일을 넣기만 하면 저절로 모이게 하고 싶다면, 우리 가게 파일에 맞춰 만들어 드리는 서비스예요 → [엑셀 자동화·매크로 제작 (크몽)](https://kmong.com/gig/873636)

네 식은 2026년 12월 31일에 보기 파일로 직접 돌려 확인했어요. 정산일은 계약마다 다를 수 있고 명절에는 앱이 앞당겨 주기도 하니, 사장님 사이트에 나온 입금 예정일을 먼저 믿으세요.'''+AI,{
'cover':표지('창업','사장님 자동화 6편 · 배달앱 정산','월요일 매출, 돈은 세 번에','주말을 건너뛰어 요기요는 일주일 뒤예요',판(길(),'0 10 960 490'),'배민 3영업일, 쿠팡이츠 4영업일, 요기요 5영업일 기준(2026년 12월 확인)'),
'name':창G('같은 돈인데 앱마다 이름이 달라요',T(['모음 시트의 칸','배민','쿠팡이츠','요기요'],[['내 할인','고객할인비용','상점부담 쿠폰,<br>즉시할인','사장님 부담<br>할인 금액'],['뗀 돈: 중개','중개이용료','중개이용료','주문 중개<br>이용료'],['뗀 돈: 결제','결제정산수수료','결제대행사<br>수수료','외부 결제<br>이용료'],['뗀 돈: 배달','배민배달비','배달비','배달 대행<br>이용료'],['뗀 돈: 광고','우리가게클릭','광고비','광고 상품<br>이용 대금']]),'오터포스가 세 앱의 공식 안내를 견준 표(2026년 12월 23일)'),
'sheet':창G("'모음' 시트는 이렇게",시트(),'보기로 만든 숫자예요. 앱마다 실제로 떼는 돈은 달라요 · 노란 칸은 식이 채워요')})
