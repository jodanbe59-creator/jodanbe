"""메인비주얼 배경(시안18): 세로 루버 건물 사진(reference/hero_facade_ref.jpg)에서
영문 제목과 모서리 꺾쇠를 지우고(세로줄 방향으로 위아래를 이어 채움) assets/hero_facade.png로 저장"""
from pathlib import Path
import numpy as np
from PIL import Image
HERE=Path(__file__).resolve().parent.parent
a=np.array(Image.open(HERE/'reference/hero_facade_ref.jpg').convert('RGB')).astype(float)
def fill(x0,x1,y0,y1,k=4):
    top=a[y0-k:y0,x0:x1].mean(0);bot=a[y1:y1+k,x0:x1].mean(0)
    t=np.linspace(0,1,y1-y0)[:,None,None]
    a[y0:y1,x0:x1]=top*(1-t)+bot*t
fill(55,682,852,1052)      # 영문 제목 2줄
fill(124,192,1074,1144)    # 왼쪽 위 꺾쇠
fill(546,613,1118,1186)    # 오른쪽 아래 꺾쇠
# 지운 자리 위아래 결 맞추기: 세로 루버는 열마다 색이 달라 위 보간으로 충분, 잡티만 약하게 섞음
rng=np.random.default_rng(1);a[852:1052,55:682]+=rng.normal(0,1.6,a[852:1052,55:682].shape)
Image.fromarray(np.clip(a,0,255).astype('uint8')).save(HERE/'assets/hero_facade.png')
print('ok')
# 메인비주얼 배경(850×840의 2배): 하늘을 넓게 남기고 루버 윗부분~가운데를 잘라 키우고, 아래쪽을 사진의 주황색으로 자연스럽게 짙게
im=Image.open(HERE/'assets/hero_facade.png').crop((0,50,736,777)).resize((1700,1680),Image.LANCZOS)
b=np.array(im).astype(float);H=b.shape[0]
t=np.clip((np.arange(H)/H-.5)/.5,0,1)[:,None,None]**1.3*.6
b=b*(1-t)+np.array([214,150,62])*t
Image.fromarray(np.clip(b,0,255).astype('uint8')).save(HERE/'assets/hero_facade_bg.png');print('bg ok')
