# hallmark 디자인 스킬 (홈페이지 제작용)

- 넣은 날: 2026-12-10, 사용자 승인(트렌드 분석 대화, 17:10 'ㄱㄱ')
- 위치: `.claude/skills/hallmark/` — 이 저장소에서 Claude Code를 열면 자동으로 쓸 수 있음
- 원본: github.com/nutlope/hallmark (Together AI, MIT), 커밋 04977e1 (2026-11-11). 테스트·예제 파일만 뺌.
- 하는 일: 새 홈페이지·랜딩 시안을 만들 때 테마·구조를 고르고, 'AI가 만든 티'(뻔한 글꼴·보라 그라데이션·카드 반복 등) 검사 후 고쳐서 냄. 동사: build(기본) / audit(점검) / redesign / study(남의 화면에서 디자인 규칙만 뽑기).
- 같이 쓰기: 먼저 Anthropic frontend-design 스킬로 방향 → hallmark로 검사·다듬기.

## 쓰지 않는 것
- `scripts/install-hook.mjs`: .claude/settings.json 을 고침 → 실행하지 않음(설정 변경은 사용자 확인).
- `scripts/imagegen.mjs`: TOGETHER_API_KEY가 있어야 돌아가는 유료 이미지 생성 → 키를 넣지 않음.
- 고객사 실제 브랜드는 기억으로 꾸미지 말고 고객이 준 자료만(스킬의 brand-truth 규칙).
- study로 남의 사이트를 볼 때는 규칙만 참고, 문구·이미지는 쓰지 않음.
