#!/usr/bin/env python3
"""MBTI 책장 생성기: python3 build/build.py  (저장소 맨 위에 HTML을 만듭니다)"""
import re,json,hashlib,html
from pathlib import Path
R=Path(__file__).resolve().parent; C=R/'content'; OUT=R.parent
B='https://mbti-site-livid.vercel.app'; PUB='ca-pub-2557338953436433'; NAVER='4ad273f7e8e438ca717d632fcf54848b5c013916'
MOD='2026-12-25'; MODK='2026년 12월 25일'; MAIL='yjw2172@naver.com'
e=html.escape; base=json.loads((C/'base.json').read_text()); T=base['titles']
ORDER='INTJ INTP ENTJ ENTP INFJ INFP ENFJ ENFP ISTJ ISFJ ESTJ ESFJ ISTP ISFP ESTP ESFP'.split()
GR={'NT':('분석형(NT)','논리와 가능성을 중시하는 계열입니다. 개념·전략·과학을 다루는 논픽션과 사유형 책이 많이 섞여 있습니다.'),'NF':('이상형(NF)','의미와 사람, 감정에 관심이 큰 계열입니다. 문학과 에세이, 성장 서사 중심의 책이 많습니다.'),'SJ':('안정형(SJ)','책임과 현실감을 중시하는 계열입니다. 실용서와 고전, 공동체를 다룬 이야기가 많습니다.'),'SP':('탐험형(SP)','경험과 감각, 행동을 중시하는 계열입니다. 모험·추리·감각적인 문학이 많이 섞여 있습니다.')}
def grp(t): return t[1:3] if t[1]=='N' else 'S'+t[3]
LV=['','입문','중급','도전']; LD=['','문장이 쉽거나 이야기가 빨라 바로 시작하기 좋은 책','시간을 조금 들이면 충분히 읽을 수 있는 책','길거나 어려워서 준비하고 읽으면 좋은 책']; RATE=[0,1.2,1.6,2.2]
ICON={'INTJ':'M12 3v18M5 21h14M7 8l5-5 5 5M8 13h8','INTP':'M12 12h.01M4 12c0-3 16-3 16 0s-16 3-16 0M8 5c2.600-1.500 10.600 12.500 8 14S5.400 6.500 8 5M16 5c-2.600-1.500-10.600 12.500-8 14S18.600 6.500 16 5','ENTJ':'M6 21V4M6 5h12l-3 4 3 4H6','ENTP':'M9 18h6M10 21h4M12 3a6 6 0 0 0-3.500 10.900V16h7v-2.100A6 6 0 0 0 12 3','INFJ':'M19 14.500A8 8 0 1 1 10 4.500a6.500 6.500 0 0 0 9 10M17 4v4M15 6h4','INFP':'M20 4C11 4 6 9 6 17l-2 3M6 17c7 1 13-4 14-13M9 13l5-3','ENFJ':'M12 8a4 4 0 1 1 0 8 4 4 0 0 1 0-8M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2','ENFP':'M12 3a6 6 0 0 1 6 6.500c0 4-6 7.500-6 7.500s-6-3.500-6-7.500A6 6 0 0 1 12 3M12 17c-2 2 2 3 0 5','ISTJ':'M12 4a8 8 0 1 1 0 16 8 8 0 0 1 0-16M12 8v4l3 2','ISFJ':'M4 11l8-7 8 7M6 10v10h12V10M10 20v-6h4v6','ESTJ':'M4 9l8-5 8 5zM6 9v9M10 9v9M14 9v9M18 9v9M4 20h16','ESFJ':'M5 9h11v5a5 5 0 0 1-11 0zM16 10h2a2 2 0 0 1 0 5h-2M8 3v3M12 3v3M4 21h14','ISTP':'M14 7a4 4 0 0 1 5-4l-2 3 1 2 3-1a4 4 0 0 1-6 4l-8 9-3-3 9-8a4 4 0 0 1 1-2','ISFP':'M12 3a9 9 0 1 0 0 18c2 0 2-1.500 1.500-2.500-.700-1.500 0-2.500 1.500-2.500h3c2 0 3-2 3-4 0-5-4-9-9-9M7.500 12h.01M9.500 7.500h.01M14.500 7.500h.01','ESTP':'M12 3a9 9 0 1 1 0 18 9 9 0 0 1 0-18M15.500 8.500l-2 5-5 2 2-5z','ESFP':'M12 3l2.700 5.700 6.300.900-4.600 4.400 1.100 6.200L12 17.200 6.500 20.200l1.100-6.200L3 9.600l6.300-.900z'}
def ico(t): return f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="{ICON[t]}"/></svg>'
def jo(w,a,b):
    k=[c for c in w if '가'<=c<='힣' or c.isdigit()]; c=k[-1] if k else '가'
    f=(ord(c)-0xAC00)%28 if '가'<=c<='힣' else int(c in '013678'); return a if f else b
# ---------- 자료 읽기 ----------
BOOKS=[]; BY={}
for i in (1,2,3,4):
    t=None
    for l in (C/f'books{i}.txt').read_text().splitlines():
        if not l.strip(): continue
        if l[0]=='@': t=l[1:].strip(); continue
        n,a,g,p,lv,m,d,w=l.split('|'); b=dict(t=n,a=a,y=t,g=g,p=int(p),l=int(lv),m={'생각을 여는':'생각을 여는'}.get(m,m),d=d,w=w,r=base['tag'][n],id=hashlib.sha1(n.encode()).hexdigest()[:8],s='')
        assert n not in BY,n; BOOKS.append(b); BY[n]=b
assert len(BOOKS)==320 and len({b['id'] for b in BOOKS})==320
for b in BOOKS: b['h']=max(1,round(b['p']*RATE[b['l']]/60))
DET={}
for ch in re.split(r'(?m)^@',(C/'detail.txt').read_text())[1:]:
    L=ch.strip().split('\n'); s,n=L[0].split('|'); d=dict(core=[x[2:] for x in L if x.startswith('- ')],how=next(x[2:] for x in L if x.startswith('> ')),q=next(x[2:] for x in L if x.startswith('? ')))
    d['sim']=[tuple(x.strip().rsplit(':',1)) for x in next(x[2:] for x in L if x.startswith('= ')).split(' / ')]
    for a,_ in d['sim']: assert a in BY,a
    BY[n]['s']=s; DET[n]=d
assert len(DET)==50,len(DET)
TY={}
for ch in re.split(r'(?m)^@',(C/'types.txt').read_text())[1:]:
    L=ch.strip().split('\n'); d={'q':[]}
    for x in L[1:]:
        k,v=x.split(': ',1)
        if k=='q': d['q'].append(v.split(' / ',1))
        else: d[k]=v
    f,fr=d['first'].split(' / ',1); d['first']=(BY[f],fr); assert BY[f]['y']==L[0],(L[0],f)
    d['opp']=[(BY[x.split('=')[0].strip()],x.split('=')[1].strip()) for x in d['opposite'].split(' / ')]
    for b,_ in d['opp']: assert b['y']!=L[0],(L[0],b['t'])
    d['plan']=[(BY[x.split('*')[0].strip()],int(x.split('*')[1])) for x in d['plan'].split(' / ')]; assert sum(w for _,w in d['plan'])==4
    for b,_ in d['plan']: assert b['y']==L[0],b['t']
    TY[L[0]]=d
PAIRS=[l.split('|') for l in (C/'pairs.txt').read_text().splitlines() if l]
MOODS=[]
for l in (C/'moods.txt').read_text().splitlines():
    if l: x=l.split('|'); MOODS.append((x[0],x[1],x[2],[(BY[y.split(':',1)[0]],y.split(':',1)[1]) for y in x[3:]]))
NOTES=dict(l.split('|',1) for l in (C/'notes.txt').read_text().splitlines() if '|' in l and not l.startswith('#'))
for n in NOTES: assert n in BY,n
POSTS=[]
for ch in re.split(r'(?m)^@@',(C/'guides.txt').read_text())[1:]:
    h,body=ch.split('\n',1); x=h.split('|'); POSTS.append(dict(slug=x[0],cat=x[1],title=x[2],desc=x[3],type=x[4] if len(x)>4 else '',body=body.strip(),url=f'/read/{x[0]}.html'))
MORE=dict(x.split('\n',1) for x in re.split(r'(?m)^@@',(C/'guides_more.txt').read_text())[1:])
assert set(MORE)=={p['slug'] for p in POSTS}
for p in POSTS:
    # 추가 내용은 마지막 소제목 앞에 넣음
    h,sep,tail=p['body'].rpartition('\n## '); p['body']=h+'\n\n'+MORE[p['slug']].strip()+'\n'+sep+tail
def url(b): return f"/book/{b['s']}.html" if b['s'] else f"/mbti/{b['y'].lower()}.html#b-{b['id']}"
def lk(b): return f'<a href="{url(b)}">『{e(b["t"])}』</a>'
def reps(t): return [b for b in BOOKS if b['y']==t and b['s']][:3]
# ---------- 공통 틀 ----------
V=hashlib.sha1((R/'style.css').read_bytes()+(R/'app.js').read_bytes()+''.join(b['t']+b['y']+b['s'] for b in BOOKS).encode()).hexdigest()[:8]
NAV=[('/index.html#types','유형별 책장'),('/books.html','전체 책'),('/moods.html','상황별'),('/read/index.html','읽을거리'),('/match.html','궁합 추천'),('/shelf.html','내 서랍')]
ORG={"@type":"Organization","name":"MBTI 책장","url":B+"/"}
urls=[]; OG={}
def page(path,title,desc,body,active='',ads=False,index=True,ld=None,og='website',ogt=None):
    u=B+('/' if path=='index.html' else '/'+path)
    if index: urls.append(u)
    key='404' if path=='404.html' else path[:-5].replace('/','-'); OG[key]=ogt or ('MBTI 책장',title.split(' | ')[0].split(' — MBTI')[0],'')
    img=f'{B}/assets/og/{key}.jpg'
    ad=f'<script>(window.adsbygoogle=window.adsbygoogle||[]).requestNonPersonalizedAds=(function(){{try{{return localStorage.getItem("mbti.consent")==="1"?0:1}}catch(e){{return 1}}}})();</script>\n<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={PUB}" crossorigin="anonymous"></script>\n' if ads else ''
    ldj=f'<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":ld},ensure_ascii=False)}</script>\n' if ld else ''
    nav=''.join(f'<a href="{h}"{" aria-current=\"page\"" if h==active else ""}>{l}</a>' for h,l in NAV)
    doc=f'''<!DOCTYPE html>
<html lang="ko" data-theme="dark" data-v="{V}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{'index,follow,max-snippet:-1,max-image-preview:large' if index else 'noindex,follow'}">
<link rel="canonical" href="{u}">
<meta property="og:site_name" content="MBTI 책장"><meta property="og:locale" content="ko_KR"><meta property="og:type" content="{og}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{u}">
<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(title)}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0e1829">
<meta name="naver-site-verification" content="{NAVER}" />
<script>(function(d){{try{{var t=localStorage.getItem('mbti.theme');d.theme=t==='light'||t==='dark'?t:'dark';if(localStorage.getItem('mbti.big')==='1')d.big='1'}}catch(e){{}}}})(document.documentElement.dataset);</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@700&family=Noto+Sans+KR:wght@400;500&family=IBM+Plex+Mono:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={V}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="MBTI 책장 업데이트" href="{B}/rss.xml">
{ad}{ldj}</head>
<body>
<a class="skip" href="#main">본문으로 바로가기</a>
<header class="site-header"><div class="wrap"><a class="brand" href="/index.html"><span class="brand-mark">MBTI</span> MBTI 책장</a><nav class="site-nav" aria-label="사이트 메뉴">{nav}</nav><div class="tools"><button type="button" data-act="big">큰 글씨</button><button type="button" data-act="theme">밝게</button></div></div></header>
<main id="main">
{body}
</main>
<footer class="site-footer"><div class="wrap"><nav class="footer-links" aria-label="안내"><a href="/start.html">처음 오셨나요?</a><a href="/types.html">유형 구분</a><a href="/quiz.html">간단 고르기</a><a href="/short.html">얇은 책</a><a href="/about.html">소개</a><a href="/criteria.html">선정 기준과 변경 기록</a><a href="/contact.html">문의</a><a href="/privacy.html">개인정보처리방침</a><a href="/terms.html">이용약관</a><button class="linkbtn" type="button" data-act="consent">광고 쿠키 설정</button></nav>
<p>MBTI, Myers-Briggs Type Indicator는 Myers &amp; Briggs Foundation, Inc.의 미국 및 그 밖의 나라에서의 상표 또는 등록상표입니다. 이 사이트는 재단이나 검사 회사와 관계없는 개인 운영 사이트이며, 정식 검사를 제공하지 않습니다.</p><p>&copy; 2026 MBTI 책장. 최종 업데이트 {MOD}</p></div></footer>
<script src="/assets/app.js?v={V}" defer></script>
</body>
</html>
'''
    p=OUT/path; p.parent.mkdir(exist_ok=True); p.write_text(doc)
def bc(*x): return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":B+u} for i,(n,u) in enumerate((('MBTI 책장','/'),)+x)]}
def crumb(*x): return '<nav class="breadcrumb" aria-label="경로"><a href="/index.html">MBTI 책장</a> / '+' / '.join(f'<a href="{u}">{e(n)}</a>' if u else f'<span>{e(n)}</span>' for n,u in x)+'</nav>'
def inline(s):
    s=e(s,quote=False); return re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)',lambda m:f'<a href="{m[2]}"'+(' rel="noopener" target="_blank"' if m[2].startswith('http') else '')+f'>{m[1]}</a>',s)
def md(t):
    # 목록에 있는 책 제목은 자동으로 연결
    t=re.sub(r'(?<!\[)『([^』]+)』',lambda m:f'[『{m[1]}』]({url(BY[m[1]])})' if m[1] in BY else m[0],t)
    out=[]
    for bl in re.split(r'\n\s*\n',t.strip()):
        L=bl.strip().split('\n')
        if L[0].startswith('## '): out.append(f'<h2>{inline(L[0][3:])}</h2>'); L=L[1:]
        while L:
            if L[0].startswith('- '):
                k=[x for x in L if x.startswith('- ')]; out.append('<ul>'+''.join(f'<li>{inline(x[2:])}</li>' for x in k)+'</ul>'); L=L[len(k):]
            elif re.match(r'\d+\. ',L[0]): out.append('<ol>'+''.join('<li>'+inline(re.sub(r'^\d+\. ','',x))+'</li>' for x in L)+'</ol>'); L=[]
            elif L[0][0]=='|':
                r=[[c.strip() for c in x.strip('|').split('|')] for x in L]; out.append('<div class="table-scroll"><table><thead><tr>'+''.join(f'<th scope="col">{inline(c)}</th>' for c in r[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{inline(c)}</td>' for c in x)+'</tr>' for x in r[1:])+'</tbody></table></div>'); L=[]
            else: out.append(f'<p>{inline(L[0])}</p>'); L=L[1:]
    return '\n'.join(out)
from urllib.parse import quote
def acts(b,detail=True):
    q=quote(b['t']+' '+b['a'].split('·')[0]); qt=quote(b['t'])
    return f'<div class="acts"><button type="button" data-save="{b["id"]}" aria-pressed="false">담기</button><button type="button" data-read="{b["id"]}" aria-pressed="false">읽었어요</button>'+(f'<a href="{url(b)}">자세히</a>' if detail and b['s'] else '')+f'<details><summary>책 찾기</summary><div><a rel="noopener nofollow" target="_blank" href="https://www.nl.go.kr/NL/contents/search.do?pageNum=1&amp;pageSize=30&amp;srchTarget=total&amp;kwd={qt}">국립중앙도서관</a><a rel="noopener nofollow" target="_blank" href="https://search.kyobobook.co.kr/search?keyword={q}">교보문고</a><a rel="noopener nofollow" target="_blank" href="https://www.aladin.co.kr/search/wsearchresult.aspx?SearchWord={q}">알라딘</a><a rel="noopener nofollow" target="_blank" href="https://www.yes24.com/Product/Search?query={q}">예스24</a></div></details></div>'
def tags(b): return f'<ul class="tags"><li>{b["g"]}</li><li>약 {b["p"]:,}쪽</li><li>약 {b["h"]}시간</li><li>{LV[b["l"]]}</li><li>{b["m"]} 분위기</li></ul>'
def note(b): return f'<p><b>운영자의 한 줄.</b> {e(NOTES[b["t"]])}</p>' if b['t'] in NOTES else ''
def bookli(b): 
    n=f'<a href="{url(b)}">{e(b["t"])}</a>' if b['s'] else e(b['t'])
    return f'<li id="b-{b["id"]}" data-book="{b["id"]}"><h4 class="b-title">{n}</h4><span class="b-auth">{e(b["a"])}</span>{tags(b)}<p>{e(b["d"])}</p><p class="warn"><b>알아 두세요</b> {e(b["w"])}</p>{note(b)}{acts(b)}</li>'
PAL={'소설':'#7b3f3a','고전':'#3d4f7c','에세이':'#7a5c2e','시':'#8a4b6b','인문':'#4f5d3a','철학':'#4a3f6b','심리':'#2f6b62','과학':'#275d7d','사회':'#5b4a3a','역사':'#6b4a1f','경제':'#2f5d3f','경영':'#37474f','자기계발':'#96501c','판타지·SF':'#54407f','추리':'#3b3b3b'}
def spine(b):
    w=min(54,max(26,22+b['p']//40)); h=150+int(b['id'][:2],16)%50
    return f'<a class="spine" data-id="{b["id"]}" href="#b-{b["id"]}" style="background:{PAL[b["g"]]};width:{w}px;height:{h}px" title="{e(b["t"])}">{e(b["t"])}</a>'
def plist(ps): return '<ul class="cards">'+''.join(f'<li><a href="{p["url"]}"><b>{e(p["title"])}</b><span>{e(p["desc"])}</span></a></li>' for p in ps)+'</ul>'
exec(compile((R/'pages.py').read_text(),'pages.py','exec'))
# ---------- 부속 파일 ----------
A=OUT/'assets'; (A/'style.css').write_text((R/'style.css').read_text()); (A/'app.js').write_text((R/'app.js').read_text())
(A/'books.json').write_text(json.dumps([[b['id'],b['t'],b['a'],b['y'],b['g'],b['p'],b['l'],b['m'],b['r'],b['s']] for b in BOOKS],ensure_ascii=False,separators=(',',':')))
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc><lastmod>{MOD}</lastmod></url>\n' for u in urls)+'</urlset>\n')
items=[(p['title'],p['url'],p['desc']) for p in POSTS]+[(T[f'mbti/{t.lower()}.html'].split(' | ')[0],f'/mbti/{t.lower()}.html',f'{t}의 독서 습관과 추천 책 20권, 한 달 독서 계획') for t in ORDER]
(OUT/'rss.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0">\n<channel>\n<title>MBTI 책장</title>\n<link>'+B+'/</link>\n<description>MBTI 16가지 유형별 책 추천과 독서 글</description>\n<language>ko-KR</language>\n<lastBuildDate>Fri, 25 Dec 2026 22:00:00 +0900</lastBuildDate>\n'+''.join(f'<item><title>{e(a)}</title><link>{B}{u}</link><guid>{B}{u}</guid><pubDate>Fri, 25 Dec 2026 22:00:00 +0900</pubDate><description>{e(d)}</description></item>\n' for a,u,d in items)+'</channel>\n</rss>\n')
(OUT/'llms.txt').write_text('# MBTI 책장\n\n> MBTI 16가지 유형별로 어울리는 책을 20권씩, 줄거리·추천 이유·주의할 점과 함께 정리한 한국어 도서 추천 사이트. 총 320권이며 한 책은 한 유형에만 배정. 추천은 독서 취향 참고 자료이고 심리 진단이나 정식 MBTI 검사가 아님.\n\n## 유형별 추천 도서\n'+''.join(f'- [{base["nick"][t]}]({B}/mbti/{t.lower()}.html): 대표 도서 '+', '.join(f'『{b["t"]}』' for b in reps(t))+'\n' for t in ORDER)+'\n## 읽을거리\n'+''.join(f'- [{p["title"]}]({B}{p["url"]}): {p["desc"]}\n' for p in POSTS)+f'\n## 도구와 안내\n- [전체 책 찾기]({B}/books.html)\n- [상황별 추천]({B}/moods.html)\n- [유형 구분 안내]({B}/types.html)\n- [선정 기준과 변경 기록]({B}/criteria.html)\n- [전체 목록]({B}/llms-full.txt)\n')
(OUT/'llms-full.txt').write_text(f'# MBTI 책장 — 전체 목록 (최종 업데이트 {MOD})\n\n쪽수는 판본마다 다른 어림값입니다.\n'+''.join(f'\n## {base["nick"][t]}\n{base["trait"][t]}\n\nURL: {B}/mbti/{t.lower()}.html\n\n'+''.join(f'{i}. 『{b["t"]}』 — {b["a"]} ({b["g"]}, 약 {b["p"]}쪽, {LV[b["l"]]}): {b["d"]}\n' for i,b in enumerate([b for b in BOOKS if b['y']==t],1)) for t in ORDER))
(R/'og.json').write_text(json.dumps(OG,ensure_ascii=False))
print(len(urls),'urls',len(POSTS),'posts',V)
