"""메인비주얼 배경(시안20): 흑백 수술실 사진(reference/hero_surgeon_ref.png)은 흑백 그대로 두고, 아래에서 위로 올라오는 주황 그라데이션 빛을 얹는다(시안18 루버 사진과 같은 느낌).
사진은
850×840(2배 1700×1680) 오른쪽에 높이를 꽉 채워 놓는다. 왼쪽은 사진의 검은 배경을 그대로 이어 붙인다.
사진 오른쪽 아래의 화면 버튼(확대·검색 아이콘)은 검게 지운다. 출력: assets/hero_surgeon_bg.png"""
from pathlib import Path
import numpy as np
from PIL import Image
HERE=Path(__file__).resolve().parent.parent
a=np.array(Image.open(HERE/'reference/hero_surgeon_ref.png').convert('RGB')).astype(float)
a[414:486,356:398]=a[414:486,350:354].mean((0,1))  # 화면 버튼 지우기
out=np.repeat(a.mean(2,keepdims=True),3,2)  # 흑백 그대로
ph=Image.fromarray(out.astype('uint8'))
W,H=1700,1680;s=H/ph.height;pw=round(ph.width*s)
ph=ph.resize((pw,H),Image.LANCZOS)
bg=Image.new('RGB',(W,H),tuple(int(v) for v in out[:,:4].mean((0,1))))
x0=W-pw;bg.paste(ph,(x0,0))
# 이어 붙인 경계가 보이지 않게 왼쪽 60px를 배경색으로 서서히 섞음
b=np.array(bg).astype(float);base=b[:,:x0-1].mean((0,1)) if x0>1 else b[:,0].mean(0)
for i in range(60):
    k=1-i/60;b[:,x0+i]=b[:,x0+i]*(1-k)+base*k
Image.fromarray(b.astype('uint8')).save(HERE/'assets/hero_surgeon_bg.png');print(pw,x0)
# 아래에서 끌어올라오는 주황 빛: 화면(스크린) 합성이라 어두운 곳은 주황, 밝은 곳은 그대로 밝게
b=np.array(Image.open(HERE/'assets/hero_surgeon_bg.png')).astype(float)/255
t=np.clip((np.arange(H)/H-.38)/.62,0,1)[:,None,None]**1.5
c=np.array([214,150,62])/255
b=1-(1-b)*(1-c*t)
Image.fromarray((b*255).astype('uint8')).save(HERE/'assets/hero_surgeon_bg.png');print('glow ok')
# 시안23(시안11 구성)용 메인비주얼 배경 850×520(2배 1700×1040): 사진을 오른쪽에 높이를 꽉 채워 두고,
# 왼쪽 글자 자리는 검게 이어 붙이고 왼쪽→오른쪽으로 어둡게 가린 뒤, 아래에서 올라오는 파란 빛(사용자: '주황빛 하지말고 차라리 파란빛')
g=Image.fromarray(np.repeat(a.mean(2,keepdims=True),3,2).astype('uint8'))
W2,H2=1700,1040;s2=H2/g.height;pw2=round(g.width*s2);x2=940
ph2=g.resize((pw2,H2),Image.LANCZOS)
c2=Image.new('RGB',(W2,H2),tuple(int(v) for v in np.array(g)[:,:4].mean((0,1))));c2.paste(ph2,(x2,0))
b=np.array(c2).astype(float)
base=b[:,:x2-1].mean((0,1))
for i in range(50):
    k=1-i/50;b[:,x2+i]=b[:,x2+i]*(1-k)+base*k
sh=np.clip(1-(np.arange(W2)-900)/500,0,1)[None,:,None]*.55  # 제목이 지나가는 왼쪽 부분을 더 어둡게
b=b*(1-sh)
Image.fromarray(np.clip(b,0,255).astype('uint8')).save(HERE/'assets/hero_surgeon_bg_520_noglow.png')  # 파란 빛 없는 흑백판(사용자 요청)
b=b/255;t=np.clip((np.arange(H2)/H2-.30)/.70,0,1)[:,None,None]**1.5
b=1-(1-b)*(1-np.array([62,122,204])/255*t)
Image.fromarray((b*255).astype('uint8')).save(HERE/'assets/hero_surgeon_bg_520.png');print('520 ok')
