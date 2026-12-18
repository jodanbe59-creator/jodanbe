"""메인비주얼 배경(시안17): 365 건물(building_a_sign.png) 오른쪽 모퉁이를 잘라
올려다본 각도로 비틀고, 레퍼런스(building_angle_ref2.png) 하늘색 배경 위에 얹는다.
출력: assets/hero_building.png (1700×1680, 화면 850×840의 2배)"""
from pathlib import Path
from PIL import Image, ImageFilter
import numpy as np
HERE=Path(__file__).resolve().parent.parent
W,H=1700,1680
SKY=[(0,(184,206,229)),(.35,(190,212,233)),(.7,(199,217,237)),(1,(207,224,240))]  # 레퍼런스 하늘 위→아래

def sky_col(t):
    for (a,c1),(b,c2) in zip(SKY,SKY[1:]):
        if t<=b: f=(t-a)/(b-a); return [c1[i]+(c2[i]-c1[i])*f for i in range(3)]
# 배경: 세로는 레퍼런스 하늘색, 오른쪽 글자 칸으로 갈수록 흰색에 가깝게
ys=np.linspace(0,1,H); col=np.array([sky_col(t) for t in ys])[:,None,:]
xs=np.linspace(0,1,W); wf=np.clip((xs-.42)/.5,0,1)**1.2*.72  # 흰색 섞는 비율
bg=col*(1-wf[None,:,None])+255*wf[None,:,None]
bg=Image.fromarray(bg.astype('uint8'),'RGB')

src=Image.open(HERE/'assets/gen/building_a_sign.png').convert('RGB')
crop=src.crop((1440,194,2004,1370))   # 간판 쪽 모퉁이(오른쪽 위)
cw,ch=crop.size
# 목적지 사각형(올려다본 각도: 오른쪽 모서리가 짧고 윗변이 오른쪽으로 내려감)
dst=[(-40,120),(760,300),(800,H+40),(-40,H+260)]
def coeffs(dst,src):
    A=[];B=[]
    for (x,y),(u,v) in zip(dst,src):
        A+= [[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]; B+=[u,v]
    return np.linalg.solve(np.array(A,float),np.array(B,float)).tolist()
s=[(0,0),(cw,0),(cw,ch),(0,ch)]
warp=crop.transform((W,H),Image.PERSPECTIVE,coeffs(dst,s),Image.BICUBIC)
mask=Image.new('L',(cw,ch),255).transform((W,H),Image.PERSPECTIVE,coeffs(dst,s),Image.BICUBIC)
mask=mask.filter(ImageFilter.GaussianBlur(1.2))
# 모서리 쪽 그늘(입체감)
g=np.clip((np.arange(W)-520)/280,0,1)*.10
shade=Image.fromarray((np.array(warp,float)*(1-g[None,:,None])).astype('uint8'))
bg.paste(shade,(0,0),mask)
out=HERE/'assets/hero_building.png'; bg.save(out); print(out,bg.size)
