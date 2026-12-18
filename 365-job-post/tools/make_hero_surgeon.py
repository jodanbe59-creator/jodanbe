"""메인비주얼 배경(시안19): 흑백 수술실 사진(reference/hero_surgeon_ref.png)을 주황빛 듀오톤으로 바꾸고
850×840(2배 1700×1680) 오른쪽에 높이를 꽉 채워 놓는다. 왼쪽은 사진의 검은 배경을 그대로 이어 붙인다.
사진 오른쪽 아래의 화면 버튼(확대·검색 아이콘)은 검게 지운다. 출력: assets/hero_surgeon_bg.png"""
from pathlib import Path
import numpy as np
from PIL import Image
HERE=Path(__file__).resolve().parent.parent
a=np.array(Image.open(HERE/'reference/hero_surgeon_ref.png').convert('RGB')).astype(float)
a[414:486,356:398]=a[414:486,350:354].mean((0,1))  # 화면 버튼 지우기
L=a.mean(2)/255
stops=[(0,(6,4,3)),(.30,(80,36,10)),(.62,(214,118,38)),(.85,(250,180,95)),(1,(255,236,200))]  # 검정→짙은 갈색→주황→밝은 살구
out=np.zeros(a.shape)
for (t0,c0),(t1,c1) in zip(stops,stops[1:]):
    m=(L>=t0)&(L<=t1);f=((L-t0)/(t1-t0))[...,None]
    out[m]=(np.array(c0)*(1-f)+np.array(c1)*f)[m]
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
# 아래쪽 제목 자리: 아래로 갈수록 검게(최대 75%), 왼쪽일수록 조금 더
b=np.array(Image.open(HERE/'assets/hero_surgeon_bg.png')).astype(float)
yy=np.clip((np.arange(H)/H-.58)/.42,0,1)[:,None];xx=np.clip(1-np.arange(W)/W,0,1)[None,:]
k=(yy**1.2*(.55+.25*xx))[...,None]
b=b*(1-k)+np.array([6,4,3])*k
Image.fromarray(b.astype('uint8')).save(HERE/'assets/hero_surgeon_bg.png');print('shade ok')
