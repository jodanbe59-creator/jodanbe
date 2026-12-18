"""공식 로고 SVG(output/svg/365_logo_*.svg) → 고해상도 묶음 output/logo_hires/
각 로고마다 SVG(벡터), PDF(벡터, 일러스트에서 열림), 투명 배경 PNG(가로 4000px)"""
import re,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE=Path(__file__).resolve().parent.parent
src=HERE/'output/svg';out=HERE/'output/logo_hires';out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch()
    for f in sorted(src.glob('365_logo_*.svg')):
        W,H=map(int,re.search(r'viewBox="0 0 (\d+) (\d+)"',f.read_text()).groups())
        shutil.copy(f,out/f.name)
        html=f'<!DOCTYPE html><style>*{{margin:0}}html,body{{background:transparent}}img{{display:block;width:{W}px;height:{H}px}}</style><img src="{f.as_uri()}">'
        tmp=out/'_t.html';tmp.write_text(html)
        sc=4000/W;pg=b.new_page(viewport=dict(width=W,height=H),device_scale_factor=sc);pg.goto(tmp.as_uri())
        pg.screenshot(path=out/f'{f.stem}_4000px.png',omit_background=True);pg.close()
        # PDF: SVG를 인라인으로 넣어 벡터 그대로
        pg=b.new_page();pg.set_content(f'<!DOCTYPE html><style>@page{{size:{W}px {H}px;margin:0}}*{{margin:0}}svg{{display:block;width:{W}px;height:{H}px}}</style>'+f.read_text())
        pg.pdf(path=out/f'{f.stem}.pdf',width=f'{W}px',height=f'{H}px',print_background=False);pg.close()
        tmp.unlink()
    b.close()
print(*sorted(x.name for x in out.iterdir()),sep='\n')
