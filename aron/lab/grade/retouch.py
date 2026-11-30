import cv2, numpy as np
rng=np.random.default_rng(7)
def feather_paste(dst, src_xy, dst_xy, w, h, f=6):
    sx,sy=src_xy; dx,dy=dst_xy
    patch=dst[sy:sy+h, sx:sx+w].astype(np.float32); a=np.ones((h,w),np.float32)
    for i in range(f):
        v=(i+1)/(f+1); a[i,:]*=v; a[h-1-i,:]*=v; a[:,i]*=v; a[:,w-1-i]*=v
    reg=dst[dy:dy+h, dx:dx+w].astype(np.float32); dst[dy:dy+h, dx:dx+w]=(patch*a[...,None]+reg*(1-a[...,None])).astype(np.uint8)
def grain(img,mask,s=1.6):
    n=rng.normal(0,s,img.shape[:2])[...,None]; return np.clip(img.astype(np.float32)+n*mask[...,None],0,255).astype(np.uint8)
def run(k):
    im=cv2.imread(f'kh-{k}-sign.jpg'); H,W=im.shape[:2]; gm=np.zeros((H,W),np.float32)
    # 1 card reader
    feather_paste(im,(780,700),(780,622),46,76)
    # 2 ceiling AC: fill each column from clean ceiling below
    m=np.zeros((H,W),np.uint8)
    cv2.fillPoly(m,[np.array([(886,374),(903,358),(1000,343),(1038,338),(1050,370),(1022,392),(940,403),(895,390)],np.int32)],255)
    cv2.fillPoly(m,[np.array([(990,346),(1000,335),(1046,328),(1049,350),(1040,368),(996,372)],np.int32)],255)   # louver end, top right
    out=im.astype(np.float32).copy(); ys,xs=np.nonzero(m); xl,xr=xs.min()-3,xs.max()+3
    slope=-0.25; src0=im.astype(np.float32)
    for yy,x in zip(ys,xs):                             # every masked pixel: interpolate along its rail-parallel line
        y=yy-slope*(x-xl); yl=int(round(y)); yr=int(round(y+slope*(xr-xl)))
        L=src0[yl-1:yl+2,xl-2:xl+1].reshape(-1,3).mean(0); R=src0[yr-1:yr+2,xr:xr+3].reshape(-1,3).mean(0)
        out[yy,x]=L                                    # extend the clean ceiling to the left along the rail
    orig=im.astype(np.float32); hp=orig-cv2.GaussianBlur(orig,(0,0),3)
    t=np.clip(hp[250:300,950:1050],-5,5); th,tw=t.shape[:2]          # real texture from a flat ceiling patch
    det=np.tile(t,(H//th+1,W//tw+1,1))[:H,:W]
    out=np.clip(out+det*(m[...,None]/255),0,255)
    mm=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2)[...,None]/255
    im=(orig*(1-mm)+out*mm).astype(np.uint8)
    # 3 sticker: slide a clean stretch of rail + ceiling along the rail's own slope (dx -84, dy +21)
    x0,x1,y0,y1=818,862,358,419
    Mt=np.float32([[1,0,-84],[0,1,21]]); shifted=cv2.warpAffine(im,Mt,(W,H),flags=cv2.INTER_LINEAR)
    a=np.zeros((H,W),np.float32); a[y0:y1,x0:x1]=1; a=cv2.GaussianBlur(a,(0,0),1.8)
    im=(im*(1-a[...,None])+shifted*a[...,None]).astype(np.uint8); gm=np.maximum(gm,(a>0.3)*1.0)
    # 4 X-banner behind the right glass: rebuild from the frosted glass to its left (keypad kept)
    bx0,bx1,by0,by1=1406,1502,428,990
    src=im.astype(np.float32)
    box=src[600:690,1462:1502].mean(2); kp=np.zeros((H,W),np.uint8); kp[600:690,1462:1502]=(box<120).astype(np.uint8)*255
    q=src[625:670,1398:1424].mean(2); kp[625:670,1398:1424]=np.maximum(kp[625:670,1398:1424],(q<110).astype(np.uint8)*255)
    kp=cv2.dilate(kp,np.ones((5,5),np.uint8)); keep=kp>0
    prof=np.median(src[:,1372:1398],axis=1)                       # per-row glass colour
    kw=41; pad=np.pad(prof,((kw//2,kw//2),(0,0)),mode="edge"); prof=np.stack([np.median(pad[i:i+kw],axis=0) for i in range(H)])
    prof=cv2.GaussianBlur(prof.reshape(H,1,3).astype(np.float32),(1,0),sigmaX=0.1,sigmaY=6).reshape(H,3)
    edge=cv2.GaussianBlur(src[:,1503:1507].mean(1).reshape(H,1,3).astype(np.float32),(1,0),sigmaX=0.1,sigmaY=4).reshape(H,3)
    xs=np.arange(bx0,bx1); t=np.clip((xs-(bx1-8))/8,0,1)[:,None]
    for y in range(by0,by1):
        row=prof[y][None,:]*(1-t)+edge[y][None,:]*t
        sel=~keep[y,bx0:bx1]; im[y,bx0:bx1][sel]=row[sel].astype(np.uint8)
    # blend the left seam into the original glass
    for i,x in enumerate(range(bx0,bx0+6)):
        w=(i+1)/7; im[by0:by1,x]=(src[by0:by1,x]*(1-w)+im[by0:by1,x].astype(np.float32)*w).astype(np.uint8)
    bm=np.zeros((H,W),np.float32); bm[by0:by1,bx0:bx1]=1; bm[keep]=0
    hp=src-cv2.GaussianBlur(src,(0,0),3); tile=np.clip(hp[720:860,1360:1405],-6,6)
    th,tw=tile.shape[:2]; reps=np.tile(tile,((by1-by0)//th+2,(bx1-bx0)//tw+2,1))[:by1-by0,:bx1-bx0]
    f=im[by0:by1,bx0:bx1].astype(np.float32); f=np.clip(f+reps*bm[by0:by1,bx0:bx1,None],0,255)
    im[by0:by1,bx0:bx1]=f.astype(np.uint8)
    cv2.imwrite(f'kh-{k}-clean.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,93])
for k in ['D','A2']: run(k)
