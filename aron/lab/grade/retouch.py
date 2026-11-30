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
    cv2.fillPoly(m,[np.array([(886,374),(903,358),(1000,343),(1038,338),(1052,365),(1020,384),(940,399),(895,388)],np.int32)],255)
    out=im.astype(np.float32).copy(); ys,xs=np.nonzero(m)
    for x in range(xs.min(),xs.max()+1):
        col=np.nonzero(m[:,x])[0]
        if len(col): yb=col.max()+8; out[col,x]=np.median(im[yb:yb+6,x-2:x+3].reshape(-1,3),axis=0)
    out=out.astype(np.uint8); bl=cv2.GaussianBlur(out,(0,0),2.5)
    mm=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5),np.uint8)),(0,0),3).astype(np.float32)[...,None]/255
    im=(out*(1-mm)+bl*mm).astype(np.uint8); gm=np.maximum(gm,m/255)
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
    soft=cv2.GaussianBlur(im,(0,0),1.0); bmb=cv2.GaussianBlur(bm,(0,0),2)[...,None]
    im=(im*(1-bmb)+soft*bmb).astype(np.uint8); gm=np.maximum(gm,bm)
    im=grain(im,gm,1.5)
    cv2.imwrite(f'kh-{k}-clean.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,93])
for k in ['D','A2']: run(k)
