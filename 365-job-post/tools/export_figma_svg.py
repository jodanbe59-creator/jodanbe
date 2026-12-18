"""채용공고(preview.html, 섹션명 없음)를 피그마에서 바로 고칠 수 있는 SVG로 내보낸다.
- 글자: <text>(Noto Sans KR, 굵기 유지) → 피그마에서 글자 레이어로 열려 바로 수정 가능
- 상자·선·배경: <rect>, 그라데이션: <linearGradient>, 로고: 벡터 그대로, 사진: 이미지로 포함
- 섹션마다 <g id="섹션명">으로 묶어 레이어 이름이 보이게 함
실행: python build.py 다음에 python tools/export_figma_svg.py [시안번호]"""
import sys,re,base64,html
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE=Path(__file__).resolve().parent.parent
ver=sys.argv[1] if len(sys.argv)>1 else '23'
src=(HERE/'preview.html').read_text(encoding='utf-8')
src=re.sub(r'<body class=\w+>','<body class=N>',src)
tmp=HERE/'_figma.html';tmp.write_text(src,encoding='utf-8')
JS=r'''()=>{
const out=[];const css=(e,p)=>getComputedStyle(e,p);
function col(c){if(!c)return null;const m=c.match(/rgba?\(([^)]+)\)/);if(!m)return null;const v=m[1].split(',').map(Number);if(v.length>3&&v[3]===0)return null;return {c:`rgb(${v[0]},${v[1]},${v[2]})`,a:v.length>3?v[3]:1}}
function box(e,sec){const s=css(e),r=e.getBoundingClientRect();if(s.display==='none'||s.visibility==='hidden')return;
 const bg=col(s.backgroundColor);const rad=parseFloat(s.borderTopLeftRadius)||0;
 if(bg&&r.width&&r.height)out.push({k:'rect',sec,x:r.left,y:r.top+scrollY,w:r.width,h:r.height,f:bg,rad});
 const bi=s.backgroundImage;
 if(bi&&bi.startsWith('linear-gradient'))out.push({k:'grad',sec,x:r.left,y:r.top+scrollY,w:r.width,h:r.height,g:bi,rad});
 const u=bi&&bi.match(/url\("?([^")]+)"?\)/);if(u)out.push({k:'img',sec,x:r.left,y:r.top+scrollY,w:r.width,h:r.height,src:u[1]});
 for(const [side,dx,dy,dw,dh] of [['Top',0,0,1,0],['Bottom',0,1,1,0],['Left',0,0,0,1],['Right',1,0,0,1]]){
  const w=parseFloat(s['border'+side+'Width']);const c=col(s['border'+side+'Color']);if(!w||!c||s['border'+side+'Style']==='none'||rad)continue;
  out.push({k:'rect',sec,x:r.left+dx*(r.width-w),y:r.top+scrollY+dy*(r.height-w),w:dw?r.width:w,h:dh?r.height:w,f:c,rad:0})}
 if(rad&&s.borderTopStyle!=='none'&&parseFloat(s.borderTopWidth)){const c=col(s.borderTopColor);if(c)out.push({k:'stroke',sec,x:r.left,y:r.top+scrollY,w:r.width,h:r.height,s:c,sw:parseFloat(s.borderTopWidth),rad})}
 // 가상 요소: 섹션 제목 불릿(빨강·파랑 네모), 목록 점
 if(e.tagName==='S'&&e.parentElement.tagName==='H2'){const b=css(e,'::before').backgroundColor,a=css(e,'::after').backgroundColor;
  out.push({k:'rect',sec,x:r.left,y:r.top+scrollY,w:10,h:10,f:col(b),rad:0});out.push({k:'rect',sec,x:r.left,y:r.bottom+scrollY-10,w:10,h:10,f:col(a),rad:0})}
 if(e.tagName==='LI'){const ps=css(e,'::before');const fs=parseFloat(s.fontSize);const lh=parseFloat(s.lineHeight);
  out.push({k:'text',sec,x:r.left+parseFloat(ps.left||3),y:r.top+scrollY+(lh-fs*1.448)/2+fs*1.16,t:'·',fs,fw:s.fontWeight,c:col(s.color).c,ls:0})}
}
function walk(e,sec){
 if(e.tagName==='SECTION'){sec=e.querySelector('.lab')?.textContent||'section'}
 if(e.classList&&e.classList.contains('lab'))return;
 if(e.tagName==='svg'){const r=e.getBoundingClientRect();out.push({k:'svg',sec,x:r.left,y:r.top+scrollY,w:r.width,h:r.height,src:e.outerHTML});return}
 box(e,sec);
 for(const n of e.childNodes){
  if(n.nodeType===3){const t=n.textContent;if(!t.trim())continue;const s=css(n.parentElement);const fs=parseFloat(s.fontSize);
   let line=null;const rg=document.createRange();
   for(let i=0;i<t.length;i++){rg.setStart(n,i);rg.setEnd(n,i+1);const rs=rg.getClientRects();if(!rs.length)continue;const q=rs[0];
    if(!line||Math.abs(q.top-line.top)>2){if(line)out.push(line);line={k:'text',sec,x:q.left,top:q.top,y:q.bottom+scrollY-fs*0.288,t:'',fs,fw:s.fontWeight,c:col(s.color).c,ls:parseFloat(s.letterSpacing)||0}}
    line.t+=t[i]}
   if(line){line.t=line.t.replace(/\s+$/,'');line.x+=0;out.push(line)}}
  else if(n.nodeType===1)walk(n,sec)}}
walk(document.body,'');return out}'''
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport=dict(width=850,height=3500));pg.goto(tmp.as_uri());pg.evaluate('document.fonts.ready.then(()=>1)');pg.wait_for_timeout(300)
    items=pg.evaluate(JS);b.close()
tmp.unlink()
defs=[];groups={};order=[];gi=0
def g(sec):
    if sec not in groups:groups[sec]=[];order.append(sec)
    return groups[sec]
for it in items:
    k=it['k'];L=g(it['sec'].strip() or '배경')
    if k=='rect' and it.get('f'):
        f=it['f'];L.append(f'<rect x="{it["x"]:.2f}" y="{it["y"]:.2f}" width="{it["w"]:.2f}" height="{it["h"]:.2f}"'+(f' rx="{it["rad"]}"' if it['rad'] else '')+f' fill="{f["c"]}"'+(f' fill-opacity="{f["a"]}"' if f['a']<1 else '')+'/>')
    elif k=='stroke':
        sw=it['sw'];L.append(f'<rect x="{it["x"]+sw/2:.2f}" y="{it["y"]+sw/2:.2f}" width="{it["w"]-sw:.2f}" height="{it["h"]-sw:.2f}" rx="{it["rad"]}" fill="none" stroke="{it["s"]["c"]}"'+(f' stroke-opacity="{it["s"]["a"]:.2f}"' if it['s']['a']<1 else '')+f' stroke-width="{sw}"/>')
    elif k=='grad':
        cs=re.findall(r'rgba?\([^)]*\)',it['g']);gi+=1
        stops=''.join(f'<stop offset="{i/(len(cs)-1):.3f}" stop-color="{c}"/>' for i,c in enumerate(cs))
        defs.append(f'<linearGradient id="gr{gi}" x1="0" y1="0" x2="0" y2="1">{stops}</linearGradient>')
        L.append(f'<rect x="{it["x"]:.2f}" y="{it["y"]:.2f}" width="{it["w"]:.2f}" height="{it["h"]:.2f}" fill="url(#gr{gi})"/>')
    elif k=='img':
        f=HERE/it['src'].split('365-job-post/')[-1].replace('file://','')
        data=base64.b64encode(f.read_bytes()).decode()
        L.append(f'<image x="{it["x"]:.2f}" y="{it["y"]:.2f}" width="{it["w"]:.2f}" height="{it["h"]:.2f}" preserveAspectRatio="none" xlink:href="data:image/png;base64,{data}"/>')
    elif k=='svg':
        s=it['src'];s=re.sub(r'^<svg\b',f'<svg x="{it["x"]:.2f}" y="{it["y"]:.2f}" width="{it["w"]:.2f}" height="{it["h"]:.2f}"',s,count=1)
        L.append(s)
    elif k=='text':
        ls=f' letter-spacing="{it["ls"]}"' if it['ls'] else ''
        L.append(f'<text x="{it["x"]:.2f}" y="{it["y"]:.2f}" font-family="Noto Sans KR" font-weight="{it["fw"]}" font-size="{it["fs"]}" fill="{it["c"]}"{ls} xml:space="preserve">{html.escape(it["t"])}</text>')
body=''.join(f'<g id="{html.escape(re.sub(r"^[①-⑳] ","",s))}">'+''.join(groups[s])+'</g>' for s in order)
svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="850" height="3500" viewBox="0 0 850 3500"><defs>{"".join(defs)}</defs><rect width="850" height="3500" fill="#fff"/>{body}</svg>'
out=HERE/f'output/365서울대한정형외과_채용공고_시안{ver}_피그마용.svg';out.write_text(svg,encoding='utf-8')
print(out.name,len(items),'items',sum(1 for i in items if i['k']=='text'),'text lines',round(len(svg)/1e6,2),'MB')
