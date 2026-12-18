"""병원에서 받은 공식 로고 이미지(reference/logo_official_ref.png) → 벡터 SVG 4종(output/svg/)
- 세로형(심볼 위, 글자 아래)·가로형(심볼 왼쪽) × 컬러·흰색
- 심볼: 깨끗한 직선 도형(logo_white.svg의 심볼)을 공식 로고 심볼 자리에 맞춤
- 365+·한글 병원명: 공식 이미지를 8배로 키워 potrace로 땀
- 영문 한 줄: Roboto Bold 윤곽선(path) — 글꼴 없이도 깨지지 않음
색: 공식 이미지에서 딴 남색 #19325f, 빨강 #b4292d, 파랑 #326cb0, 영문 회색 #b0b0b0
실행: python tools/make_logo_official.py  (potrace 필요: apt-get install potrace)"""
import re,os,subprocess,tempfile
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
HERE=Path(__file__).resolve().parent.parent;S=8
NAVY,RED,BLUE,GRAY='#19325f','#b4292d','#326cb0','#b0b0b0'
ref=np.array(Image.open(HERE/'reference/logo_official_ref.png').convert('RGB')).astype(float)
# 레이아웃별: 잘라낼 영역, 심볼 상자, 글자(365+·한글) 영역, 영문 상자(x0,x1,윗선,아랫선)
L={'vertical':dict(crop=(96,149,795,475),sym=(363,169,529,302),txt=(100,330,790,425),en=(189,702,441,455)),
   'horizontal':dict(crop=(45,898,846,1128),sym=(65,926,259,1080),txt=(290,905,840,1082),en=(312,825,1095,1108))}
# 심볼(직선 도형 5개): logo_white.svg에서 가져옴
sv=(HERE/'assets/logo_white.svg').read_text()
sym=[(c,[tuple(map(float,p)) for p in re.findall(r'([\d.]+) ([\d.]+)',d)]) for c,d in re.findall(r'<path fill="([^"]+)" d="(M[^"]+)"',sv)]
xs=[x for _,q in sym for x,_ in q];ys=[y for _,q in sym for _,y in q];sbb=(min(xs),min(ys),max(xs),max(ys))
symcol={'#fff':NAVY,'#d63038':RED,'#6eaae8':BLUE}
font=TTFont(HERE/'assets/roboto-latin-700-normal.woff2');gs=font.getGlyphSet();cmap=font.getBestCmap();hm=font['hmtx'];upm=font['head'].unitsPerEm
EN='365 SEOUL DAEHAN ORTHOPEDIC CLINIC'
def english(x0,x1,top,bot):
    names=[cmap[ord(c)] for c in EN]
    def ink(n):
        bp=BoundsPen(gs);gs[n].draw(bp);return bp.bounds
    s=(bot-top+1)/font['OS/2'].sCapHeight  # 대문자 높이를 맞춤
    first,last=ink(names[0]),ink(names[-1])
    nat=sum(hm[n][0] for n in names[:-1])*s+last[2]*s-first[0]*s
    sp=((x1-x0+1)-nat)/(len(EN)-1)
    pen=SVGPathPen(gs);x=x0-first[0]*s
    for n in names:
        gs[n].draw(TransformPen(pen,(s,0,0,-s,x,bot+1)));x+=hm[n][0]*s+sp
    return pen.getCommands()
def trace(mask,alphamax):
    big=Image.fromarray((mask*255).astype('uint8')).resize((mask.shape[1]*S,mask.shape[0]*S),Image.BICUBIC)
    big=big.filter(ImageFilter.GaussianBlur(S*.9))  # 원본이 작고 흐려서 생기는 울퉁불퉁한 테두리를 펴 줌
    big=big.point(lambda v:0 if v>=128 else 255).convert('1')
    td=tempfile.mkdtemp();pbm=os.path.join(td,'m.pbm');big.save(pbm)
    svg=subprocess.run(['potrace','-s','-a',str(alphamax),'-O','1.5','-t','300','-o','-',pbm],capture_output=True,text=True,check=True).stdout
    g=re.search(r'<g transform="([^"]+)"[^>]*>(.*?)</g>',svg,re.S)
    return g.group(1),' '.join(re.findall(r'd="([^"]+)"',g.group(2)))
out=HERE/'output/svg';out.mkdir(parents=True,exist_ok=True)
for name,c in L.items():
    cx0,cy0,cx1,cy1=c['crop'];W,H=cx1-cx0,cy1-cy0
    tx0,ty0,tx1,ty1=c['txt'];sub=ref[ty0:ty1,tx0:tx1]
    a=np.clip((255-sub.min(2))/(255-25),0,1)
    un=255-(255-sub)/np.maximum(a,1e-3)[...,None]
    isred=(un[...,0]>un[...,2]+60);isblue=(un[...,2]>un[...,0]+90)&(un[...,1]>80)
    # 파랑 '+'는 깔끔한 도형으로 새로 그림(흐린 경계가 남색 점으로 읽히는 문제 해결)
    bm=isblue&(a>.5);ys,xs=np.where(bm);px0,px1,py0,py1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    th=np.median(bm[py0:py1,px0:px1].sum(0)[bm[py0:py1,px0:px1].sum(0)<(py1-py0)*.6])  # 팔 두께
    near=np.array(Image.fromarray((((isblue|isred)&(a>.5))*255).astype('uint8')).filter(ImageFilter.MaxFilter(7)))>0  # 색 경계 3px
    parts=[]
    cxp,cyp=(px0+px1)/2+tx0-cx0,(py0+py1)/2+ty0-cy0;hw,hh=(px1-px0)/2,(py1-py0)/2;t=th/2;r=t*.35
    for (w,h) in((hw,t),(t,hh)):
        parts.append(f'<rect fill="{BLUE}" x="{cxp-w:.2f}" y="{cyp-h:.2f}" width="{2*w:.2f}" height="{2*h:.2f}" rx="{r:.2f}"/>')
    for col,m in((NAVY,~isred&~isblue&~near),(RED,isred)):
        mk=np.where(m,a,0)
        if mk.max()<.5:continue
        tf,d=trace(mk,1)
        parts.append(f'<g transform="translate({tx0-cx0} {ty0-cy0}) scale({1/S}) {tf}" fill="{col}"><path d="{d}"/></g>')
    bx0,by0,bx1,by1=c['sym'];kx=(bx1-bx0+1)/(sbb[2]-sbb[0]);ky=(by1-by0+1)/(sbb[3]-sbb[1])
    for col,q in sym:
        parts.append(f'<path fill="{symcol[col]}" d="M'+' L'.join(f'{bx0-cx0+(x-sbb[0])*kx:.2f} {by0-cy0+(y-sbb[1])*ky:.2f}' for x,y in q)+'Z"/>')
    e=c['en'];parts.append(f'<path fill="{GRAY}" transform="translate({-cx0} {-cy0})" d="{english(*e)}"/>')
    color=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n'+'\n'.join(parts)+'\n</svg>\n'
    white=color.replace(f'fill="{NAVY}"','fill="#ffffff"').replace(f'fill="{GRAY}"','fill="#ffffff" fill-opacity=".7"')
    allwhite=re.sub(r'fill="#(?:19325f|b4292d|326cb0|b0b0b0)"','fill="#ffffff"',color)  # 전부 흰색(빨강·파랑 포함)
    (out/f'365_logo_{name}_allwhite.svg').write_text(allwhite)
    (out/f'365_logo_{name}_color.svg').write_text(color);(out/f'365_logo_{name}_white.svg').write_text(white)
    print(name,W,H)
