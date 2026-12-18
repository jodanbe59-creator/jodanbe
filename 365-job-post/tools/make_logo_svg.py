# logo2.png(흰 배경 남색 로고) → 흰색 벡터 로고 SVG (빨강·파랑 포인트 유지, 영문 한 줄은 글꼴로)
# 실행: python tools/make_logo_svg.py assets/logo2.png assets/logo_white.svg assets/sym.txt  (potrace 필요: apt-get install potrace)
import sys,subprocess,re,tempfile,os
from PIL import Image
src,dst,symf=sys.argv[1:4];S=8
im=Image.open(src).convert('RGB');W,H=im.size
cls={k:Image.new('L',(W,H),0) for k in('main','red','blue')}
for y in range(H):
    for x in range(W):
        if y>=77:continue  # 영문 줄은 따로
        r,g,b=im.getpixel((x,y));m=min(r,g,b);a=max(0.0,min(1.0,(255-m)/(255-25)))
        if a<0.04:continue
        c=[max(0,min(255,round(255-(255-v)/a))) for v in(r,g,b)]
        k='red' if c[0]>c[2]+60 else 'blue' if (c[2]>c[0]+90 and c[1]>80) else 'main'
        if x<95:continue  # 왼쪽 심볼은 sym.txt 벡터로 따로 그림
        cls[k].putpixel((x,y),round(a*255))
col={'sym':'#fff','main':'#fff','red':'#d63038','blue':'#6eaae8'}
out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">']
td=tempfile.mkdtemp()
for k,m in cls.items():
    big=m.resize((W*S,H*S),Image.LANCZOS).point(lambda v:0 if v>=128 else 255).convert('1')
    pbm=os.path.join(td,k+'.pbm');big.save(pbm)
    svg=subprocess.run(['potrace','-s','-a','0' if k in('sym','red','blue') else '1','-o','-',pbm],capture_output=True,text=True,check=True).stdout
    g=re.search(r'<g transform="([^"]+)"[^>]*>(.*?)</g>',svg,re.S)
    paths=' '.join(re.findall(r'd="([^"]+)"',g.group(2)))
    out.append(f'<g transform="scale({1/S}) {g.group(1)}" fill="{col[k]}"><path d="{paths}"/></g>')
# 심볼: 워터마크용 sym.txt(비스듬히 돌린 같은 도형)를 바로 세워 로고 자리(x 11~84, y 17~75)에 맞춤
import math
d=open(symf).read();polys=[[tuple(map(float,m)) for m in re.findall(r'([-\d.]+) ([-\d.]+)',sg)] for sg in d.split('Z') if sg.strip()]
t=-math.atan2(polys[1][1][1]-polys[1][0][1],polys[1][1][0]-polys[1][0][0]);ca,sa=math.cos(t),math.sin(t)
R=[[(x*ca-y*sa,x*sa+y*ca) for x,y in q] for q in polys];mx=min(p[0] for q in R for p in q);my=min(p[1] for q in R for p in q)
k=73/(max(p[0] for q in R for p in q)-mx)
R=[[(11+(x-mx)*k,17+(y-my)*k) for x,y in q] for q in R]
for q,c in zip(R,('#fff','#fff','#d63038','#6eaae8','#fff')):
    out.append(f'<path fill="{c}" d="M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in q)+'Z"/>')
out.append('<text x="104" y="85.6" textLength="194" lengthAdjust="spacing" font-family="KR" font-weight="700" font-size="8.2" fill="#fff" fill-opacity=".75">365 SEOUL DAEHAN ORTHOPEDIC CLINIC</text></svg>')
open(dst,'w').write('\n'.join(out))
