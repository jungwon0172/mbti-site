MBTI 책장 만들기
1. python3 build/build.py   → 저장소 맨 위에 HTML, sitemap, rss, llms 파일을 만듭니다. (파이썬 3.12 이상)
2. node build/og.js         → 공유 이미지를 다시 만듭니다. 제목이 바뀌었거나 페이지를 추가했을 때만. (playwright 필요)
HTML을 직접 고치면 다음에 만들 때 사라집니다. 아래 파일을 고치세요.

content/books1~4.txt  책 320권: 제목|저자|분야|쪽수|난이도 1~3|분위기|설명|알아 둘 점
content/types.txt     유형별 글, 첫 책, 반대 책, 한 달 계획, FAQ
content/detail.txt    대표 책 50권 상세
content/guides.txt, guides_more.txt  읽을거리
content/moods.txt, pairs.txt, moved.txt  상황별 추천, 유형 구분, 자리 옮긴 책
content/notes.txt     직접 읽은 감상: 제목|감상  → '운영자의 한 줄'로 표시됩니다.
content/base.json     기존 사이트 제목(바꾸지 않기), 별칭, 한 줄 추천 이유
style.css / app.js    모양 / 기능      pages.py  각 화면
날짜는 build.py의 MOD, MODK를 고칩니다. build 폴더는 배포되지 않습니다(.vercelignore).
