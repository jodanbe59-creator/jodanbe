# 실행: python build.py  → output/ 폴더에 PNG(RGB, 화면용)·PDF·AI(CMYK, 글자 외곽선) 각 2종 생성
# 필요: pip install playwright, 고스트스크립트(apt-get install ghostscript)
from pathlib import Path
import subprocess,shutil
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
logo_w=(HERE/'assets/logo_white.svg').read_text()  # 흰색 벡터 로고(tools/make_logo_svg.py로 만듦)
logo_n=logo_w.replace('fill="#fff"','fill="#1e3a73"').replace('fill-opacity=".75"','fill-opacity=".55"')  # 같은 로고의 남색 버전
# 메인비주얼(시안20): 흑백 수술실 사진(레퍼런스 hero_surgeon_ref.png) + 아래에서 올라오는 주황 그라데이션 빛 + 흰색 로고(왼쪽 위) + 왼쪽 아래 큰 제목·꺾쇠
# 배경 assets/hero_surgeon_bg.png는 tools/make_hero_surgeon.py로 만든다. 시안18 배경(루버 건물)은 tools/make_hero_facade.py
import re as _re
logo_aw=_re.sub(r' width="\d+" height="\d+"','',(HERE/'output/svg/365_logo_horizontal_allwhite.svg').read_text())  # 전부 흰색 가로형 로고
hero=f'''<div class=hl>{logo_aw}</div><div class=ht><i class=c1></i><h1>정형외과<br>신규 간호사 채용</h1><i class=c2></i></div>
<p class=hi>3월 중 개원 예정 · 문의 02-6081-6944</p>'''
body=sec('①','메인 비주얼 (Hero)',840,hero,'hero')
# ── 시안22: 메인비주얼(시안20) 아래는 흰 배경 + 주황 포인트(시안21은 어두운 배경이었음) + 주황 선 아이콘(assets/icons_dark, tools/make_icons_dark.py)
ik=lambda n:(HERE/f'assets/icons_dark/{n}.svg').read_text()
logo_c=_re.sub(r' width="\d+" height="\d+"','',(HERE/'output/svg/365_logo_horizontal_color.svg').read_text())  # 공식 로고(컬러)
def hd(en,ko):return f'<h2><s></s>{ko}<span class=ey>{en}</span></h2>'
def card(icon,t,d,cls='cd'):return f'<div class="{cls}"><span class=ic>{ik(icon)}</span><div><b>{t}</b><p>{d}</p></div></div>'
chk=lambda *a:'<ul class=ck>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
# ② 병원 소개
intro=f'''<div class=lg>{logo_c}</div>{hd('ABOUT US','병원 소개')}
<h3>3월, 문산에서 새롭게 문을 엽니다</h3>
<p class=ld>365 서울대한정형외과는 문산읍 문산리에 3월 중 개원을 앞둔 정형외과입니다.<br>
개원을 준비하는 지금, 수술실의 기준과 흐름을 처음부터 함께 만들어 갈 선생님을 찾습니다.<br>
서로의 경험을 존중하며 손발을 맞춰 가는 팀, 오래 함께 일하고 싶은 병원을 만들어 가겠습니다.</p>
<div class=g3>{card('calendar','개원 예정','3월 중 개원')}{card('pin','병원 위치','문산읍 문산리 10-61')}{card('phone','채용 문의','02-6081-6944')}</div>'''
body+=sec('②','병원 소개 (Intro)',520,intro,'intro')
# ③ 모집부문
pos=f'''{hd('POSITION','모집부문')}
<div class=pc><div class=pt><b>수술실 PA <small>(간호조무사)</small></b><span class=tg>정규직</span><span class=tg>수습 3개월</span><span class=nm>모집인원 <i>00명</i></span></div>
<p class=ld>정형외과 수술실에서 수술 준비부터 수술 후 처치까지, 수술 과정 전반을 함께할 선생님을 모십니다.</p>
<div class=g2><div><h4>지원자격</h4>{chk('간호조무사 자격 소지자','관련 경력 1년 이상','대학(2, 3년제) 졸업')}</div><div><h4>우대사항</h4>{chk('병원 인근 거주자','로컬(의원급) 근무 경험자')}<p class=nt>※ 가까운 역 : <i>가까운 역 입력</i></p></div></div></div>'''
body+=sec('③','모집부문 (Position)',400,pos)
# ④ 담당업무
duty=f'''{hd('ROLE','담당업무')}<p class=ld>수술 일정에 맞춰 수술실 업무를 중심으로, 일정이 없는 시간에는 외래 처치실 업무를 함께합니다.</p>
<div class=g4>{card('tray','수술 보조 · 세팅','수술 전 기구와 물품을 준비하고 수술 중 필요한 보조를 맡습니다.','cd v')}{card('bandage','드레싱','수술 부위와 상처를 소독하고 드레싱을 담당합니다.','cd v')}{card('splint','스프린트','골절·수술 부위 고정을 위한 스프린트(부목) 처치를 돕습니다.','cd v')}{card('stetho','외래 처치실 지원','수술 일정이 없는 시간에는 외래 처치실 업무를 지원합니다.','cd v')}</div>'''
body+=sec('④','담당업무 (Role)',370,duty)
# ⑤ 근무조건
cond=f'''{hd('CONDITIONS','근무조건')}
<div class=g3>{card('contract','고용형태','정규직<br>(수습기간 3개월)')}{card('won','연봉','<em>3,800 ~ 4,300만원</em><br>(협의)')}{card('clock','근무시간','주 5일 09:00 ~ 18:00<br>토요일 09:00 ~ 13:00')}</div>
<p class=nt>※ 토요일 근무 방식 : <i>격주 여부 등 입력</i> · 연봉은 경력에 따라 협의합니다.</p>'''
body+=sec('⑤','근무조건 (Conditions)',270,cond)
# ⑥ 복리후생
ben=f'''{hd('BENEFITS','복리후생')}<div class=g3>{card('shield','4대보험','국민연금 · 건강 · 고용 · 산재보험 가입')}{card('coins','퇴직연금','퇴직연금제도 운영')}{card('umbrella','연차','근로기준법에 의거하여 운영')}{card('mail','경조휴가','경조사 시 휴가 지원')}{card('heart','의료비 지원','본인 및 가족 의료비 지원')}{card('gift','명절선물','명절 선물 지급')}</div>'''
body+=sec('⑥','복리후생 (Benefits)',340,ben)
# ⑦ 전형절차
arr='<svg class=ar viewBox="0 0 20 32"><path d="M5 4L15 16L5 28" fill="none" stroke="#c9bdb1" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
proc=f'''{hd('PROCESS','전형절차')}<div class=st>'''+arr.join(f'<div><span class=ic>{ik(i)}</span><small>STEP {n}</small><b>{t}</b><p>{d}</p></div>' for n,(i,t,d) in enumerate([('doc','서류심사','제출 서류를 검토합니다'),('talk','면접','면접을 진행합니다'),('medal','최종합격','합격 후 입사 일정을 안내합니다')],1))+'''</div><p class=nt>※ 전형 일정은 병원 사정에 따라 변경될 수 있습니다.</p>'''
body+=sec('⑦','전형절차 (Process)',330,proc)
# ⑧ 지원방법
app=f'''{hd('HOW TO APPLY','지원방법')}<div class=ap><div><span>접수기간</span><i>채용 시 마감</i></div><div><span>접수방법</span><i>이력서 · 자기소개서 제출 방법 입력</i></div><div><span>문의</span><b>02-6081-6944</b></div></div>'''
body+=sec('⑧','지원방법 · 문의 (Apply · Contact)',300,app)
body+=sec('⑨','푸터 (Footer)',130,'<p>함께 성장할 선생님을 기다립니다</p>'+logo_c,'foot')
css='''*{margin:0;padding:0;box-sizing:border-box}body{width:850px;font:400 17px/28px KR;color:#2a2420;background:#fff;word-break:keep-all}
section{position:relative;padding:46px 50px 0;overflow:hidden;background:#fff}
.lab{position:absolute;left:8px;top:8px;z-index:5;background:#f59e0b;color:#fff;font-size:15px;line-height:29px;padding:0 10px;border-radius:4px}
.L section:after{content:"";position:absolute;inset:0;border:2px dashed #f59e0b;z-index:4}.N .lab{display:none}
.ey{font-size:13px;line-height:18px;letter-spacing:3px;font-weight:700;color:#d0842e;margin:6px 0 0 4px}
h2{font-size:30px;line-height:40px;font-weight:700;display:flex;align-items:center;gap:13px;margin-bottom:14px;color:#1d1915}
h2 s{width:10px;height:24px;display:flex;flex-direction:column;justify-content:space-between}h2 s:before,h2 s:after{content:"";height:10px;background:#c62a32}h2 s:after{background:#4a8bd0}
h3{font-size:24px;line-height:34px;font-weight:700;color:#1d1915;margin-bottom:12px}h4{font-size:17px;color:#d0842e;margin-bottom:8px}
.ld{font-size:16.5px;line-height:29px;color:#5f554b;margin-bottom:20px}
i{font-style:normal;color:#aaa096}em{font-style:normal;font-weight:700;color:#d0842e;font-size:18px;white-space:nowrap}
.nt{font-size:14px;line-height:22px;color:#8a8076;margin-top:12px}
.ic{display:flex;align-items:center;justify-content:center;width:64px;height:64px;border-radius:50%;background:#fcefe0;flex:none}.ic svg{width:40px;height:40px}
.g2,.g3,.g4{display:grid;gap:14px}.g2{grid-template-columns:1fr 1fr;gap:30px}.g3{grid-template-columns:repeat(3,1fr)}.g4{grid-template-columns:repeat(4,1fr)}
.cd{background:#fbf8f5;border:1px solid #ece3d9;border-radius:14px;padding:16px 14px;display:flex;align-items:center;gap:13px;text-align:left}.cd .ic{width:52px;height:52px}.cd .ic svg{width:32px;height:32px}
.cd b{display:block;font-size:17px;line-height:25px;color:#1d1915}.cd p{font-size:14.5px;line-height:22px;color:#5f554b;margin-top:2px}
.cd.v{display:block;padding:18px 14px;text-align:center}.cd.v .ic{margin:0 auto 10px;width:58px;height:58px}.cd.v .ic svg{width:36px;height:36px}.cd.v p{font-size:14px;line-height:22px;margin-top:4px}
.intro{background:linear-gradient(180deg,#d5963e 0,#ecc28c 60px,#f9e9d4 130px,#fff 230px);padding-top:40px}
.lg{background:#fff;border:1px solid #ece3d9;border-radius:18px;padding:22px 0;margin-bottom:30px}.lg svg{display:block;width:300px;height:86px;margin:0 auto}
.pc{background:#fbf8f5;border:1px solid #ece3d9;border-radius:16px;padding:22px 30px}
.pt{display:flex;align-items:center;gap:10px;margin-bottom:12px}.pt b{font-size:26px;line-height:36px;color:#1d1915;margin-right:6px}.pt b small{font-size:18px;color:#5f554b}
.tg{font-size:14px;line-height:28px;padding:0 12px;border-radius:14px;border:1px solid #d0842e;color:#d0842e}.nm{margin-left:auto;font-size:16px;color:#5f554b}.nm i{font-weight:700;color:#aaa096}
.pc .ld{margin-bottom:14px;padding-bottom:14px;border-bottom:1px solid #ece3d9}
.ck{list-style:none}.ck li{position:relative;padding-left:24px;font-size:16px;line-height:28px;color:#2a2420}.ck li:before{content:"";position:absolute;left:2px;top:9px;width:11px;height:6px;border:solid #d0842e;border-width:0 0 2.5px 2.5px;transform:rotate(-45deg)}
.st{display:flex;align-items:flex-start;justify-content:space-between;padding:6px 10px 0}.st>div{width:200px;text-align:center}.st .ic{margin:0 auto 8px;width:66px;height:66px}.st .ic svg{width:40px;height:40px}
.st small{display:block;font-size:12px;letter-spacing:2px;color:#d0842e;font-weight:700}.st b{display:block;font-size:19px;color:#1d1915;margin-top:2px}.st p{font-size:14px;line-height:22px;color:#5f554b;margin-top:2px}.st .ar{width:16px;height:26px;margin-top:26px}
.ap{border-top:2px solid #d0842e}.ap div{display:flex;align-items:center;height:56px;border-bottom:1px solid #ece3d9;font-size:17px}.ap span{width:160px;font-weight:700;color:#1d1915;padding-left:12px}.ap b{font-size:24px;color:#d0842e}
.foot{text-align:center;background:#f8f2eb;padding-top:26px}.foot p{font-size:19px;line-height:26px;font-weight:500;color:#b86f22;margin-bottom:12px}.foot svg{display:block;width:200px;height:57px;margin:0 auto}
.hero{background:#060403 url(assets/hero_surgeon_bg.png) 0 0/850px 840px no-repeat;color:#fff}
.hl{position:absolute;left:50px;top:52px}.hl svg{display:block;width:250px;height:72px}
.ht{position:absolute;left:50px;top:566px;padding:26px 40px 26px 30px}
.hero h1{font-size:62px;line-height:78px;font-weight:700;letter-spacing:-1.2px}
.ht i{position:absolute;width:44px;height:44px;border:0 solid #fff}.c1{left:0;top:0;border-width:3px 0 0 3px!important}.c2{right:0;bottom:0;border-width:0 3px 3px 0!important}
.hi{position:absolute;left:80px;bottom:40px;font-size:20px;line-height:28px;font-weight:500;color:#fff}
'''
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport=dict(width=850,height=3500))
    for c,n in(('L','섹션명표시'),('N','섹션명없음')):
        (HERE/'preview.html').write_text(f'<!DOCTYPE html><meta charset=utf-8><style>{fonts}{css}</style><body class={c}>{body}',encoding='utf-8');pg.goto((HERE/'preview.html').as_uri())
        pg.evaluate('document.fonts.ready.then(()=>1)')
        print(pg.evaluate('''[document.documentElement.scrollHeight,...[...document.querySelectorAll('section')].map(s=>[s.offsetHeight,Math.round(s.getBoundingClientRect().bottom-s.lastElementChild.getBoundingClientRect().bottom)])]'''))
        pg.screenshot(path=HERE/'output'/f'365서울대한정형외과_채용공고_시안22_{n}.png',clip=dict(x=0,y=0,width=850,height=3500))
        # 일러스트용: 벡터 PDF를 만들어 .ai로도 저장(1px=1pt, 아트보드 850×3500)
        (HERE/'preview.html').write_text(f'<!DOCTYPE html><meta charset=utf-8><style>{fonts_tt}{css}</style><body class={c}>{body}',encoding='utf-8');pg.goto((HERE/'preview.html').as_uri())
        pg.evaluate('document.fonts.ready.then(()=>1)');pg.emulate_media(media='screen')
        pdf=pg.pdf(width=f'{850/72}in',height=f'{3500/72}in',scale=4/3,print_background=True,margin=dict(top='0',right='0',bottom='0',left='0'))
        # 인쇄용으로 고스트스크립트에서 글자를 외곽선(패스)으로 바꾸고 색을 CMYK로 변환
        out=HERE/'output'/f'365서울대한정형외과_채용공고_시안22_{n}';tmp=out.with_suffix('.rgb.pdf');tmp.write_bytes(pdf)
        subprocess.run(['gs','-q','-dSAFER','-dBATCH','-dNOPAUSE','-sDEVICE=pdfwrite','-dCompatibilityLevel=1.6','-dNoOutputFonts','-sColorConversionStrategy=CMYK','-sProcessColorModel=DeviceCMYK','-dAutoRotatePages=/None','-dDownsampleColorImages=false','-dAutoFilterColorImages=false','-dColorImageFilter=/FlateEncode','-o',str(out.with_suffix('.pdf')),str(tmp)],check=True)
        tmp.unlink();shutil.copyfile(out.with_suffix('.pdf'),out.with_suffix('.ai'))
