from g1 import *
# 2026-12-31 조회. 을지로1~7가 + 입정·산림·초·저동2가·인현1·2가·수표·주교동. 술집 = 업태가 호프/통닭, 정종/대포집/소주방, 감성주점, 라이브카페인 일반음식점(두 달도 안 돼 닫은 곳은 뺌)
없음,식당,술집=23,9,4; assert 없음+식당+술집==36 and 12+10+0+1==없음 and 19+14+2+1==36
E3=[82,94,112,133,154,164,164,176,193,208,223]; IP=[34,35,35,33,32,29,23,4,6,11,12]; YS=list(range(2016,2027)); assert len(E3)==len(IP)==len(YS)
assert 108+53+33+13+16==223 and 53+33+13==99 and 223-16==207 and round(99/207*100)==48 and 58+31+19+8==116 and 9+3==12
def 밤():
    # 창문 36개: 불 켜진 노란 창 4(다시 술집), 빨간 창 9(식당), 꺼진 창 23. 자리는 그림이고 실제 위치가 아님
    켠={3:'b',10:'b',20:'b',33:'b',0:'f',5:'f',8:'f',13:'f',16:'f',22:'f',27:'f',30:'f',35:'f'}; assert sum(v=='b' for v in 켠.values())==술집 and sum(v=='f' for v in 켠.values())==식당 and 36-len(켠)==없음
    o='<rect x=0 y=0 width=960 height=560 rx=20 fill="#14222B"/><circle cx=868 cy=62 r=26 fill="#F3E9C6"/><circle cx=880 cy=54 r=23 fill="#14222B"/>'
    for a,b in ((60,40),(210,66),(388,34),(560,58),(702,30)): o+=f'<circle cx={a} cy={b} r=3 fill="#8FA3AF"/>'
    n=0
    for b,(h,c) in enumerate(((300,'#2B3E4A'),(334,'#243540'),(286,'#33475A'),(322,'#2B3E4A'),(346,'#22333D'),(296,'#33475A'))):
        x=20+b*154; y=424-h; o+=f'<rect x={x} y={y} width=146 height={h} fill="{c}"/><rect x={x-4} y={y-8} width=154 height=10 fill="#3E5563"/>'
        if b in(1,4): o+=f'<rect x={x+92} y={y-36} width=34 height=28 rx=4 fill="#3E5563"/>'
        for r in range(3):
            for q in range(2):
                wx=x+16+q*62; wy=y+24+r*88; k=켠.get(n); n+=1
                if k: 
                    f='#F5C84B' if k=='b' else '#E4674C'; o+=f'<rect x={wx-5} y={wy-5} width=62 height=74 rx=10 fill="{f}" opacity=.28 /><rect x={wx} y={wy} width=52 height=64 rx=6 fill="{f}"/>'
                    if k=='b': o+=f'<rect x={wx+13} y={wy+20} width=20 height=30 rx=3 fill="#6B4300"/><path d="M{wx+33} {wy+26}h6v14h-6" fill="none" stroke="#6B4300" stroke-width=4 /><rect x={wx+11} y={wy+13} width=24 height=10 rx=5 fill="#fff"/>'
                    else: o+=f'<path d="M{wx+9} {wy+32}h34a17 17 0 0 1 -11 17h-12a17 17 0 0 1 -11 -17z" fill="#fff"/><path d="M{wx+20} {wy+26}q-4 -5 0 -9M{wx+31} {wy+26}q-4 -5 0 -9" fill="none" stroke="#fff" stroke-width=3 stroke-linecap=round />'
                else: o+=f'<rect x={wx} y={wy} width=52 height=64 rx=6 fill="#1A2933" stroke="#4C626F" stroke-width=3 />'
    o+='<rect x=0 y=424 width=960 height=8 fill="#4C626F"/>'
    for x,t,m,c in ((36,'다시 술집',술집,'#F5C84B'),(270,'식당',식당,'#F08A72'),(446,'새 먹는 가게 아직 없음',없음,'#fff')):
        o+=f'<rect x={x} y=462 width=30 height=38 rx=5 fill="{c if c!="#fff" else "#1A2933"}" stroke="{c if c!="#fff" else "#8FA3AF"}" stroke-width=3 /><text x={x+46} y=482 font-size=32 font-weight=700 fill="#C6D3DA">{t}</text><text x={x+46} y=536 font-size=52 font-weight=800 fill="{c}">{m}곳</text>'
    return o
def 줄():
    W,H=972,500; x=lambda i:62+i*85; y=lambda v:H-66-v/240*380
    s=f'<line x1=30 x2={W-20} y1={y(0):.0f} y2={y(0):.0f} stroke="#C9D6D2" stroke-width=3 />'
    for P,c in ((E3,'#C9432C'),(IP,'#0B5D56')):
        s+=f'<polyline fill=none stroke="{c}" stroke-width=9 stroke-linejoin=round points="'+' '.join(f'{x(i):.0f},{y(v):.0f}' for i,v in enumerate(P))+'"/>'
        for i,v in enumerate(P): s+=f'<circle cx={x(i)} cy={y(v):.0f} r=10 fill="{c}"/><text x={x(i)} y={y(v)-22:.0f} text-anchor=middle font-size={40 if i in (0,10) or (P is IP and i==7) else 30} font-weight=800 fill="{c}">{v}</text>'
    for i,t in enumerate(YS): s+=f'<text x={x(i)} y={H-18} text-anchor=middle font-size=28 fill="#1D2B28">{t}</text>'
    return f'<div class=w style="padding:24px"><p style="font-size:34px;font-weight:800;margin-bottom:6px"><span style="color:#C9432C">● 을지로3가</span>　<span style="color:#0B5D56">● 입정동</span></p><svg viewBox="0 0 {W} {H}" width=100%>{s}</svg></div>'
글('2027-01-24-동네14-을지로-술집자리','을지로 술집이 닫은 자리에는 무엇이 들어왔을까?','을지로술집,을지로상가,힙지로,을지로창업,술집창업','동네 숫자','13:00','''을지로에서 2021년부터 닫은 술집 36곳의 자리를 찾아보니, 다시 술집이 된 곳은 4곳뿐이었어요. 9곳은 식당이 됐고, 23곳은 새로 신고한 먹는 가게가 아직 없어요. 그런데 을지로3가의 식당과 술집은 10년 새 82곳에서 223곳으로 늘었어요. 같은 을지로라도 골목마다 사정이 다르다는 뜻이에요.

![](cover.png)

> 한눈에 보기 (을지로1가~7가와 뒷골목 여덟 동, 2026년 12월 31일)
> · 지금 영업 중인 술집 **102곳**, 그중 문 연 지 10년이 넘은 곳 **32곳**
> · 닫은 술집 36곳의 영업 기간은 한가운데가 **5.4년** (연남동에서 닫은 카페는 2.0년)
> · 을지로3가에 2024년부터 새로 연 64곳 가운데 **29곳**은 먹는 가게가 처음 들어온 자리

## 을지로3가가 느는 동안 바로 옆 입정동은 비었어요

![](line.png)

입정동은 을지로3가역 북쪽 골목이에요. 2021년부터 여기서 닫은 옛 식당 29곳은 한가운데가 23년 된 가게였어요. 재개발로 골목이 헐렸고, 지금 있는 12곳 가운데 9곳은 새로 지은 건물 안에 있어요. 기록은 한꺼번에 정리되기도 해서, 실제로 닫은 때는 그래프보다 이를 수 있어요.

입정동 재개발: [세계일보 2022.6.26](https://www.segye.com/newsView/20220626512533)

## 재개발 구역이면 보상과 권리금이 달라요

을지로3가 안에도 재개발을 준비하는 곳이 있어요. 118-1번지 일대는 2026년 9월에 사업 계획을 주민에게 보여 줬어요. 이런 구역에 가게를 열 때는 두 가지를 알고 들어가야 해요.

· **영업 보상**: 재개발로 가게를 비우면 보통 넉 달치까지 손실을 보상해요. 그런데 받을 사람은 정비계획을 주민에게 처음 알린 날을 기준으로 가려요. 그 뒤에 문을 연 가게는 빠질 수 있어요
· **권리금**: 재개발로 곧 헐릴 건물이면 건물주가 계약 갱신을 거절할 수 있고, 권리금을 지켜 주는 규정도 적용되지 않아요. 대법원은 그때를 관리처분계획 인가가 났거나 곧 날 것이 분명할 때로 봤어요

> 계약하기 전에 토지이음에서 번지를 넣고 '정비구역'이나 '재정비촉진지구'라는 말이 있는지부터 보세요

을지로3가 118-1번지 일대 공람: [토지이음 2026.9.11](https://eum.go.kr/web/cp/hr/hrPeopleHearDet.jsp?pageNo=42&seq=5716)
보상받는 사람을 가리는 날: [법제처](https://opinion.lawmaking.go.kr/nl4li/lsItptEmp/450377?mode=all)
보상하는 기간: [생활법령정보](https://www.easylaw.go.kr/CSA/template/hwp/csm/1168/3-2-3-6/parsed/content.view.html)
권리금 규정이 빠지는 때: [대법원 판결](https://www.scourt.go.kr/sjudge/1606885899964_141139.pdf)
번지로 찾아보기: [토지이음](https://www.eum.go.kr)

## 을지로3가 식당의 절반은 1층이 아니에요

![](floor.png)

층을 적은 207곳 가운데 99곳이 2층 위나 지하에 있어요. 연남동에서는 2층 위와 지하 자리에 다음 가게가 잘 안 들어왔는데, 을지로3가는 2층과 3층에도 계속 새로 열어요. 1층 월세가 부담이라면 견줘 볼 만한 차이예요.

## 이어서 볼 글

NEXTLINE

계약하려는 주소에 그동안 어떤 가게가 거쳐 갔는지 궁금하다면, 이 블로그에서 찾아 드리는 서비스가 있어요 → [상가 권리금 주기 전 이력 점검 (크몽)](https://kmong.com/gig/880284)

행정안전부 지방행정 인허가 데이터에서 업태를 호프·통닭, 대포집·소주방, 감성주점, 라이브카페로 신고한 일반음식점을 술집으로 셌어요. 치킨집은 들어 있고, 경양식이나 기타로 신고한 와인바는 빠져 있어요. 두 달도 안 돼 닫은 곳은 뺐어요. 같은 번지 같은 층에 새로 신고한 음식점을 이어 봤고, 다시 술집이 된 4곳 가운데 한 곳은 이름이 거의 같아 신고만 바꾼 곳일 수 있어요. 옷 가게나 사무실은 이 기록에 나오지 않아요.
자료: [공공데이터포털 일반음식점 인허가](https://www.data.go.kr/data/15154916/openapi.do)'''.replace('NEXTLINE',"1월 26일에는 '배달앱 세 곳 정산 내역을 한 장으로 모으려면?'을 올려요. 동네 숫자는 매주 한 곳씩 새로 올리니, 이웃 추가해 두면 후보 동네를 같은 방법으로 견줄 수 있어요.")+AI,{
'cover':표지('창업','동네 숫자 14편 · 을지로','다시 술집이 된 건 4곳','술집이 닫은 자리 36곳을 하나씩 찾아봤어요',판(밤(),'0 0 960 560'),'행정안전부 인허가 데이터 · 2026년 12월 31일 조회 · 옷 가게나 사무실은 안 나와요'),
'line':창G('연말에 영업 중이던 식당과 술집',줄(),'일반음식점만 셈 · 행정안전부 인허가 데이터, 2026년은 12월 31일'),
'floor':창G('을지로3가 식당과 술집, 층마다',T(['층','지금 영업 중','2021년부터 새로 연 곳'],[['1층','108곳','58곳'],['2층','!53곳','31곳'],['3층 이상','!33곳','19곳'],['지하','!13곳','8곳']]),'층을 적지 않은 16곳은 뺐어요 · 2026년 12월 31일')})
