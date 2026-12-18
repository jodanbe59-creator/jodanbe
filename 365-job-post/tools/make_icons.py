# 전형절차 아이콘(서류심사·면접·최종합격)을 프로스티드 글래스 느낌으로 그려 PNG(투명 배경)로 저장
# 실행: python tools/make_icons.py  → assets/icons/*.png (1200×1200) 와 *.svg
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE=Path(__file__).resolve().parent.parent;OUT=HERE/'assets/icons';OUT.mkdir(parents=True,exist_ok=True)
N,B,R='#1e3a73','#4a8bd0','#c62a32'
uid=[0]
def glass(d,glows,depth=(8,10)):
    """d: 도형 path, glows: [(cx,cy,rx,ry,color,opacity)] 유리 안쪽에 번지는 색"""
    uid[0]+=1;i=uid[0];dx,dy=depth
    g=''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}" filter="url(#gl)"/>' for cx,cy,rx,ry,c,o in glows)
    return f'''<clipPath id="c{i}"><path d="{d}"/></clipPath>
<path d="{d}" transform="translate({dx+6},{dy+18})" fill="{N}" opacity=".16" filter="url(#sh)"/>
<path d="{d}" transform="translate({dx},{dy})" fill="#c9d4e6" opacity=".55"/>
<g clip-path="url(#c{i})"><rect x="0" y="0" width="600" height="600" fill="#f4f7fc" opacity=".72"/>{g}
<rect x="0" y="0" width="600" height="600" fill="url(#sheen)"/></g>
<path d="{d}" fill="none" stroke="#fff" stroke-opacity=".95" stroke-width="3"/>
<g clip-path="url(#c{i})"><path d="{d}" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="14" filter="url(#rim)"/></g>'''
def svg(body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" width="600" height="600"><defs>
<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="34"/></filter>
<filter id="sh" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="16"/></filter>
<filter id="rim"><feGaussianBlur stdDeviation="3"/></filter>
<linearGradient id="sheen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset=".45" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#fff" stop-opacity=".35"/></linearGradient>
</defs>{body}</svg>'''
def rr(x,y,w,h,r):return f'M{x+r} {y}H{x+w-r}A{r} {r} 0 0 1 {x+w} {y+r}V{y+h-r}A{r} {r} 0 0 1 {x+w-r} {y+h}H{x+r}A{r} {r} 0 0 1 {x} {y+h-r}V{y+r}A{r} {r} 0 0 1 {x+r} {y}Z'
def ring(cx,cy,ro,ri):return f'M{cx-ro} {cy}A{ro} {ro} 0 1 0 {cx+ro} {cy}A{ro} {ro} 0 1 0 {cx-ro} {cy}ZM{cx-ri} {cy}A{ri} {ri} 0 1 1 {cx+ri} {cy}A{ri} {ri} 0 1 1 {cx-ri} {cy}Z'
icons={}
# 1) 서류심사: 문서 + 돋보기
doc='M170 110H360L440 190V470A26 26 0 0 1 414 496H170A26 26 0 0 1 144 470V136A26 26 0 0 1 170 110Z'
fold='M360 110V170A20 20 0 0 0 380 190H440Z'
lines=''.join(glass(rr(190,y,w,22,11),[(190+w/2,y+11,w/2,20,B,.9)],(3,4)) for y,w in((230,190),(282,150),(334,170)))
mag=glass(ring(392,392,82,54),[(360,440,70,50,N,.95),(430,350,50,40,R,.75)])
handle=glass('M440 452L468 424L548 504A20 20 0 0 1 520 532Z',[(500,480,40,40,N,.9)],(5,6))
icons['01_서류심사']=svg(glass(doc,[(300,450,190,120,N,.9),(240,250,140,110,B,.85)])+glass(fold,[(400,160,40,40,B,.8)],(3,4))+lines+handle+mag)
# 2) 면접: 말풍선 두 개
b1=rr(96,120,300,210,70).replace('Z','')+'Z';b1='M166 120H326A70 70 0 0 1 396 190V260A70 70 0 0 1 326 330H210L150 380L160 326A70 70 0 0 1 96 260V190A70 70 0 0 1 166 120Z'
b2='M274 250H434A70 70 0 0 1 504 320V390A70 70 0 0 1 444 459L452 512L392 460H274A70 70 0 0 1 204 390V320A70 70 0 0 1 274 250Z'
dots=''.join(glass(ring(x,355,22,0.01),[(x,355,30,30,c,.95)],(3,4)) for x,c in((294,B),(354,B),(414,R)))
icons['02_면접']=svg(glass(b1,[(200,300,170,110,B,.9),(330,170,120,80,N,.6)])+glass(b2,[(380,440,190,110,N,.95),(330,300,140,80,B,.85)])+dots)
# 3) 최종합격: 메달 + 체크 + 리본
rib1='M226 330L178 500L232 478L262 528L300 380Z';rib2='M374 330L422 500L368 478L338 528L300 380Z'
medal=ring(300,240,150,0.01)
check='M222 238L262 200L292 230L362 160L402 198L292 308Z'
icons['03_최종합격']=svg(glass(rib1,[(240,450,80,90,R,.9)],(5,6))+glass(rib2,[(360,450,80,90,R,.9)],(5,6))+glass(medal,[(300,330,170,110,N,.95),(250,180,130,100,B,.85)])+glass(check,[(310,250,90,70,N,.95)],(3,4)))
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport=dict(width=600,height=600),device_scale_factor=2)
    for k,v in icons.items():
        (OUT/f'{k}.svg').write_text(v,encoding='utf-8')
        pg.set_content(f'<html><body style="margin:0;background:transparent">{v}</body></html>')
        pg.screenshot(path=str(OUT/f'{k}.png'),omit_background=True,clip=dict(x=0,y=0,width=600,height=600))
print('ok',list(icons))
