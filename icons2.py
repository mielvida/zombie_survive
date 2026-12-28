import math,json,re
exec(open('icons.py',encoding='utf-8').read().split("DEFS=(")[0])  # 기존 아이콘(I, flame, star, N) 재사용
# --- 유치한 요소 제거/교체 ---
I['rifle']=I['rifle'].replace('<rect x="27" y="35" width="3" height="7" rx="1" fill="#ff9a3d" stroke="none" opacity=".8"/>','')
I['blades']=I['blades'].replace('stroke="#5fd4ff" stroke-width="2.4" stroke-dasharray="10 7" opacity=".55"','stroke="#8a96a4" stroke-width="1.2" stroke-dasharray="3 5" opacity=".5"').replace('stroke="#bff0ff" stroke-width="3" opacity=".8"','stroke="#c8d0d8" stroke-width="1.6" opacity=".45"')
I['haste']=I['haste'].replace('stroke="#b48cff" stroke-width="3" opacity=".8"','stroke="#7a8490" stroke-width="1.4" opacity=".5"').replace('stroke="#b48cff" stroke-width="3" opacity=".5"','stroke="#7a8490" stroke-width="1.4" opacity=".3"').replace('fill="#b48cff" opacity=".35"','fill="#c8a070" opacity=".18"')
I['armor']=I['armor'].replace('<path d="M11 21 H17 M47 21 H53" stroke="#ffd24a" stroke-width="2" />','')
I['regen']=re.sub(r'<g transform="translate\([^"]*\) scale\([^"]*\)"><path d="M-1\.5 -5[^>]*/></g>','',I['regen'])+'<circle cx="9" cy="47" r="2" fill="#6fae7a" stroke="none" opacity=".8"/>'
I['might']=I['might'].replace('fill="url(#gY)" stroke="none" opacity=".9"','fill="url(#gY)" stroke="none" opacity=".55"').replace('fill="url(#gFr)" stroke="none" opacity=".95"','fill="url(#gFr)" stroke="none" opacity=".6"')
I['grenade']=re.sub(r'<polygon points="30\.0,2\.0[^>]*/><circle cx="30" cy="8" r="1\.6" fill="#fff" stroke="none"/>','',I['grenade'])
I['heal']=I['heal'].replace('fill="url(#gR)"','fill="url(#gO)"').replace('fill="#ffffff"/>','fill="#d6d2c4"/>').replace('stroke="#e0283f"','stroke="#8e1c22"').replace('stroke="#7a0c1c"','stroke="#232a14"')
# 체력: 혈액 팩
I['hp']=('<circle cx="32" cy="5" r="2.6" fill="none" stroke="#9aa4ae" stroke-width="1.6"/>'
 '<rect x="22" y="7" width="20" height="4" rx="1" fill="url(#gK)"/>'
 '<path d="M14 12 Q14 10 16 10 H48 Q50 10 50 12 V44 Q50 50 44 52 H20 Q14 50 14 44Z" fill="#c8d0d6" fill-opacity=".22"/>'
 '<path d="M16 21 H48 V44 Q48 49 43 50 H21 Q16 49 16 44Z" fill="url(#gR)" stroke="none"/>'
 f'<path d="M16 21 H48" stroke="#5a1015" stroke-width="1"/>'
 f'<rect x="22" y="25" width="20" height="13" rx="1" fill="#d2d4cc" opacity=".88" {N}/>'
 '<path d="M25 29 H39 M25 32 H35 M25 35 H37" stroke="#5a5f64" stroke-width=".9"/>'
 f'<path d="M18.5 14 V44" stroke="#fff" stroke-width="1.6" opacity=".28"/>'
 '<rect x="29" y="50" width="6" height="5" rx="1" fill="url(#gM)"/>'
 '<path d="M32 55 V57 C32 62 44 60 50 62" fill="none" stroke="#4a1014" stroke-width="3"/><path d="M32 55 V57 C32 62 44 60 50 62" fill="none" stroke="#8e2a30" stroke-width="1.6"/>')
# 이동속도: 전투화
lace=''.join(f'<path d="M19 {y} L31 {y+3} M19 {y+3} L31 {y}" stroke="#8a7c66" stroke-width="1.1"/>' for y in (12,18,24,30))
I['spd']=(''.join(f'<path d="M{x} {y} H{x+w}" stroke="#8a929c" stroke-width="1.4" opacity="{o}"/>' for x,y,w,o in ((0,24,8,.5),(2,31,7,.35),(0,38,6,.25)))
 +'<path d="M16 8 H34 V34 C40 36 50 38 54 42 C57 44 57 50 56 50 H10 C9 44 12 40 14 36 Z" fill="url(#gT)"/>'
 '<path d="M38 38 C46 39 53 41 55 45 V50 H40 Z" fill="#20160f"/>'
 '<rect x="15" y="5" width="20" height="5" rx="2" fill="#2a2018"/>'
 +lace+''.join(f'<circle cx="{x}" cy="{y}" r=".9" fill="url(#gM)"/>' for y in (12,18,24,30) for x in (19,31))
 +'<path d="M8 50 H56 C60 50 60 56 56 57 H10 C6 57 6 51 8 50Z" fill="#17191c"/>'
 +''.join(f'<path d="M{x} 57 V54" stroke="#3a3e44" stroke-width="1.4"/>' for x in range(12,56,5))
 +f'<path d="M17 12 V34" stroke="#8a6a50" stroke-width="1.2" opacity=".4"/>')
# ---- 무기 속성 아이콘 ----
I['pierce']=(f'<path d="M3 32 H60" stroke="#c8b890" stroke-width="1.2" stroke-dasharray="4 3" opacity=".5"/>'
 +''.join(f'<rect x="{x-2.5}" y="14" width="5" height="36" rx="1" fill="url(#gM)"/><circle cx="{x}" cy="32" r="2.6" fill="#0c0e11" {N}/><path d="M{x-1.6} 29.4 L{x+2.2} 27 M{x+1.8} 34.4 L{x+3} 37" stroke="#2a3038" stroke-width=".8"/>' for x in (18,31,44))
 +'<g transform="translate(48 32)"><path d="M0 -3.4 H8 C12 -3.4 15.5 -1.6 17 0 C15.5 1.6 12 3.4 8 3.4 H0Z" fill="url(#gCu)"/></g>')
I['crit']=('<circle cx="32" cy="32" r="24" fill="#0f1216"/><circle cx="32" cy="32" r="24" fill="none" stroke="url(#gM)" stroke-width="3.5"/>'
 '<circle cx="32" cy="32" r="16" fill="none" stroke="#7a828c" stroke-width=".8" opacity=".6"/>'
 '<path d="M32 10 V26 M32 38 V54 M10 32 H26 M38 32 H54" stroke="#c8ccd2" stroke-width="1.2"/>'
 +''.join(f'<circle cx="{32+d}" cy="32" r=".9" fill="#c8ccd2" {N}/><circle cx="32" cy="{32+d}" r=".9" fill="#c8ccd2" {N}/>' for d in (-12,-8,8,12))
 +f'<circle cx="32" cy="32" r="2.2" fill="#c0303a" {N}/><path d="M17 18 A20 20 0 0 1 30 12" stroke="#fff" stroke-width="1.4" opacity=".25" fill="none"/>')
I['burn']=(flame(20,60,44,15)+flame(20,60,26,8,'gFi')
 +'<g transform="rotate(35 32 32)"><rect x="27" y="30" width="11" height="18" rx="1.2" fill="url(#gBr)"/><rect x="25.5" y="47" width="14" height="3.5" rx="1" fill="url(#gBr)"/>'
 '<path d="M27 30 C27 21 30 15 32.5 12 C35 15 38 21 38 30 Z" fill="#7a1e14"/><path d="M27 26 H38" stroke="#d86a20" stroke-width="2"/></g>')
arm=''.join(f'<g transform="rotate({a} 32 32)"><path d="M32 32 V8 M32 15 L26 10 M32 15 L38 10 M32 23 L27 19 M32 23 L37 19" fill="none" stroke="#0e1418" stroke-width="4.2"/><path d="M32 32 V8 M32 15 L26 10 M32 15 L38 10 M32 23 L27 19 M32 23 L37 19" fill="none" stroke="url(#gI)" stroke-width="2.2"/></g>' for a in range(0,360,60))
I['slow']=arm+'<polygon points="32,26 37,29 37,35 32,38 27,35 27,29" fill="#a8c4d4" stroke="#0e1418" stroke-width="1"/>'
I['kb']=(''.join(f'<path d="M{34+i*7} {18-i*3} Q{44+i*7} 32 {34+i*7} {46+i*3}" fill="none" stroke="#c8ccd2" stroke-width="{2.6-i*.6}" opacity="{.8-i*.22}"/>' for i in range(3))
 +'<rect x="8" y="22" width="14" height="20" rx="2" fill="url(#gK)"/><rect x="6" y="40" width="18" height="4" rx="1" fill="url(#gBr)"/>'
 '<path d="M22 22 H26 C32 22 34 27 34 32 C34 37 32 42 26 42 H22Z" fill="url(#gM)"/><path d="M24 26 H30" stroke="#fff" stroke-width="1.2" opacity=".4"/>')
I['boom']=(star(32,34,26,12,11,'url(#gFr)',0.1,'stroke="none" opacity=".75"')+star(32,34,15,8,9,'url(#gY)',0.4,'stroke="none" opacity=".55"')
 +''.join(f'<polygon points="{x},{y} {x+4},{y+1} {x+2},{y+4}" fill="#2a2420" transform="rotate({r} {x} {y})"/>' for x,y,r in ((8,10,20),(52,8,60),(56,46,10),(6,50,80),(30,4,0)))
 +'<ellipse cx="32" cy="36" rx="9" ry="7" fill="#2a2622"/><path d="M26 33 L30 36 M38 33 L34 36" stroke="#d07030" stroke-width="1.4"/>')
DEFS=('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
 '<linearGradient id="gM" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d4d9df"/><stop offset=".45" stop-color="#7f8994"/><stop offset="1" stop-color="#2c3239"/></linearGradient>'
 '<linearGradient id="gK" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#474e57"/><stop offset="1" stop-color="#121418"/></linearGradient>'
 '<linearGradient id="gW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7e5434"/><stop offset="1" stop-color="#36200f"/></linearGradient>'
 '<linearGradient id="gO" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6a7448"/><stop offset="1" stop-color="#262c16"/></linearGradient>'
 '<linearGradient id="gV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4e5842"/><stop offset="1" stop-color="#1d2218"/></linearGradient>'
 '<linearGradient id="gR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a2a30"/><stop offset="1" stop-color="#3a080e"/></linearGradient>'
 '<linearGradient id="gY" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0cc"/><stop offset=".45" stop-color="#e8a840"/><stop offset="1" stop-color="#a04e10"/></linearGradient>'
 '<linearGradient id="gB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a8d4ea"/><stop offset="1" stop-color="#28568e"/></linearGradient>'
 '<linearGradient id="gG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8ab894"/><stop offset="1" stop-color="#2a5434"/></linearGradient>'
 '<linearGradient id="gC" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef2f6"/><stop offset=".5" stop-color="#98a8b8"/><stop offset="1" stop-color="#36444f"/></linearGradient>'
 '<linearGradient id="gT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a4636"/><stop offset="1" stop-color="#1e150e"/></linearGradient>'
 '<linearGradient id="gBr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6e5018"/><stop offset=".4" stop-color="#d8c080"/><stop offset="1" stop-color="#7a5818"/></linearGradient>'
 '<linearGradient id="gCu" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a3c16"/><stop offset=".4" stop-color="#e0a878"/><stop offset="1" stop-color="#94441a"/></linearGradient>'
 '<linearGradient id="gI" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8f2f8"/><stop offset="1" stop-color="#7ea4ba"/></linearGradient>'
 '<linearGradient id="gFl" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ffe8b0"/><stop offset=".4" stop-color="#e88a28"/><stop offset="1" stop-color="#a02a0c"/></linearGradient>'
 '<linearGradient id="gFi" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff8e0"/><stop offset="1" stop-color="#f0c060"/></linearGradient>'
 '<radialGradient id="gFr"><stop offset="0" stop-color="#ffe0a0"/><stop offset=".5" stop-color="#d0601a"/><stop offset="1" stop-color="#701000" stop-opacity=".15"/></radialGradient>'
 '<clipPath id="cG"><ellipse cx="30" cy="39" rx="17.5" ry="19.5"/></clipPath>'
 '</defs></svg>')
js='const ICON='+json.dumps(I,ensure_ascii=False)+';\nconst ic=k=>`<svg viewBox="0 0 64 64" aria-hidden="true"><g stroke="#05070a" stroke-opacity=".75" stroke-width=".8" stroke-linejoin="round" stroke-linecap="round">${ICON[k]}</g></svg>`;'
open('icons.js','w',encoding='utf-8').write(js);open('defs.html','w',encoding='utf-8').write(DEFS)
g='<!DOCTYPE html><meta charset="utf-8"><body style="background:#0b0e15;margin:0">'+DEFS+'<div id=g style="display:grid;grid-template-columns:repeat(5,170px);gap:10px;padding:10px"></div><script>'+js+';document.getElementById("g").innerHTML=Object.keys(ICON).map(k=>`<div style="background:#14171d;border-radius:10px;padding:8px;color:#aaa;font:12px sans-serif">${ic(k)}${k}</div>`).join("")</script><style>svg{width:150px;height:150px;display:block}</style>'
open('C:/vscode/.claude/zombie-preview/icons.html','w',encoding='utf-8').write(g)
print('ok',len(I))
