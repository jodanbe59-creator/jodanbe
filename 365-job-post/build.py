# 실행: python build.py  → output/ 폴더에 PNG·PDF·AI 각 2종 생성
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE=Path(__file__).resolve().parent
ff=lambda x='':''.join(f'@font-face{{font-family:KR;font-weight:{w};src:url(assets/NotoSansKR-{n}{x}.woff2)}}' for w,n in((300,'Light'),(400,'Regular'),(500,'Medium'),(700,'Bold')))
fonts=ff()  # PNG용
fonts_tt=ff('-TT')  # AI·PDF용: 같은 글꼴을 TrueType 윤곽선으로 바꾼 것(일러스트에서 글자가 편집 가능한 형식으로 들어감)
ph=lambda s:f'<i>{s}</i>'
ul=lambda *a:'<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
def tb(rows):return '<table>'+''.join(f'<tr style="height:{h}px"><th>{a}</th><td>{b}</td></tr>' for a,b,h in rows)+'</table>'
def sec(n,l,h,body,cls='',t=None):
    return f'<section class="{cls}" style="height:{h}px"><b class=lab>{n} {l}</b>'+(f'<h2><s></s>{t}</h2>' if t else '')+body+'</section>'
import os
V=os.environ.get('HERO','A')  # 임시: A=남색 배경, B=흰 배경 (고른 뒤 하나만 남김)
logo_w=(HERE/'assets/logo_white.svg').read_text()  # 흰색 벡터 로고(tools/make_logo_svg.py로 만듦)
logo_n=logo_w.replace('fill="#fff"','fill="#1e3a73"').replace('fill-opacity=".75"','fill-opacity=".55"')  # 같은 로고의 남색 버전
# 메인비주얼 = 병원 소개(로고·소개 문구) + 공고 제목
hero=f'''{logo_w if V=='A' else logo_n}<p class=hi>365 서울대한정형외과에서 환자 중심의 진료를 함께 만들어 갈<br>역량 있는 수술실 PA 선생님을 모집합니다.</p><hr><span class=bd>3월 중 개원 예정</span><h1>수술실 PA (간호조무사)<br>정규직 모집</h1><p class=h3>~ 채용 시 마감</p>'''
body=sec('①','메인 비주얼 · 병원 소개 (Hero · Intro)',840,hero,'hero '+V)
body+=sec('②','모집부문 (Position)',644,tb([('근무처','365 서울대한정형외과 (3월 중 개원 예정)<small>문산읍 문산리 10-61<br>※ '+ph('가까운 역 입력')+'</small>',132),('모집직종','수술실 PA (간호조무사) <em>00명</em><small>※ 정규직 채용, 수습기간 3개월</small>',108),('지원자격',ul('간호조무사 자격 소지자','관련 경력 1년 이상','대학(2, 3년제) 졸업'),132),('우대사항',ul('병원 인근 거주자','로컬(의원급) 근무 경험자'),106)]),t='모집부문')
body+=sec('③','근무조건 (Conditions)',546,tb([('고용형태','정규직 (수습기간 3개월)',80),('연봉','<em>3,800 ~ 4,300만원</em> (협의)',80),('근무시간',ul('주 5일 09:00 ~ 18:00','토요일 09:00 ~ 13:00'),108),('담당업무',ul('수술 보조(세팅) 및 드레싱, 스프린트','수술 일정이 없는 시간대 외래 처치실 업무 지원'),108)]),t='근무조건')
body+=sec('④','복리후생 (Benefits)',434,tb([('보험 · 연금','4대보험, 퇴직연금제도 운영',78),('휴가','연차, 경조휴가<small>※ 연(월)차는 근로기준법에 의거하여 운영</small>',108),('지원','의료비 지원(본인, 가족), 명절선물',78)]),t='복리후생')
body+=sec('⑤','전형절차 (Process)',324,'<div class=st>'+''.join(f'<div><small>STEP {i}</small>{x}</div>' for i,x in enumerate(['서류심사','면접','최종합격'],1))+'</div><p class=nt>※ 전형 일정은 병원 사정에 따라 변경될 수 있습니다.</p>',t='전형절차')
body+=sec('⑥','지원방법 · 문의 (Apply · Contact)',412,tb([('접수기간',ph('채용 시 마감'),80),('접수방법',ph('이력서 · 자기소개서 제출 방법 입력'),80),('문의','02-6081-6944',80)]),t='지원방법')
body+=sec('⑦','푸터 (Footer)',300,'<p>함께 성장할 선생님을 기다립니다</p><img src=assets/logo2.png>','foot')
css='''*{margin:0;padding:0;box-sizing:border-box}body{width:850px;font:400 17px/28px KR;color:#222;background:#fff;word-break:keep-all}
section{position:relative;padding:62px 50px 0;overflow:hidden}
.lab{position:absolute;left:8px;top:8px;z-index:5;background:#f59e0b;color:#fff;font-size:15px;line-height:29px;padding:0 10px;border-radius:4px}
.L section:after{content:"";position:absolute;inset:0;border:2px dashed #f59e0b;z-index:4}.N .lab{display:none}
h2{font-size:26px;line-height:36px;font-weight:500;display:flex;align-items:center;gap:13px;margin-bottom:18px;color:#1a1a1a}
h2 s{width:10px;height:24px;background:linear-gradient(#c62a32 0 10px,transparent 10px 14px,#4a8bd0 14px)}
table{width:750px;border-collapse:collapse;border-top:2px solid #333}tr{border-bottom:1px solid #dfe2e6}
th{width:170px;background:#f5f7f9;font-weight:700;font-size:16px}td{padding-left:22px}
small{display:block;font-size:14px;line-height:24px;color:#777;margin-top:4px}em{font-style:normal;font-weight:700;color:#1e3a73}i{font-style:normal;color:#9aa1ab}
ul{list-style:none}li{padding-left:14px;position:relative}li:before{content:"·";position:absolute;left:3px}
.hero{text-align:center;padding:150px 50px 0}.hero svg{display:block;width:470px;height:145px;margin:0 auto}.hero p,.hero h1,.hero svg,.hero hr,.hero span{position:relative}.hi{margin-top:24px;font-size:18px;line-height:31px}.hero hr{width:40px;margin:40px auto 0;border:0;border-top:2px solid}.bd{display:inline-block;margin-top:40px;font-size:16px;font-weight:500;line-height:30px;padding:0 14px;border:1px solid;border-radius:3px}.A{background:linear-gradient(180deg,rgba(30,58,115,.35),rgba(30,58,115,.1) 70%,rgba(74,139,208,.12)),url(assets/bg_tall.png);color:#fff}.A .hi{color:#ffffffd9}.A hr{border-color:#ffffff80}.A .bd{border-color:#ffffffb0}.B{background:linear-gradient(#fff,#eef3f9);color:#1e3a73}.B .hi{color:#444}.B hr{border-color:#c62a32}.B .bd{border-color:#1e3a7380}.B .h3{color:#555}
.hero p,.hero h1,.hero div{position:relative}
h1{font-weight:700;font-size:52px;line-height:66px;margin-top:20px;letter-spacing:-1px}.h3{font-size:22px;margin-top:32px}
.intro,.foot{text-align:center}.intro{padding-top:70px}.intro p{margin-top:18px;color:#444;font-size:16.5px;line-height:29px}img{mix-blend-mode:multiply;display:block;margin:0 auto}
.foot{background:linear-gradient(#f3f6fa,#e4ebf5);padding-top:74px}.foot p{font-size:22px;font-weight:500;color:#1e3a73;margin-bottom:22px}
.st{display:flex;gap:14px}.st div{flex:1;height:110px;border:1px solid #d9dee5;background:#f5f7f9;text-align:center;font-weight:700;font-size:19px;color:#1e3a73;padding-top:26px}.st small{font-weight:400;font-size:13px;margin:0}.nt{font-size:14px;color:#777;margin-top:12px}'''
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport=dict(width=850,height=3500))
    for c,n in(('L','섹션명표시'),('N','섹션명없음')):
        (HERE/'preview.html').write_text(f'<!DOCTYPE html><meta charset=utf-8><style>{fonts}{css}</style><body class={c}>{body}',encoding='utf-8');pg.goto((HERE/'preview.html').as_uri())
        pg.evaluate('document.fonts.ready.then(()=>1)')
        print(pg.evaluate('''[document.documentElement.scrollHeight,...[...document.querySelectorAll('section')].map(s=>[s.offsetHeight,Math.round(s.getBoundingClientRect().bottom-s.lastElementChild.getBoundingClientRect().bottom)])]'''))
        pg.screenshot(path=HERE/'output'/f'365서울대한정형외과_채용공고_시안12{V}_{n}.png',clip=dict(x=0,y=0,width=850,height=3500))
        # 일러스트용: 벡터 PDF를 만들어 .ai로도 저장(1px=1pt, 아트보드 850×3500)
        (HERE/'preview.html').write_text(f'<!DOCTYPE html><meta charset=utf-8><style>{fonts_tt}{css}</style><body class={c}>{body}',encoding='utf-8');pg.goto((HERE/'preview.html').as_uri())
        pg.evaluate('document.fonts.ready.then(()=>1)');pg.emulate_media(media='screen')
        pdf=pg.pdf(width=f'{850/72}in',height=f'{3500/72}in',scale=4/3,print_background=True,margin=dict(top='0',right='0',bottom='0',left='0'))
        out=HERE/'output'/f'365서울대한정형외과_채용공고_시안12{V}_{n}';out.with_suffix('.pdf').write_bytes(pdf);out.with_suffix('.ai').write_bytes(pdf)
