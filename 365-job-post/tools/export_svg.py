"""로고·전형절차 아이콘을 SVG 파일로 따로 내보낸다 → output/svg/
로고의 영문 한 줄(<text>)은 Noto Sans KR Bold 윤곽선(path)으로 바꿔, 글꼴 없는 곳에서도 똑같이 보이게 한다."""
import re,shutil
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
HERE=Path(__file__).resolve().parent.parent
out=HERE/'output/svg';out.mkdir(parents=True,exist_ok=True)
svg=(HERE/'assets/logo_white.svg').read_text()
m=re.search(r'<text x="([\d.]+)" y="([\d.]+)" textLength="([\d.]+)"[^>]*font-size="([\d.]+)"([^>]*)>([^<]*)</text>',svg)
x0,y0,tl,fs=map(float,m.group(1,2,3,4));extra,txt=m.group(5),m.group(6)
font=TTFont(HERE/'assets/NotoSansKR-Bold-TT.woff2');gs=font.getGlyphSet();cmap=font.getBestCmap();hm=font['hmtx'];upm=font['head'].unitsPerEm
s=fs/upm;names=[cmap[ord(c)] for c in txt];adv=[hm[n][0]*s for n in names]
sp=(tl-sum(adv))/len(txt)  # lengthAdjust="spacing": 글자마다 같은 간격을 더함
pen=SVGPathPen(gs);x=x0
for n,a in zip(names,adv):
    gs[n].draw(TransformPen(pen,(s,0,0,-s,x,y0)));x+=a+sp
fill=re.search(r'fill="[^"]*"',extra).group(0);op=re.search(r'fill-opacity="[^"]*"',extra)
path=f'<path {fill}{" "+op.group(0) if op else ""} d="{pen.getCommands()}"/>'
white=svg.replace(m.group(0),path)
navy=white.replace('fill="#fff"','fill="#1e3a73"').replace('fill-opacity=".75"','fill-opacity=".55"')
(out/'365_logo_navy.svg').write_text(navy);(out/'365_logo_white.svg').write_text(white)
for f in sorted((HERE/'assets/icons2d').glob('*.svg')):shutil.copy(f,out/f'icon_{f.name}')
print(*sorted(p.name for p in out.iterdir()),sep='\n')
