from g1 import *
def 표시(x,y,t,c): 
    w=len(t)*30+34; return f'<rect x={x} y={y} width={w} height=48 rx=24 fill="{c}"/><text x={x+w/2} y={y+35} text-anchor=middle font-size=30 font-weight=800 fill="#fff">{t}</text>'
s='''<rect x=120 y=20 width=640 height=530 fill="#E9EFEC"/><path d="M120 20H760" stroke="#9DB8B1" stroke-width=10 />
<g fill="#C9D9D4"><rect x=170 y=50 width=110 height=84 rx=6 /><rect x=310 y=50 width=110 height=84 rx=6 /><rect x=450 y=50 width=110 height=84 rx=6 /><rect x=590 y=50 width=110 height=84 rx=6 /></g>
<rect x=120 y=300 width=640 height=250 fill="#fff" stroke="#9DB8B1" stroke-width=6 /><rect x=160 y=330 width=260 height=220 fill="#D7E8E3"/><rect x=470 y=330 width=130 height=220 fill="#0B5D56"/><circle cx=580 cy=446 r=8 fill="#F5C84B"/>
<rect x=150 y=186 width=500 height=92 rx=10 fill="#0B5D56"/><text x=400 y=250 text-anchor=middle font-size=54 font-weight=800 fill="#fff">우리 가게</text>
<rect x=760 y=170 width=26 height=10 fill="#5B6B66"/><rect x=776 y=150 width=84 height=120 rx=10 fill="#0B5D56"/><text x=818 y=224 text-anchor=middle font-size=38 font-weight=800 fill="#fff">밥</text>
<rect x=196 y=372 width=188 height=70 rx=12 fill="#1D2B28"/><text x=290 y=420 text-anchor=middle font-size=36 font-weight=800 fill="#FF7A5C">OPEN</text>
<path d="M800 548L826 420H904L930 548Z" fill="#F5C84B"/><text x=865 y=500 text-anchor=middle font-size=30 font-weight=800 fill="#1D2B28">메뉴</text>
<path d="M60 552H940" stroke="#5B6B66" stroke-width=8 />'''
s+=표시(276,122,'5㎡부터 신고','#C9432C')+표시(790,92,'신고','#C9432C')+표시(186,456,'번쩍이면 허가','#1D2B28')+표시(812,360,'신고','#C9432C')
assert 5*1==5 and round(4*.9,1)==3.6
글('2027-01-18-서류-가게간판-허가-신고','가게 간판, 달기 전에 허가를 받아야 할까?','가게간판허가,간판신고,간판설치,옥외광고물신고,식당창업','숫자 읽는 법(연재)','13:00','''가게 간판은 크기와 자리에 따라 허가, 신고, 아무것도 안 해도 되는 것으로 갈려요. 벽에 붙이는 간판은 5㎡부터 구청에 신고해야 해요. 가로 5m에 세로 1m면 딱 5㎡예요. 신고할 간판을 그냥 달면 500만 원 이하 벌금이나 이행강제금이 나올 수 있어요.

![](cover.png)

> 한눈에 보기
> · 1층부터 3층 벽에 붙인 **5㎡보다 작은** 간판: 신고 안 해도 돼요
> · **5㎡부터**, 또는 4층보다 높은 벽: 신고
> · 가로나 세로가 **10m 이상**, 옥상, 번쩍이는 네온과 LED: 허가

## 내 간판은 어느 쪽일까

![](table.png)

넓이는 가로 곱하기 세로예요. 가로 4m에 세로 90cm면 3.6㎡라 신고하지 않아도 되고, 가로 6m에 세로 90cm면 5.4㎡라 신고해야 해요. 간판 가게에 견적을 받을 때 넓이를 ㎡로 적어 달라고 하면 바로 알 수 있어요.

허가와 신고 대상: [수원시 옥외광고물](https://www.suwon.go.kr/sw-www/deptHome/dep_city/city08/city08_05/city08_05_01.jsp)
네온·LED와 돌출간판 기준: [서울 금천구](https://www.geumcheon.go.kr/portal/contents.do?key=824)

## 간판은 몇 개까지 달 수 있을까

한 가게에 세 개까지가 기준이에요. 가게가 굽은 길에 있거나 건물 앞뒤로 길이 있으면 네 개까지 달 수 있어요. 정확한 수는 시와 도 조례로 정하니 우리 동네는 더 적을 수 있어요. 글자는 한글로 쓰는 것이 원칙이고, 외국어로 쓰면 한글을 함께 적어야 해요.

간판 수와 글자: [생활법령정보](https://www.easylaw.go.kr/CSA/template/hwp/csm/1888/1-3-2-5/parsed/content.view.html)

## 그냥 달면 얼마를 물까

인천 연수구 기준으로 5㎡에서 10㎡ 사이 벽 간판은 이행강제금이 50만 원에서 100만 원 아래예요. 고칠 때까지 한 해에 두 번씩 다시 나와요. 문 앞에 세워 두는 입간판은 넓이에 따라 과태료 8만 원부터예요. 수원시에서는 신고하면 세울 수 있지만, 서울 금천구처럼 원칙적으로 안 되는 곳도 있어요. 신고 안 된 앞 가게 간판을 물려받으면 간판을 관리하는 새 주인에게 나올 수도 있어요.

> 계약하기 전에 구청 광고물 담당에게 주소를 말하고 "지금 걸린 간판은 신고된 것인가요?"라고 물어보세요

이행강제금과 과태료: [인천 연수구](https://www.yeonsu.go.kr/main/yeonsu/management/advertising.asp)
입간판이 안 되는 곳: [서울 금천구](https://geumcheon.go.kr/portal/contents.do?key=823)

간판 가게가 신고까지 맡아 주기도 해요. 견적서에 '신고 대행 포함'이라고 적혀 있는지 보고, 건물 주인의 승낙서는 임대차 계약서를 쓰는 날 함께 받아 두면 두 번 가지 않아도 돼요.

## 이어서 볼 글

1월 20일에는 '네이버 플레이스만 있으면 홈페이지는 없어도 될까?'를 올릴게요. 가게 문을 열 때 챙길 서류와 신고를 매주 하나씩 올려요. 이웃 추가해 두면 보건증, 위생교육, 영업신고, 사업자등록, 간판까지 차례대로 볼 수 있어요.

계약하려는 자리에 앞 가게가 몇 번 바뀌었는지 궁금하다면, 이 블로그에서 찾아 드리는 서비스가 있어요 → [상가 권리금 주기 전 이력 점검 (크몽)](https://kmong.com/gig/880284)

2026년 12월 31일에 확인했어요. 지역 조례와 특정구역 지정에 따라 기준이 다를 수 있으니, 간판을 주문하기 전에 관할 구청에 꼭 물어보세요.'''+AI,{
'cover':표지('창업','간판 달기 전에 볼 것','5㎡부터 신고해요','가로 5m에 세로 1m면 딱 5㎡예요',판(s,'0 0 960 570'),'수원시·서울 금천구 안내로 정리 · 2026년 12월 31일 확인 · 지역마다 조금 달라요'),
'table':창G('간판마다 신고와 허가',T(['간판','신고','허가'],[['벽에 붙이는 간판','5㎡부터, 또는 4층 이상','!한 변이 10m 이상'],['튀어나온 돌출간판','그보다 낮거나 작으면','!높이 5m, 한 면 1㎡ 이상'],['기둥에 세운 간판','높이 4m 미만','!높이 4m 이상'],['문 앞 입간판','신고 (안 되는 곳도)','-'],['옥상 간판','-','!크기와 상관없이'],['드러난 네온·LED','-','!번쩍이는 것도']]),'수원시·서울 금천구 안내 기준 · 지역 조례에 따라 달라요')})
