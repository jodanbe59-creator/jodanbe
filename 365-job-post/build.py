# 실행: python build.py  → output/ 폴더에 PNG(RGB, 화면용)·PDF·AI(CMYK, 글자 외곽선) 각 2종 생성
# 필요: pip install playwright, 고스트스크립트(apt-get install ghostscript)
from pathlib import Path
import subprocess,shutil
from playwright.sync_api import sync_playwright
HERE=Path(__file__).resolve().parent
ff=lambda x='':''.join(f'@font-face{{font-family:KR;font-weight:{w};src:url(assets/NotoSansKR-{n}{x}.woff2)}}' for w,n in((300,'Light'),(400,'Regular'),(500,'Medium'),(700,'Bold')))
fonts=ff()  # PNG용
fonts_tt=ff('-TT')  # AI·PDF용: 같은 글꼴을 TrueType 윤곽선으로 바꾼 것(일러스트에서 글자가 편집 가능한 형식으로 들어감)
def page_bg():
    """프로스티드 글래스 패널 뒤에 깔 배경: 연한 바탕 + 크게 흐린 남색·파랑·빨강 빛 번짐 (assets/page_bg.jpg, 2배 해상도)"""
    from PIL import Image,ImageDraw,ImageFilter
    k=4;W,H=850//k+1,3500//k
    im=Image.new('RGB',(W,H))
    top,bot=(244,246,251),(233,238,247)
    for y in range(H):
        t=y/H;ImageDraw.Draw(im).line([(0,y),(W,y)],fill=tuple(round(a+(b-a)*t) for a,b in zip(top,bot)))
    for x,y,r,col,o in((110,1080,250,(30,58,115),.30),(770,1480,290,(74,139,208),.34),(140,2120,250,(74,139,208),.28),(720,2620,210,(198,42,50),.13),(320,3180,300,(74,139,208),.26),(790,3380,200,(30,58,115),.22)):
        m=Image.new('L',(W,H),0);ImageDraw.Draw(m).ellipse([(x-r)/k,(y-r)/k,(x+r)/k,(y+r)/k],fill=round(255*o))
        m=m.filter(ImageFilter.GaussianBlur(r/k*.45));im=Image.composite(Image.new('RGB',(W,H),col),im,m)
    im.resize((1700,7000),Image.BICUBIC).save(HERE/'assets/page_bg.jpg',quality=92)
page_bg()
ph=lambda s:f'<i>{s}</i>'
ul=lambda *a:'<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
def tb(rows):return '<div class=gl><table>'+''.join(f'<tr style="height:{h}px"><th>{a}</th><td>{b}</td></tr>' for a,b,h in rows)+'</table></div>'
def sec(n,l,h,body,cls='',t=None):
    return f'<section class="{cls}" style="height:{h}px"><b class=lab>{n} {l}</b>'+(f'<h2><s></s>{t}</h2>' if t else '')+body+'</section>'
logo_w=(HERE/'assets/logo_white.svg').read_text()  # 흰색 벡터 로고(tools/make_logo_svg.py로 만듦)
logo_n=logo_w.replace('fill="#fff"','fill="#1e3a73"').replace('fill-opacity=".75"','fill-opacity=".55"')  # 같은 로고의 남색 버전
# 메인비주얼: 배경 사진 + 남색 세로 그라데이션, 가운데 흰 원 로고, 그 아래 글(레퍼런스 대한조선 카드의 글자 비율)
bgf=next((f for f in('hero_bg.jpg','hero_bg.png') if (HERE/'assets'/f).exists()),'hero_bg_placeholder.png')  # 배경 사진을 받으면 assets/hero_bg.jpg로 넣는다
hero=f'''<p class=dl>~ 채용 시 마감</p><div class=ci>{logo_n}</div><h1>수술실 PA 간호조무사<br>정규직 모집</h1>
<p class=fx>3월 중 개원 예정<br>문산읍 문산리 10-61<br>문의 02-6081-6944</p><span class=chip>연봉 3,800 ~ 4,300만원 (협의)</span>'''
body=sec('①','메인 비주얼 · 병원 소개 (Hero · Intro)',840,hero,'hero')
body+=sec('②','모집부문 (Position)',644,tb([('근무처','365 서울대한정형외과 (3월 중 개원 예정)<small>문산읍 문산리 10-61<br>※ '+ph('가까운 역 입력')+'</small>',132),('모집직종','수술실 PA (간호조무사) <em>00명</em><small>※ 정규직 채용, 수습기간 3개월</small>',108),('지원자격',ul('간호조무사 자격 소지자','관련 경력 1년 이상','대학(2, 3년제) 졸업'),132),('우대사항',ul('병원 인근 거주자','로컬(의원급) 근무 경험자'),106)]),t='모집부문')
body+=sec('③','근무조건 (Conditions)',546,tb([('고용형태','정규직 (수습기간 3개월)',80),('연봉','<em>3,800 ~ 4,300만원</em> (협의)',80),('근무시간',ul('주 5일 09:00 ~ 18:00','토요일 09:00 ~ 13:00'),108),('담당업무',ul('수술 보조(세팅) 및 드레싱, 스프린트','수술 일정이 없는 시간대 외래 처치실 업무 지원'),108)]),t='근무조건')
body+=sec('④','복리후생 (Benefits)',434,tb([('보험 · 연금','4대보험, 퇴직연금제도 운영',78),('휴가','연차, 경조휴가<small>※ 연(월)차는 근로기준법에 의거하여 운영</small>',108),('지원','의료비 지원(본인, 가족), 명절선물',78)]),t='복리후생')
body+=sec('⑤','전형절차 (Process)',364,'<div class=st>'+''.join(f'<div><img src=assets/icons/0{i}_{x}.png alt=""><small>STEP {i}</small>{x}</div>' for i,x in enumerate(['서류심사','면접','최종합격'],1))+'</div><p class=nt>※ 전형 일정은 병원 사정에 따라 변경될 수 있습니다.</p>',t='전형절차')
body+=sec('⑥','지원방법 · 문의 (Apply · Contact)',412,tb([('접수기간',ph('채용 시 마감'),80),('접수방법',ph('이력서 · 자기소개서 제출 방법 입력'),80),('문의','02-6081-6944',80)]),t='지원방법')
body+=sec('⑦','푸터 (Footer)',260,'<div class="gl fc"><p>함께 성장할 선생님을 기다립니다</p>'+logo_n+'</div>','foot')
css='''*{margin:0;padding:0;box-sizing:border-box}body{width:850px;font:400 17px/28px KR;color:#222;background:#eef2f8 url(assets/page_bg.jpg) 0 0/850px 3500px no-repeat;word-break:keep-all}.gl{background:rgba(255,255,255,.56);border:1px solid rgba(255,255,255,.95);border-radius:20px;box-shadow:0 14px 34px rgba(30,58,115,.13),0 2px 6px rgba(30,58,115,.06)}
section{position:relative;padding:62px 50px 0;overflow:hidden}
.lab{position:absolute;left:8px;top:8px;z-index:5;background:#f59e0b;color:#fff;font-size:15px;line-height:29px;padding:0 10px;border-radius:4px}
.L section:after{content:"";position:absolute;inset:0;border:2px dashed #f59e0b;z-index:4}.N .lab{display:none}
h2{font-size:26px;line-height:36px;font-weight:500;display:flex;align-items:center;gap:13px;margin-bottom:18px;color:#1a1a1a}
h2 s{width:10px;height:24px;display:flex;flex-direction:column;justify-content:space-between}h2 s:before,h2 s:after{content:"";height:10px;background:#c62a32;border-radius:3px;box-shadow:0 3px 6px rgba(30,58,115,.25)}h2 s:after{background:#4a8bd0}
.gl:has(table){width:750px;overflow:hidden}table{width:100%;border-collapse:collapse}tr{border-bottom:1px solid rgba(30,58,115,.09)}tr:last-child{border-bottom:0}
th{width:170px;background:rgba(30,58,115,.05);border-right:1px solid rgba(255,255,255,.9);font-weight:700;font-size:16px;color:#1e3a73}td{padding-left:22px}
small{display:block;font-size:14px;line-height:24px;color:#777;margin-top:4px}em{font-style:normal;font-weight:700;color:#1e3a73}i{font-style:normal;color:#9aa1ab}
ul{list-style:none}li{padding-left:14px;position:relative}li:before{content:"·";position:absolute;left:3px}


.hero{text-align:center;color:#fff;padding:96px 50px 0;background:linear-gradient(180deg,rgba(30,58,115,.30) 0%,rgba(30,58,115,.50) 45%,rgba(18,34,78,.85) 100%),url(assets/{bgf}) center/cover}
.dl{position:absolute;top:40px;right:50px;font-size:31px;line-height:40px;font-weight:700}
.ci{width:220px;height:220px;border-radius:50%;background:#fff;margin:0 auto;display:flex;align-items:center;justify-content:center}.ci svg{width:184px;height:57px;margin-left:-3px}
.nm{margin-top:40px;font-size:42px;line-height:56px;font-weight:700}
.hero h1{margin-top:40px;font-size:42px;line-height:56px;font-weight:700;letter-spacing:-.5px}
.fx{margin-top:78px;font-size:33px;line-height:47px;font-weight:700}
.chip{position:absolute;left:44px;bottom:36px;font-size:25px;line-height:56px;font-weight:700;padding:0 26px;border-radius:28px;background:rgba(10,20,50,.55)}
.intro,.foot{text-align:center}.intro{padding-top:70px}.intro p{margin-top:18px;color:#444;font-size:16.5px;line-height:29px}img{mix-blend-mode:multiply;display:block;margin:0 auto}
.foot{padding:30px 50px 0}.fc{height:200px;display:flex;flex-direction:column;align-items:center;justify-content:center}.foot svg{display:block;width:312px;height:96px;margin:0 auto}.foot p{font-size:22px;font-weight:500;color:#1e3a73;margin-bottom:18px}
.st{display:flex;gap:14px}.st div{flex:1;height:160px;text-align:center;font-weight:700;font-size:19px;color:#1e3a73;padding-top:14px;background:rgba(255,255,255,.56);border:1px solid rgba(255,255,255,.95);border-radius:20px;box-shadow:0 14px 34px rgba(30,58,115,.13),0 2px 6px rgba(30,58,115,.06)}.st img{width:84px;height:84px;mix-blend-mode:normal;margin:0 auto 2px}.st small{font-weight:400;font-size:13px;margin:0}.nt{font-size:14px;color:#777;margin-top:12px}'''
css=css.replace('{bgf}',bgf)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport=dict(width=850,height=3500))
    for c,n in(('L','섹션명표시'),('N','섹션명없음')):
        (HERE/'preview.html').write_text(f'<!DOCTYPE html><meta charset=utf-8><style>{fonts}{css}</style><body class={c}>{body}',encoding='utf-8');pg.goto((HERE/'preview.html').as_uri())
        pg.evaluate('document.fonts.ready.then(()=>1)')
        print(pg.evaluate('''[document.documentElement.scrollHeight,...[...document.querySelectorAll('section')].map(s=>[s.offsetHeight,Math.round(s.getBoundingClientRect().bottom-s.lastElementChild.getBoundingClientRect().bottom)])]'''))
        pg.screenshot(path=HERE/'output'/f'365서울대한정형외과_채용공고_시안15_{n}.png',clip=dict(x=0,y=0,width=850,height=3500))
        # 일러스트용: 벡터 PDF를 만들어 .ai로도 저장(1px=1pt, 아트보드 850×3500)
        (HERE/'preview.html').write_text(f'<!DOCTYPE html><meta charset=utf-8><style>{fonts_tt}{css}</style><body class={c}>{body}',encoding='utf-8');pg.goto((HERE/'preview.html').as_uri())
        pg.evaluate('document.fonts.ready.then(()=>1)');pg.emulate_media(media='screen')
        pdf=pg.pdf(width=f'{850/72}in',height=f'{3500/72}in',scale=4/3,print_background=True,margin=dict(top='0',right='0',bottom='0',left='0'))
        # 인쇄용으로 고스트스크립트에서 글자를 외곽선(패스)으로 바꾸고 색을 CMYK로 변환
        out=HERE/'output'/f'365서울대한정형외과_채용공고_시안15_{n}';tmp=out.with_suffix('.rgb.pdf');tmp.write_bytes(pdf)
        subprocess.run(['gs','-q','-dSAFER','-dBATCH','-dNOPAUSE','-sDEVICE=pdfwrite','-dCompatibilityLevel=1.6','-dNoOutputFonts','-sColorConversionStrategy=CMYK','-sProcessColorModel=DeviceCMYK','-dAutoRotatePages=/None','-dDownsampleColorImages=false','-dAutoFilterColorImages=false','-dColorImageFilter=/FlateEncode','-o',str(out.with_suffix('.pdf')),str(tmp)],check=True)
        tmp.unlink();shutil.copyfile(out.with_suffix('.pdf'),out.with_suffix('.ai'))
