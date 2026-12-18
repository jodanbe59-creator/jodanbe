"""시안21~ 아이콘: 주황 선 아이콘(시안22부터 흰 배경용 #dd8a32)(SVG, 64×64) → assets/icons_dark/
흔한 기호로 직접 그린 것이다(다른 사이트 아이콘을 베끼지 않음)."""
from pathlib import Path
HERE=Path(__file__).resolve().parent.parent;out=HERE/'assets/icons_dark';out.mkdir(exist_ok=True)
O='#dd8a32'  # 흰 배경에서 잘 보이게 조금 진한 주황
I={
'calendar':'<rect x="11" y="15" width="42" height="38" rx="5"/><path d="M11 26h42M22 9v11M42 9v11M24 40l5 5 11-11"/>',
'pin':'<path d="M32 55S15 39 15 27a17 17 0 0 1 34 0c0 12-17 28-17 28z"/><circle cx="32" cy="27" r="6"/>',
'phone':'<path d="M23 11h-7a5 5 0 0 0-5 5c0 20 17 37 37 37a5 5 0 0 0 5-5v-7l-10-4-5 5c-7-3-12-8-15-15l5-5z"/>',
'tray':'<path d="M7 41h50l-5 11H12zM17 35l16-22M29 35l16-22M38 35h12"/><circle cx="33" cy="13" r="2"/>',
'bandage':'<g transform="rotate(-38 32 32)"><rect x="6" y="23" width="52" height="18" rx="9"/><rect x="24" y="23" width="16" height="18"/></g><circle cx="30" cy="31" r="1.2" fill="#dd8a32"/><circle cx="34" cy="34" r="1.2" fill="#dd8a32"/>',
'splint':'<path d="M6 27h40a6 6 0 0 1 0 12H6"/><rect x="14" y="21" width="30" height="24" rx="3"/><path d="M22 19v28M36 19v28"/>',
'stetho':'<path d="M17 9v15a10 10 0 0 0 20 0V9M27 34v7a10 10 0 0 0 20 0v-5"/><circle cx="47" cy="31" r="5"/><path d="M14 9h6M34 9h6"/>',
'clock':'<circle cx="32" cy="32" r="21"/><path d="M32 19v13l9 7"/>',
'won':'<circle cx="32" cy="32" r="21"/><path d="M21 22l5 20 6-15 6 15 5-20M18 30h28M18 35h28"/>',
'contract':'<path d="M17 9h21l10 10v36H17z"/><path d="M38 9v10h10M23 30h18M23 38h18M23 46h9"/>',
'shield':'<path d="M32 9l19 7v14c0 12-8 21-19 25-11-4-19-13-19-25V16z"/><path d="M24 32l6 6 11-12"/>',
'coins':'<ellipse cx="30" cy="17" rx="15" ry="6"/><path d="M15 17v9c0 3.3 6.7 6 15 6s15-2.7 15-6v-9M15 26v9c0 3.3 6.7 6 15 6s15-2.7 15-6v-9M15 35v9c0 3.3 6.7 6 15 6 2 0 4-.2 5.7-.5"/><circle cx="46" cy="44" r="9"/><path d="M46 39v10M41 44h10"/>',
'umbrella':'<path d="M10 32a22 22 0 0 1 44 0zM32 32v17a5 5 0 0 1-10 0M32 10V8"/>',
'mail':'<rect x="9" y="17" width="46" height="32" rx="4"/><path d="M10 20l22 16 22-16"/>',
'heart':'<path d="M32 53S9 39 9 24a12 12 0 0 1 23-5 12 12 0 0 1 23 5c0 15-23 29-23 29z"/><path d="M32 25v13M25.5 31.5h13"/>',
'gift':'<rect x="12" y="27" width="40" height="26" rx="2"/><rect x="9" y="19" width="46" height="8" rx="2"/><path d="M32 19v34M32 19c-3-9-15-10-13-2 1 2 6 2 13 2zM32 19c3-9 15-10 13-2-1 2-6 2-13 2z"/>',
'doc':'<path d="M17 9h21l10 10v36H17z"/><path d="M38 9v10h10"/><circle cx="31" cy="35" r="7"/><path d="M36 40l6 6"/>',
'talk':'<path d="M9 13h30a4 4 0 0 1 4 4v14a4 4 0 0 1-4 4H22l-8 7v-7h-5a4 4 0 0 1-4-4V17a4 4 0 0 1 4-4z"/><path d="M47 24h8a4 4 0 0 1 4 4v13a4 4 0 0 1-4 4h-3v6l-7-6H34a4 4 0 0 1-4-4v-2"/>',
'medal':'<circle cx="32" cy="25" r="15"/><path d="M25 25l5 5 9-10M24 38l-5 17 8-4 5 6 0-15M40 38l5 17-8-4-5 6"/>',
}
for k,v in I.items():
    (out/f'{k}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><g fill="none" stroke="{O}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">{v}</g></svg>')
print(len(I))
