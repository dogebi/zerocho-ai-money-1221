#!/usr/bin/env python3
"""zerocho-ai-money-1221 — 4-locale teardown page builder.

Writes index.html (ko) + en/ zh/ ja/ index.html, content.js, app.js from the T dict
and inline SVG functions. Every visual is an SVG redraw (no frames, no photos).
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from text_zh_ja import T_ZJ  # noqa: E402

VIDEO = '3jt5_ewYqxU'
SLUG = 'zerocho-ai-money-1221'
OWNER = 'dogebi'
DATE = '2026.12.21'
SITE = 'https://%s.github.io/%s/' % (OWNER, SLUG)

CHAPTERS = [
    ('00:00', {'ko': '피클로 월 몇천만 원을 벌었다고요?', 'en': '“Made tens of millions a month with Pikeul?”',
               'zh': '靠 Pikeul 月入几千万？', 'ja': 'Pikeulで月に数千万稼いだ？'}),
    ('00:52', {'ko': 'Fish Audio S3 Pro로 복제한 제 목소리와 실제 녹음 비교', 'en': 'Cloned voice vs real recording (Fish Audio S3 Pro)',
               'zh': 'Fish Audio S3 Pro 克隆声音与真实录音对比', 'ja': 'Fish Audio S3 Pro で複製した声と実録音の比較'}),
    ('01:50', {'ko': '첫 번째 질문, 왜 그 방법을 남에게 알려 줄까?', 'en': 'Question one: why tell anyone?',
               'zh': '第一个问题：为什么要把方法告诉别人？', 'ja': '一つ目の質問：なぜ他人に教えるのか'}),
    ('03:27', {'ko': '두 번째 질문, 다시 해도 같은 돈을 벌 수 있을까?', 'en': 'Question two: would it work again?',
               'zh': '第二个问题：再来一次还能赚到同样的钱吗？', 'ja': '二つ目の質問：もう一度やって同じ稼ぎが出るか'}),
    ('04:53', {'ko': '제가 수익화 강의를 하지 않는 이유', 'en': 'Why he does not sell monetization courses',
               'zh': '他为什么不做变现课程', 'ja': '収益化講座をやらない理由'}),
    ('06:15', {'ko': '매출액을 믿으면 안 되는 경우', 'en': 'When revenue numbers mislead',
               'zh': '什么时候营收数字不可信', 'ja': '売上高を信じてはいけない場合'}),
    ('07:25', {'ko': 'AI로 돈을 벌려면 어떤 문제를 풀어야 할까?', 'en': 'Which problem must AI solve to earn?',
               'zh': '要用 AI 赚钱，得解决什么问题？', 'ja': 'AIで稼ぐならどんな問題を解くか'}),
    ('09:38', {'ko': '한 번에 20분씩 아끼면 AI 구독료를 뽑을까?', 'en': 'Saving 20 minutes a time — does it pay the subscription?',
               'zh': '每次省 20 分钟，够抵 AI 订阅费吗？', 'ja': '1回20分の節約でAI購読料は回収できるか'}),
    ('14:14', {'ko': '엑셀 자동화 외주와 비행 게임의 실제 수익 사례', 'en': 'Two public cases: Excel freelance work and a flight game',
               'zh': '两个公开案例：Excel 自动化外包与飞行游戏', 'ja': '実例二つ：Excel自動化の受託とフライトゲーム'}),
    ('16:27', {'ko': '같은 AI를 써도 경험에 따라 결과가 달라지는 이유', 'en': 'Why the same AI yields different results',
               'zh': '同样用 AI，结果为何不同', 'ja': '同じAIでも経験で結果が変わる理由'}),
    ('21:03', {'ko': '내 업무에 적용해 계산해 보기', 'en': 'Run the numbers on your own work',
               'zh': '套用到自己的工作算一遍', 'ja': '自分の業務に当てはめて計算する'}),
]

T = {}
T['ko'] = {
    'lang': 'ko', 'html_lang': 'ko',
    'title': 'AI로 월 몇천만 원? — 수익화 강의 결제 전 확인할 두 가지',
    'desc': '제로초 TV 23분 영상 해부: 피클 수익화 영상이 수상한 이유, 결제 전 두 가지 질문, 매출과 순이익, 아낀 시간 계산, 도메인 지식.',
    'kicker': '영상 해부 노트 · AI 수익화 강의 · 제로초 TV',
    'h1a': '월 몇천만 원', 'h1b': '그 얘기, 결제 전에', 'h1em': '두 가지만',
    'lede': '제로초 TV가 23분을 들여 “AI로 월 몇천만 원” 류의 영상을 해부합니다. 새 도구 소개가 아니라 <b>결제 버튼을 누르기 전에 던져야 할 두 개의 질문</b>(왜 남에게 알려 주나, 다시 해도 되나)과, AI로 아낀 시간을 돈으로 계산하는 법, 그리고 결과를 가르는 <b>도메인 지식</b> 이야기입니다.',
    'channel': 'ZeroCho TV', 'video_title': 'AI로 월 몇천만 원? 수익화 강의 결제 전 꼭 확인할 두 가지 + 어떻게 AI로 돈을 벌까',
    'published': '2026.12.18 · 23:08 · 1920×1080 30fps · 조회 3,613 (수집 시점)',
    'subject': '피클 수익화 영상 · 수익화 강의 · 2개 공개 사례(브록 코딩, 피터 레벨스)',
    'toc': ['한 줄 결론', '무엇을 비판하나', '결제 전 두 질문', '매출과 순이익', '아낀 시간 계산',
            '공개 사례 둘', '도메인 지식', '사람과 AI의 역할', '광고 고지', '영상 해부', '전체 스크립트'],
    's1_h': '한 줄 결론',
    's1_p': '영상의 주장을 한 문장으로 줄이면 이렇습니다. <b>“수익을 100% 보장한다는 말은 사기”</b>, 그리고 <b>모두가 같은 AI를 쓰는 시대에 차이를 만드는 건 도메인 지식</b>입니다. 그 사이에 결제 전에 확인할 두 질문과, 아낀 시간을 계산하는 산수가 놓여 있습니다.',
    'kpis': [('2', '결제 전에 던질 질문'), ('20분', '한 번에 아끼는 시간(예시)'), ('5시간', '한 달 누적(15회 기준)'),
             ('10만 원', '시급 2만 원 기준 월 시간 가치')],
    's1_small': '수치는 영상 발화와 화면 슬라이드에서 그대로 옮겼습니다. 계산 예시는 화자가 “가상의 숫자”라고 명시한 값입니다.',
    's2_h': '무엇을 비판하나: 유행과 수익은 별개',
    's2_p1': '화자가 비판 대상으로 못 박는 건 “피클로 월 몇천만 원 벌었다”는 <b>수익을 장담하는 광고 영상</b>입니다. 근거는 타이밍입니다. 피클은 AI 비서로는 <b>후발 주자</b>이고, 그 전에 다른 도구(Cursor·Claude·Hermes 등)를 세팅해도 같은 돈을 벌었어야 한다는 논리입니다.',
    's2_p2': '영상 슬라이드는 이를 한 줄로 정리합니다 — <b>“유행과 수익은 별개입니다.”</b> 지금 유행하는 도구가 등장한 시점과, 실제로 돈이 들어온 시점은 다르다는 것입니다. 화자는 “가짜가 아닌 경우도 있겠지만, 이렇게 올라오는 영상은 거의 다 가짜”라고 덧붙입니다.',
    's2_cap': '영상 화면을 SVG로 다시 그린 재구성입니다(원문 슬라이드 구성: 왼쪽 ‘이전 다른 AI 비서’ → 오른쪽 ‘지금 피클 유행’ 타임라인).',
    's3_h': '결제 전 두 가지 질문',
    's3_p1': '첫 번째 질문은 <b>“왜 이 방법을 우리한테 알려 주나?”</b>입니다. 경쟁자가 생기면 본인에게 좋을 게 없다는 게 화자의 설명입니다. 그래서 알려 준다면 보통 “이 분야는 끝물이니 강의로 마지막 한 번 더”라는 마인드일 가능성이 높다고 봅니다.',
    's3_p2': '두 번째 질문은 <b>“다시 해도 같은 돈을 벌 수 있나?”</b>입니다. 한 번의 성공이 운이었다면 재현되지 않습니다. 화자는 스타트업 10년 동안 운 좋게 성공한 사람이 다시 시도해 실패하는 걸 여러 번 봤다고 말합니다. 페이커·황정민 같은 “반복해서 성공한 사람”의 강의와 구분하라고 합니다.',
    's3_p3': '자기 고백도 있습니다. 강의를 10년 했고 <b>그 강의로 10억 넘게 팔았지만</b>, 과거로 돌아가 똑같이 팔 자신은 없어서 수익화 강의는 하지 않는다는 것입니다. “수익화 강의를 하지 않고 기술만 알려 주는 강의를 한다”는 게 화자의 선택입니다.',
    's3_cap': '재현 가능성 체크: 한 번 성공(✓ ✗ ✗)과 반복 성공(✓ ✓ ✓). 슬라이드 구성을 SVG로 다시 그렸습니다.',
    's4_h': '매출 ≠ 순이익',
    's4_p1': '화자는 “매출 100억을 몇 달 안에 내면 10억을 주겠다”는 내기를 가정합니다. 그러면 “만 원을 내면 만천 원을 돌려주는 서비스”를 만들면 매출은 금방 100억·1조까지 찍히지만 <b>수익은 나지 않는다</b>는 예시입니다. 타이틀과 내기 돈을 얻으려는 구조라는 것.',
    's4_p2': '실제 사업에서도 마찬가지입니다. 판매가 2만 원에 3만 원을 받으면 1만 원이 남는다고 생각하지만, 수수료·배송비·포장비·광고비·보관비·반품·불량·재고 손실을 빼면 <b>천 원</b>만 남는 경우가 있습니다. “매출과 순이익을 구별하라”는 게 이 대목의 결론입니다.',
    's4_p3': '강의 클립에서는 “수익을 100% 보장한다는 말은 사기”라고 못 박습니다. 쇼츠 자동화도 도구 이용료와 재생성 비용이 들어 “생각보다 돈이 많이 든다”고 말합니다.',
    's4_cap': '2만 원에 사서 3만 원에 판매: 명목 마진 1만 원과 실제 마진 1천 원(화자 예시).',
    's5_h': '아낀 시간 계산: 20분이 구독료를 넘나',
    's5_p1': 'AI로 돈을 버는 길은 새 매출만이 아닙니다. 원래 1시간 걸리던 일이 40분이 되면 <b>20분을 아낀 것</b>이고, 같은 일을 한 달에 15번 하면 <b>5시간</b>이 남습니다. 시급 2만 원이면 월 <b>10만 원어치</b> 시간입니다.',
    's5_p2': '여기서 화자가 강조하는 단서가 셋 있습니다. 첫째, 아낀 시간에는 <b>AI 결과물을 검토하는 시간</b>이 포함돼야 합니다. 둘째, 그 시간 가치에서 <b>구독료를 빼야</b> 합니다 — 월 10만 원어치를 아끼는데 구독료가 20만 원이면 적자입니다. 셋째, 자동화를 만드는 초반 시행착오는 <b>고정비</b>라 대체로 한 번만 들어가 무시할 수 있다고 봅니다.',
    's5_cap': '화자가 “예시 값·가상의 숫자”라고 명시한 계산을 슬라이드 구성대로 다시 그렸습니다.',
    's6_h': '공개 사례 둘: 30만 원 외주와 17일 ARR',
    's6_p1': '국내 사례는 비전공 직장인 출신 프리랜서 <b>브록 코딩</b>입니다. Cursor와 Claude Code로 <b>주문 알림 메일을 골라 엑셀로 정리하는 프로그램</b>을 만들어 <b>30만 원에 제안·납품</b>했습니다. 화자가 짚는 건 “2026년 5월 수익 5,000만 원”이라는 공개 수치가 <b>순이익이 아니라 매출</b>이고, 고객 일을 하나씩 맡은 외주라 <b>자동으로 들어오는 돈이 아니라는</b> 점입니다.',
    's6_p2': '해외 사례는 1인 사업가 <b>피터 레벨스</b>가 Cursor로 만든 브라우저 비행 게임입니다. “17일 만에 100만 달러 ARR”이라고 했지만, ARR은 <b>연환산</b>입니다. 17일간 번 돈을 12개월로 늘려 표시한 숫자이고, 이런 게임은 초반 반짝 후 꺾여 <b>1년을 가지 못했다</b>고 화자는 말합니다. “ARR은 사람을 속이는 단어”라는 표현까지 씁니다.',
    's6_cap': 'ARR 연환산 구조: 17일 매출에 12를 곱해 표기. 실제 17일 매출은 ARR 100만 달러의 약 1/21(역산 ≈ $47k)이며 화자는 1년 유지 가능성이 낮다고 봅니다.',
    's7_h': '도메인 지식이 가장 큰 차별점',
    's7_p1': '두 사례의 공통점으로 화자가 꼽는 게 도메인 지식입니다. ① <b>어떤 문제를 고르느냐</b> — 현장을 아는 사람은 반복되는 불편과 겉으로 안 보이는 원인을 찾습니다. ② <b>시간·비용·실패하면 안 되는 조건</b>을 미리 경험으로 압니다. ③ <b>결과를 판단하는 기준</b>입니다. 그럴듯한 답과 현장에서 쓸 수 있는 답은 다릅니다.',
    's7_p2': '예시 슬라이드: “A 모델과만 호환되고, 설치 공간 폭이 40cm 이상 확보돼야 한다”는 상품을 AI에 그냥 쓰게 하면 “설치가 간편합니다”가 나옵니다. 도메인 지식이 있는 사람은 호환 모델·폭 조건을 명시하고 “확인 안 된 사양은 덧붙이지 말라”고 요청합니다. 그래야 반품이 줄어듭니다.',
    's7_p3': '도메인 지식은 업무에서만 오지 않습니다. 게임을 좋아하던 <b>옵티마 아크의 김민 대표</b>는 경력도 아르바이트 경험도 없이 <b>슬롯 바운드</b>를 혼자 <b>20만 장</b> 팔았고, 매출은 <b>20억~30억</b> 수준이라고 화자는 전합니다. 취미와 흥미도 도메인 지식이 된다는 사례입니다.',
    's7_cap': '도메인 지식 세 항목과 “사람 → AI → 사람” 흐름은 영상 슬라이드 구성을 SVG로 다시 그린 것입니다.',
    's8_h': '사람과 AI의 역할, 그리고 연습문제',
    's8_p1': '“사람이 다 하고 AI는 조금만”이 아니라 역할을 나누라는 제안입니다. <b>사람이 누구의 문제를 풀지, 지켜야 할 기준을 정하고 → AI가 후보와 초안을 만들고 반복 개선하고 → 사람이 검증하고 결정</b>합니다. “AI가 처음부터 끝까지 자동화해 준다”는 환상을 깨라고 말합니다.',
    's8_p2': '영상은 마지막에 “내 반복 작업으로 계산해 보기” 연습문제를 줍니다. 수동 vs AI 사용 시간, 한 달 반복 횟수, 시간당 비용을 적어 월 이득을 구하고, 여기서 <b>구독료와 시행착오 비용</b>을 빼 보라는 것. 그리고 “내가 가진 도메인 지식이 뭔지”도 적어 보라고 합니다.',
    's8_p3': '화자는 “실제로 지금 AI를 쓴 사람이 <b>5%도 안 된다</b>”고 말합니다. 출처가 붙은 통계가 아니라 화자의 체감 진술이니 그대로 인용만 하고, 사실 주장으로 옮기지 않았습니다.',
    's8_cap': '영상 마무리 슬라이드 “겹겹이 방향을 만든다”: 사람(문제·기준) → AI(탐색·초안·반복) → 사람(검증·결정).',
    's9_h': '광고 고지: 이 영상은 유료 광고를 포함합니다',
    's9_p1': '영상 0:38~1:50 구간은 <b>Fish Audio S3 Pro</b> 유료 광고입니다. 앞서 “들으신 목소리는 AI가 만든 것”이라며 복제 음성을 실제 녹음과 비교하고, 톤·말끝까지 따라하는 예시를 들려줍니다.',
    's9_p2': '화면·설명란 기준 가격은 <b>API UTF-8 100만 바이트당 15달러</b>입니다. 2026년 12월 31일까지 <code>model</code> 헤더를 <code>s3-pro-free</code>로, <code>latency</code> 옵션을 생략하면 무료 체험. 설명란의 제휴 링크로 가입하면 2,000 크레딧 추가(총 10,000 크레딧), 월간 첫 달·연간 첫해 50% 할인도 함께 안내합니다.',
    's9_note': '이 페이지는 광고 링크를 싣지 않습니다. 가격·조건은 영상과 설명란 인용이며 변경될 수 있습니다.',
    's10_h': '영상 해부',
    's10_p1': '23분 8초(1,387.8초) · 1920×1080 30fps · 41,633프레임 · h264. 화면은 <b>다크 그린 슬라이드 + 우하단 화자 인셋 + 하단 자막</b>의 고정 레이아웃입니다. 자동 분해 기준 <b>38컷, 평균 24.1초</b>(컷 13 · 점프 23 · 디졸브 1)로, 한 장의 슬라이드가 한 챕터의 논지를 길게 유지합니다.',
    's10_t1': '화면 구성',
    's10_t1v': '구성 비율',
    's10_t1n': '내용',
    's10_rows': [
        ('대부분', '슬라이드 + 화자 인셋', '진한 녹색 배경, 좌측 슬라이드, 우하단 화자 카메라 인셋, 하단 자막'),
        ('챕터 시작', '챕터 카드', '챕터 번호와 제목 카드가 새 슬라이드로 등장'),
        ('00:38~01:50', '광고 삽입', 'Fish Audio S3 Pro 비교 슬라이드(실제 녹음 vs AI 음성)'),
    ],
    's10_a2': '자동 분해(장면 분할)는 이 영상을 슬라이드·화자 인셋 중심으로 기록합니다. 분류 수치는 참고용이며, 화면 내용은 슬라이드를 직접 읽어 정리했습니다.',
    's10_a3': '하단 자막은 한국어 자동 자막이고, 전체 스크립트 섹션은 그 자막을 문단으로 정리한 원문입니다.',
    's10_a4': '화자 육성 내레이션 + 광고 구간의 AI 복제 음성 + BGM. 별도 음향 측정값은 페이지에 기재하지 않았습니다.',
    's10_ch': '구간별 타임라인',
    's11_h': '전체 스크립트',
    's11_p': '한국어 자동 자막을 문단 단위로 정리한 원문입니다. 자동 인식 오류가 있으니 본문 수치와 대조해 읽으세요.',
    's11_sum': '스크립트 펼치기',
    'ref_note': '도표는 모두 영상 슬라이드와 발화에서 수치를 가져와 SVG로 다시 그린 것입니다. 사진·영상 프레임은 쓰지 않습니다.',
    'footer1': '원본 영상:', 'footer2': '영상 해부 · 정리:', 'footer3': '수치는 영상 발화·화면 슬라이드 인용이며, 계산 예시는 화자가 가상의 숫자라고 밝힌 값입니다. 비공식 정리 노트입니다.',
    'toc_title': '목차',
    'topbar': '영상 해부 노트',
    'meta_src': '원본', 'meta_pub': '공개', 'meta_subj': '비교 대상',
    's10_t1d': '내용', 's10_a3h': '자막과 오버레이', 's10_a4h': '소리',
    'timeline_lbl': ('이전: 다른 AI 비서', '지금: 피클 유행'),
    's2_axis': '영상이 올라온 시점과 실제로 돈이 들어온 시점은?',
    'repro_r1': '한 번 성공', 'repro_r2': '여러 번 성공',
    'repro_note': '반복 시도 예시 — 재현 가능성을 기준으로 보라',
    'flow_steps': ('사람: 문제·기준', 'AI: 탐색·초안·반복', '사람: 검증·결정'),
    'closer': '두 가지만',
    'pres_open': '발표 모드', 'pres_aria': '발표 모드 열기',
    'prev': '← 이전', 'next': '다음 →', 'auto': '자동 재생', 'pause': '일시 정지',
    'full': '전체 화면', 'exit': '나가기', 'exit_aria': '발표 모드 나가기',
    'hints': '← → 이동 · F 전체 화면 · ESC 나가기',
    'calc_lbl': ['① 한 번 20분 아끼기', '② 한 달 아끼기', '③ 시간당 내 몫'],
    'calc_sub': ['60분 → 40분 (검토·수정 포함)', '20분 × 15회 = 5시간', '5시간 × 2만 원 = 10만 원어치 시간'],
    'q_cards': [('첫 번째 질문', '왜 남에게 알려 주나?', '알려 줄 이유가 없다면 이유는 하나 — 강의로 마지막 한 번'),
                ('두 번째 질문', '다시 해도 같은 돈이 되나?', '한 번 성공(운)과 반복 성공(재현)을 구분')],
    'domain_cards': [('① 문제 선택', '반복되는 불편과 보이지 않는 원인'), ('② 제약', '시간·비용·실패하면 안 되는 조건'),
                     ('③ 판정 기준', '그럴듯한 답 ≠ 쓸 수 있는 답')],
    'margin_lbl': ['2만 원에 사서 3만 원에 판다', '실제 남는 돈'], 'margin_v': ['10,000원', '1,000원'],
    'arr_lbl': ['17일 매출 × 12 = ARR', '실제 17일 매출(역산)'], 'arr_v': ['$1,000,000', '≈ $47,000'],
}

# ---------------------------------------------------------------- svg helpers
def svg_defs():
    return ('<svg width="0" height="0" style="position:absolute" aria-hidden="true">'
            '<defs>'
            '<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            '<path d="M0 0 L10 5 L0 10 z" fill="currentColor"/></marker>'
            '</defs></svg>')


def esc(s):
    return html.escape(s, quote=False)


def svg_timeline(L):
    """s2: 유행과 수익은 별개 타임라인 (slide reconstruction)."""
    a, b = L['timeline_lbl']
    return f'''<svg viewBox="0 0 720 190" role="img" aria-label="{esc(L['s2_cap'])}">
  <line x1="40" y1="104" x2="680" y2="104" stroke="var(--rule)" stroke-width="1.5"/>
  <circle cx="120" cy="104" r="7" fill="var(--accent)"/>
  <circle cx="560" cy="104" r="7" fill="var(--accent-2)"/>
  <text x="120" y="62" text-anchor="middle" font-size="19" font-weight="700" fill="var(--ink)">{esc(a)}</text>
  <text x="120" y="140" text-anchor="middle" font-size="14" fill="var(--ink-3)">Cursor · Claude · Hermes</text>
  <text x="560" y="62" text-anchor="middle" font-size="19" font-weight="700" fill="var(--accent-2)">{esc(b)}</text>
  <text x="560" y="140" text-anchor="middle" font-size="14" fill="var(--ink-3)">Pikeul</text>
  <text x="340" y="176" text-anchor="middle" font-size="13" fill="var(--ink-3)">{esc(L['s2_axis'])}</text>
  <line x1="600" y1="104" x2="660" y2="104" stroke="currentColor" stroke-width="1.2" marker-end="url(#ar)"/>
</svg>'''


def svg_repro(L):
    """s3: 재현 가능성 매트릭스 (한 번 성공 / 여러 번 성공)."""
    ok = ('<rect x="0" y="0" width="46" height="46" rx="9" fill="var(--accent)" opacity=".16" stroke="var(--accent)"/>'
          '<path d="M10 24 l9 9 l17 -19" fill="none" stroke="var(--accent)" stroke-width="4"/>')
    no = ('<rect x="0" y="0" width="46" height="46" rx="9" fill="none" stroke="var(--rule)" stroke-width="1.5"/>'
          '<path d="M13 13 L33 33 M33 13 L13 33" fill="none" stroke="var(--ink-3)" stroke-width="3"/>')
    def row(y, cells, label):
        out = [f'<text x="0" y="{y + 30}" font-size="16" font-weight="700" fill="var(--ink)">{esc(label)}</text>']
        for i, c in enumerate(cells):
            out.append(f'<g transform="translate({250 + i * 78},{y})">{c}</g>')
        return ''.join(out)
    return f'''<svg viewBox="0 0 720 190" role="img" aria-label="{esc(L['s3_cap'])}">
  {row(18, [ok, no, no], L['repro_r1'])}
  {row(84, [ok, ok, ok], L['repro_r2'])}
  <text x="250" y="170" font-size="13" fill="var(--ink-3)">{esc(L['repro_note'])}</text>
</svg>'''


def svg_calc(L):
    """s5: 아낀 시간 계산 3단계."""
    rows = ''
    for i, (k, s) in enumerate(zip(L['calc_lbl'], L['calc_sub'])):
        y = 22 + i * 52
        rows += (f'<rect x="0" y="{y}" width="720" height="42" rx="8" fill="var(--fig-bg)" stroke="var(--rule)"/>'
                 f'<text x="16" y="{y + 18}" font-size="12" fill="var(--ink-3)">{esc(k)}</text>'
                 f'<text x="16" y="{y + 35}" font-size="17" font-weight="700" fill="var(--ink)">{esc(s)}</text>')
    return f'<svg viewBox="0 0 720 186" role="img" aria-label="{esc(L["s5_cap"])}">{rows}</svg>'


def svg_margin(L):
    """s4: 명목 마진 vs 실제 마진."""
    a, b = L['margin_lbl']
    va, vb = L['margin_v']
    return f'''<svg viewBox="0 0 720 150" role="img" aria-label="{esc(L['s4_cap'])}">
  <text x="0" y="24" font-size="15" fill="var(--ink-2)">{esc(a)}</text>
  <rect x="0" y="36" width="660" height="34" rx="4" fill="var(--accent)" opacity=".9"/>
  <text x="672" y="60" font-size="17" font-weight="700" fill="var(--ink)">{esc(va)}</text>
  <text x="0" y="104" font-size="15" fill="var(--ink-2)">{esc(b)}</text>
  <rect x="0" y="116" width="66" height="34" rx="4" fill="var(--accent-2)"/>
  <text x="80" y="140" font-size="17" font-weight="700" fill="var(--ink)">{esc(vb)}</text>
</svg>'''


def svg_arr(L):
    """s6: ARR 연환산 구조."""
    a, b = L['arr_lbl']
    va, vb = L['arr_v']
    return f'''<svg viewBox="0 0 720 150" role="img" aria-label="{esc(L['s6_cap'])}">
  <text x="0" y="22" font-size="15" fill="var(--ink-2)">{esc(a)}</text>
  <rect x="0" y="34" width="660" height="32" rx="4" fill="var(--accent)"/>
  <text x="672" y="56" font-size="17" font-weight="700" fill="var(--ink)">{esc(va)}</text>
  <text x="0" y="100" font-size="15" fill="var(--ink-2)">{esc(b)}</text>
  <rect x="0" y="112" width="31" height="32" rx="4" fill="var(--accent-2)"/>
  <text x="46" y="134" font-size="17" font-weight="700" fill="var(--ink)">{esc(vb)}</text>
</svg>'''


def svg_domain(L):
    """s7: 도메인 지식 3요소 + 사람→AI→사람."""
    cards = ''
    for i, (t, d) in enumerate(L['domain_cards']):
        x = i * 244
        cards += (f'<rect x="{x}" y="0" width="228" height="88" rx="8" fill="var(--fig-bg)" stroke="var(--rule)"/>'
                  f'<text x="{x + 16}" y="30" font-size="17" font-weight="700" fill="var(--accent)">{esc(t)}</text>'
                  f'<text x="{x + 16}" y="56" font-size="12.8" fill="var(--ink-2)">{esc(d)}</text>')
    steps = L['flow_steps']
    flow = ''
    for i, s in enumerate(steps):
        x = i * 244
        col = 'var(--accent)' if i != 1 else 'var(--ink-2)'
        flow += (f'<rect x="{x}" y="118" width="200" height="44" rx="8" fill="none" stroke="{col}" stroke-width="1.5"/>'
                 f'<text x="{x + 100}" y="146" text-anchor="middle" font-size="15" font-weight="700" fill="var(--ink)">{esc(s)}</text>')
        if i < 2:
            flow += f'<line x1="{x + 204}" y1="140" x2="{x + 240}" y2="140" stroke="currentColor" stroke-width="1.2" marker-end="url(#ar)"/>'
    return f'''<svg viewBox="0 0 720 180" role="img" aria-label="{esc(L['s7_cap'])}">{cards}{flow}</svg>'''


# ---------------------------------------------------------------- page
def section_html(L):
    toc = L['toc']
    ids = ['s1', 's2', 's3', 's4', 's5', 's6', 's7', 's8', 's9', 'anatom', 'script']
    toc_html = ''.join(f'<a href="#{i}">{esc(t)}</a>' for i, t in zip(ids, toc))

    kpis = ''.join(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>'
                   for v, k in L['kpis'])

    ch_items = ''.join(
        f'<a href="https://youtu.be/{VIDEO}?t={int(t[:2]) * 60 + int(t[3:])}" target="_blank" rel="noopener">'
        f'<span class="ts">{t}</span><span>{esc(d[L["lang"]])}</span></a>'
        for t, d in CHAPTERS)

    rows = ''.join(f'<tr><td class="num">{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>' for a, b, c in L['s10_rows'])

    def fig(svg, cap):
        return f'<div class="chartwrap">{svg}<p class="chartcap">{esc(cap)}</p></div>'

    return f'''<aside class="toc">
  <div class="toc-title">{esc(L['toc_title'])}</div>
  {toc_html}
</aside>

<main>
<section id="s1">
  <h2><span class="num">01</span>{esc(L['s1_h'])}</h2>
  <p>{L['s1_p']}</p>
  <div class="kpis">{kpis}</div>
  <p class="small">{esc(L['s1_small'])}</p>
</section>

<section id="s2">
  <h2><span class="num">02</span>{esc(L['s2_h'])}</h2>
  <p>{L['s2_p1']}</p>
  <p>{L['s2_p2']}</p>
  {fig(svg_timeline(L), L['s2_cap'])}
</section>

<section id="s3">
  <h2><span class="num">03</span>{esc(L['s3_h'])}</h2>
  <p>{L['s3_p1']}</p>
  <p>{L['s3_p2']}</p>
  <p>{L['s3_p3']}</p>
  {fig(svg_repro(L), L['s3_cap'])}
</section>

<section id="s4">
  <h2><span class="num">04</span>{esc(L['s4_h'])}</h2>
  <p>{L['s4_p1']}</p>
  <p>{L['s4_p2']}</p>
  <p>{L['s4_p3']}</p>
  {fig(svg_margin(L), L['s4_cap'])}
</section>

<section id="s5">
  <h2><span class="num">05</span>{esc(L['s5_h'])}</h2>
  <p>{L['s5_p1']}</p>
  <p>{L['s5_p2']}</p>
  {fig(svg_calc(L), L['s5_cap'])}
</section>

<section id="s6">
  <h2><span class="num">06</span>{esc(L['s6_h'])}</h2>
  <p>{L['s6_p1']}</p>
  <p>{L['s6_p2']}</p>
  {fig(svg_arr(L), L['s6_cap'])}
</section>

<section id="s7">
  <h2><span class="num">07</span>{esc(L['s7_h'])}</h2>
  <p>{L['s7_p1']}</p>
  <p>{L['s7_p2']}</p>
  <p>{L['s7_p3']}</p>
  {fig(svg_domain(L), L['s7_cap'])}
</section>

<section id="s8">
  <h2><span class="num">08</span>{esc(L['s8_h'])}</h2>
  <p>{L['s8_p1']}</p>
  <p>{L['s8_p2']}</p>
  <p>{L['s8_p3']}</p>
</section>

<section id="s9">
  <h2><span class="num">09</span>{esc(L['s9_h'])}</h2>
  <p>{L['s9_p1']}</p>
  <p>{L['s9_p2']}</p>
  <p class="small">{esc(L['s9_note'])}</p>
</section>

<section id="anatom">
  <h2><span class="num">10</span>{esc(L['s10_h'])}</h2>
  <p>{esc(L['s10_p1'])}</p>
  <h3>{esc(L['s10_ch'])}</h3>
  <div class="chapters" id="chapterList">{ch_items}</div>
  <h3>{esc(L['s10_t1'])}</h3>
  <div class="tablewrap"><table>
    <thead><tr><th>{esc(L['s10_t1v'])}</th><th>{esc(L['s10_t1n'])}</th><th>{esc(L['s10_t1d'])}</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
  <p class="small">{esc(L['s10_a2'])}</p>
  <div class="twocol">
    <div><h3>{esc(L['s10_a3h'])}</h3><p>{esc(L['s10_a3'])}</p></div>
    <div><h3>{esc(L['s10_a4h'])}</h3><p>{esc(L['s10_a4'])}</p></div>
  </div>
</section>

<section id="script">
  <h2><span class="num">11</span>{esc(L['s11_h'])}</h2>
  <p>{esc(L['s11_p'])}</p>
  <details class="script">
    <summary>{esc(L['s11_sum'])}</summary>
    <div id="scriptBody"></div>
  </details>
  <p class="small">{esc(L['ref_note'])}</p>
</section>
</main>'''


def page(L):
    pre = './' if L['lang'] == 'ko' else '../'
    lang = L['lang']
    def lang_link(code, label):
        href = pre if code == 'ko' else pre + code + '/'
        cls = ' class="on"' if code == lang else ''
        return f'<a{cls} href="{href}">{label}</a>'
    return f'''<!doctype html>
<html lang="{L['html_lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(L['title'])}</title>
<meta name="description" content="{esc(L['desc'])}">
<meta name="theme-color" content="#ebf0ed" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111b22" media="(prefers-color-scheme: dark)">
<script>(function(){{try{{var r=document.documentElement;var s=localStorage.getItem('theme');if(s==='light'||s==='dark'){{r.dataset.theme=s;return;}}var d=r.getAttribute('data-theme-default')==='dark';var o=!!(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches);r.dataset.theme=d?'dark':(o?'dark':'light');}}catch(e){{}}}})();</script>
<link rel="stylesheet" href="{pre}styles.css">
<link rel="alternate" hreflang="ko" href="{SITE}">
<link rel="alternate" hreflang="en" href="{SITE}en/">
<link rel="alternate" hreflang="zh" href="{SITE}zh/">
<link rel="alternate" hreflang="ja" href="{SITE}ja/">
<link rel="alternate" hreflang="x-default" href="{SITE}">
</head>
<body>

<div class="topbar">
  <div class="wrap">
    <span>{esc(L['topbar'])} / {DATE}</span>
    <span class="right">
      <button class="themebtn presbtn" type="button" data-present aria-label="{esc(L['pres_aria'])}">{esc(L['pres_open'])}</button>
      <button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>
      <span class="langs">{lang_link('ko','KO')}{lang_link('en','EN')}{lang_link('zh','中文')}{lang_link('ja','日本語')}</span>
    </span>
  </div>
</div>

<header class="wrap">
  <div class="hero">
    <div>
      <p class="kicker">{esc(L['kicker'])}</p>
      <h1>{esc(L['h1a'])}<br>{esc(L['h1b'])}<br><em>{esc(L['h1em'])}</em></h1>
      <p class="lede">{L['lede']}</p>
    </div>
    <dl class="hero-meta">
      <dt>{esc(L['meta_src'])}</dt><dd>{esc(L['channel'])}<br>「{esc(L['video_title'])}」</dd>
      <dt>{esc(L['meta_pub'])}</dt><dd>{esc(L['published'])}</dd>
      <dt>{esc(L['meta_subj'])}</dt><dd>{esc(L['subject'])}</dd>
    </dl>
  </div>
</header>

{svg_defs()}

<div class="wrap">
<div class="shell">
{section_html(L)}
</div>
</div>

<footer>
  <div class="wrap">
    <div>{esc(L['footer1'])} <a href="https://youtu.be/{VIDEO}" target="_blank" rel="noopener">{esc(L['channel'])}</a><br>
      {esc(L['footer2'])} {OWNER}</div>
    <div>{esc(L['footer3'])}<br>{DATE}</div>
  </div>
</footer>

<div id="deck" hidden>
  <div id="dviewport"><div id="dstage"></div></div>
  <div id="dhud">
    <span class="dcount" id="dcounter">1 / 12</span>
    <span class="dbar"><i id="dprog"></i></span>
    <button type="button" data-d="prev">{esc(L['prev'])}</button>
    <button type="button" data-d="next">{esc(L['next'])}</button>
    <button type="button" data-d="auto">{esc(L['auto'])}</button>
    <button type="button" data-d="full">{esc(L['full'])}</button>
    <button type="button" data-d="exit" aria-label="{esc(L['exit_aria'])}">{esc(L['exit'])}</button>
    <span class="hints">{esc(L['hints'])}</span>
  </div>
</div>

<script>window.LANG='{lang}';window.ASSET_BASE='{pre}';window.DECK={{"closer":"{esc(L['closer'])}","auto":"{esc(L['auto'])}","pause":"{esc(L['pause'])}"}};</script>
<script src="{pre}present.js"></script>
<script src="{pre}content.js"></script>
<script src="{pre}transcript.js"></script>
<script src="{pre}app.js"></script>
<script src="{pre}theme.js" defer></script>
</body>
</html>'''


APP_JS = r'''/* chapters, transcript, TOC highlight (4-locale teardown page) */
(function () {
  var links = [].slice.call(document.querySelectorAll('aside.toc a'));
  var secs = links.map(function (a) { return document.querySelector(a.getAttribute('href')); }).filter(Boolean);
  if ('IntersectionObserver' in window && secs.length) {
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) links.forEach(function (a) {
          a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id);
        });
      });
    }, { rootMargin: '-15% 0px -70% 0px' });
    secs.forEach(function (s) { obs.observe(s); });
  }
  var body = document.getElementById('scriptBody');
  if (body && window.TRANSCRIPT) {
    body.innerHTML = window.TRANSCRIPT.map(function (p) { return '<p>' + p + '</p>'; }).join('');
  }
})();
'''


def main():
    allL = dict(T)
    allL.update(T_ZJ)
    for lang, L in allL.items():
        out_dir = ROOT if lang == 'ko' else os.path.join(ROOT, lang)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(page(L))
        print('wrote', os.path.join(out_dir, 'index.html'), os.path.getsize(os.path.join(out_dir, 'index.html')))
    with open(os.path.join(ROOT, 'app.js'), 'w', encoding='utf-8') as f:
        f.write(APP_JS)
    # content.js: chapters per language for external tools/consistency checks
    lines = ['/* chapter spine (mirrors the rendered #chapterList) */', 'window.VIDEO_ID = "%s";' % VIDEO,
             'window.CHAPTERS = {']
    for lang in ('ko', 'en', 'zh', 'ja'):
        items = ', '.join('["%s", %s]' % (t, '"' + d[lang].replace('"', '\\"') + '"') for t, d in CHAPTERS)
        lines.append('  %s: [%s],' % (lang, items))
    lines.append('};')
    with open(os.path.join(ROOT, 'content.js'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
