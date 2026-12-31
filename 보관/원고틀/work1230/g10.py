from g1 import *
s='''<rect x=20 y=20 width=430 height=520 rx=26 fill="#F1F5F3"/><rect x=510 y=20 width=430 height=520 rx=26 fill="#F1F5F3"/>
<text x=235 y=76 text-anchor=middle font-size=38 font-weight=800 fill="#0B5D56">손님이 온다</text><text x=725 y=76 text-anchor=middle font-size=38 font-weight=800 fill="#C9432C">내가 간다</text>
<rect x=140 y=104 width=190 height=330 rx=26 fill="#1D2B28"/><rect x=152 y=124 width=166 height=290 rx=10 fill="#fff"/><rect x=152 y=124 width=166 height=112 fill="#D7E8E3"/><path d="M235 148c-22 0-36 15-36 34c0 24 36 46 36 46s36-22 36-46c0-19-14-34-36-34z" fill="#C9432C"/><circle cx=235 cy=182 r=12 fill="#fff"/><rect x=168 y=254 width=100 height=16 rx=8 fill="#1D2B28"/><rect x=168 y=284 width=134 height=12 rx=6 fill="#C9D6D2"/><rect x=168 y=306 width=118 height=12 rx=6 fill="#C9D6D2"/><g fill="#F5C84B"><circle cx=176 cy=342 r=8 /><circle cx=198 cy=342 r=8 /><circle cx=220 cy=342 r=8 /><circle cx=242 cy=342 r=8 /></g><rect x=168 y=366 width=134 height=34 rx=8 fill="#0B5D56"/>
<rect x=540 y=124 width=370 height=290 rx=16 fill="#fff" stroke="#1D2B28" stroke-width=8 /><path d="M540 164H910" stroke="#1D2B28" stroke-width=6 /><circle cx=566 cy=144 r=7 fill="#C9432C"/><circle cx=590 cy=144 r=7 fill="#F5C84B"/><circle cx=614 cy=144 r=7 fill="#4E9A5B"/><rect x=562 y=186 width=156 height=108 rx=8 fill="#C9D6D2"/><rect x=732 y=186 width=156 height=108 rx=8 fill="#F5C84B"/><text x=640 y=250 text-anchor=middle font-size=30 font-weight=800 fill="#5B6B66">공사 전</text><text x=810 y=250 text-anchor=middle font-size=30 font-weight=800 fill="#1D2B28">공사 뒤</text><rect x=562 y=314 width=200 height=14 rx=7 fill="#C9D6D2"/><rect x=562 y=340 width=160 height=14 rx=7 fill="#C9D6D2"/><rect x=732 y=346 width=156 height=46 rx=10 fill="#C9432C"/><text x=810 y=379 text-anchor=middle font-size=26 font-weight=800 fill="#fff">견적 문의</text>
<text x=235 y=496 text-anchor=middle font-size=34 font-weight=800 fill="#1D2B28">플레이스부터 채우기</text><text x=725 y=496 text-anchor=middle font-size=34 font-weight=800 fill="#1D2B28">홈페이지도 만들기</text>'''
글('2027-01-20-가게홈페이지6-네이버플레이스','네이버 플레이스만 있으면 홈페이지는 없어도 될까?','네이버플레이스,가게홈페이지,홈페이지제작,스마트플레이스,소상공인홈페이지','가게 홈페이지','13:00','''손님이 가게로 찾아오는 식당, 카페, 미용실은 네이버 플레이스만 잘 채워도 홈페이지 없이 시작할 수 있어요. 견적을 내고 찾아가서 일하는 인테리어, 청소, 이사 업체는 홈페이지가 따로 있어야 유리해요. 손님이 값과 지난 작업을 길게 비교하는데, 플레이스에는 그걸 다 적을 자리가 작거든요.

![](cover.png)

> 한눈에 보기
> · 값이 정해져 있고 손님이 오는 가게: **플레이스부터**
> · 견적을 내고 내가 찾아가는 일: **홈페이지도**
> · 플레이스 화면과 규칙은 네이버가 바꾸면 그대로 따라가야 해요

## 업종마다 무엇이 먼저일까

![](table.png)

헷갈리면 지난달에 받은 전화를 떠올려 보세요. "몇 시까지 해요?", "주차돼요?"가 많으면 플레이스에 적으면 끝나요. "우리 집도 되나요?", "얼마쯤 들어요?"가 많으면 그 답을 길게 적어 둘 내 페이지가 있어야 해요.

## 플레이스에서 내 마음대로 못 하는 것

2026년에만 두 번 달라졌어요. 4월 6일부터는 손님이 별점 다섯 개로 점수를 남길 수 있어요. 지금은 쓴 사람과 사장님에게만 보이고, 언제 어떻게 보여 줄지는 네이버가 따로 알리기로 했어요. 보이게 할지는 사장님이 골라요. 10월 29일부터 11월 12일까지는 음식점 검색 화면을 바꾸는 시험도 했어요. 가게 사진이 조금 작아지고 쿠폰 자리가 옮겨졌어요.

홈페이지는 돈과 시간이 드는 대신 무엇을 먼저 보여 줄지 내가 정해요. 가게를 옮기거나 이름을 바꿔도 주소와 글이 그대로 남아요.

별점 기록: [네이버 보도자료 2026.3.18](https://www.navercorp.com/media/pressReleasesDetail?seq=34423)
음식점 화면 시험: [아이보스](https://www.i-boss.co.kr/ab-6141-73085)

## 돈 들이기 전에 오늘 채울 다섯 칸

홈페이지를 만들든 안 만들든 플레이스는 먼저 채워 두세요. 홈페이지를 본 손님도 마지막에는 지도에서 길을 찾아요.

☐ 쉬는 날과 명절에 여는 시간
☐ 가장 많이 나가는 메뉴나 작업 세 가지와 값
☐ 주차할 곳과 들어오는 문
☐ 첫 사진 세 장: 가게 앞, 대표 메뉴, 앉는 자리
☐ 전화를 못 받을 때 남길 곳(톡톡이나 문자)

> 다섯 칸을 채우고도 같은 질문이 하루에 세 번 넘게 온다면, 그때가 내 페이지를 만들 때예요

## 이어서 볼 글

1월 27일에는 '홈페이지를 만들었는데 문의가 없다면 어디부터 볼까?'를 올릴게요. 가게 홈페이지 이야기는 수요일마다 올리니, 이웃 추가해 두면 돈 들이기 전에 한 편씩 볼 수 있어요.
만드는 값이 궁금하다면: [홈페이지 만들기, 혼자 vs 맡기기 시간·돈 비교](https://blog.naver.com/changup_number/224529106533)

플레이스에 못 담는 작업 사진과 견적 문의 칸이 필요하다면, 이 블로그에서 만들어 드리는 서비스예요 → [가게·업체 홈페이지 제작 (크몽)](https://kmong.com/gig/900923)

2026년 12월 31일에 확인했어요. 네이버 화면과 규칙은 바뀔 수 있어요.'''+AI,{
'cover':표지('창업','플레이스와 홈페이지','누가 움직이는지 보세요','손님이 오면 플레이스, 내가 가면 홈페이지도',판(s,'0 0 960 560'),'가게 홈페이지 연재 6편 · 그림은 이해를 돕는 보기예요'),
'table':창G('무엇부터 채울까',T(['하는 일','먼저','홈페이지가 도움 되는 때'],[['식당, 카페','플레이스','단체 예약이나 지점이 여럿일 때'],['미용실, 네일','플레이스','작업 사진이 많이 쌓였을 때'],['학원, 공방','둘 다','시간표와 신청을 받을 때'],['!청소, 이사','홈페이지도','평수마다 값을 알려 줄 때'],['!인테리어, 시공','홈페이지도','공사 전과 뒤 사진을 보여 줄 때']]),'값이 정해져 있나, 견적을 내야 하나로 나눴어요')})
