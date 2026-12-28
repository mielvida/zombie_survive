import math,json,re,random
src=open('icons2.py',encoding='utf-8').read()
exec(src.split("\nDEFS=(")[0])
random.seed(7)
def splat(cx,cy,r,n=7,col='#4a0606'):
    o=f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*.8:.1f}" fill="{col}" opacity=".85" stroke="none" transform="rotate({random.randint(0,180)} {cx} {cy})"/>'
    for i in range(n):
        a=random.uniform(0,6.28);d=random.uniform(r*.9,r*2.6);rr=random.uniform(r*.12,r*.35)
        o+=f'<circle cx="{cx+math.cos(a)*d:.1f}" cy="{cy+math.sin(a)*d:.1f}" r="{rr:.1f}" fill="{col}" opacity=".85" stroke="none"/>'
    return f'<g filter="url(#wet)">{o}</g>'
def scratches(n,x0,y0,x1,y1):
    o=''
    for i in range(n):
        x=random.uniform(x0,x1);y=random.uniform(y0,y1);l=random.uniform(2,5);a=random.uniform(-.6,.6)
        o+=f'<path d="M{x:.1f} {y:.1f} l{l*math.cos(a):.1f} {l*math.sin(a):.1f}" stroke="#c8c0b0" stroke-width=".4" opacity=".35"/>'
    return o
# ---- 다시 그림: 화염 지대 = 불탄 땅 + 갈라진 틈 + 실제 불길 + 연기 ----
cr=''.join(f'<path d="M32 46 L{32+math.cos(a)*r1:.1f} {46+math.sin(a)*r1*.38:.1f} L{32+math.cos(a+.15)*r2:.1f} {46+math.sin(a+.15)*r2*.38:.1f}" fill="none" stroke="#ff8a2a" stroke-width="1.3" opacity=".9"/>' for a,r1,r2 in [(i*0.9+.3,14,25) for i in range(7)])
I['aura']=('<ellipse cx="32" cy="47" rx="29" ry="11" fill="#140c08" stroke="none"/>'
 '<ellipse cx="32" cy="46" rx="26" ry="9.5" fill="url(#gFr)" opacity=".55" stroke="none"/>'
 f'<g filter="url(#glow)">{cr}</g>'
 '<g opacity=".55" stroke="none">'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#3a3632"/>' for x,y,rx,ry in ((26,14,9,6),(38,10,8,5),(32,6,7,4),(44,18,6,4)))+'</g>'
 +flame(20,47,20,7)+flame(44,48,24,8)+flame(32,50,32,11)+flame(32,50,18,6,'gFi')+flame(13,46,11,4)+flame(52,45,13,4)
 +''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffb050" stroke="none" opacity=".8"/>' for x,y,r in ((18,26,.8),(46,22,.7),(36,16,.6),(24,20,.6))))
# ---- 다시 그림: 번개 = 먹구름 + 가는 갈래 번개 + 빗줄기 ----
cloud=''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#gCl)"/>' for x,y,rx,ry in ((16,20,11,8),(28,14,13,10),(42,16,12,9),(52,22,9,7),(34,24,20,8)))
bolt='M33 26 L28 36 L33 36 L25 50 L31 49 L23 62'
I['lightning']=(cloud
 +''.join(f'<path d="M{x} {y} l-2 6" stroke="#8a9aaa" stroke-width=".7" opacity=".5"/>' for x,y in ((12,32),(18,36),(44,33),(50,38),(56,31),(40,40),(14,44)))
 +f'<g filter="url(#glow)"><path d="{bolt}" fill="none" stroke="#c8d8ff" stroke-width="3.2" opacity=".7"/><path d="M28 36 L20 42 L18 48" fill="none" stroke="#c8d8ff" stroke-width="1.6" opacity=".6"/><path d="M31 49 L38 55" fill="none" stroke="#c8d8ff" stroke-width="1.4" opacity=".6"/></g>'
 f'<path d="{bolt}" fill="none" stroke="#ffffff" stroke-width="1.3"/>')
# ---- 핏자국/긁힘 추가 ----
I['rifle']+=splat(24,38,2.2)+scratches(6,16,20,44,30)
I['shotgun']+=splat(40,24,2)+scratches(5,18,22,46,30)
I['blades']+=splat(52,14,2.4)+splat(18,50,1.6)
I['grenade']+=scratches(8,16,26,42,52)+splat(38,50,1.6)
I['armor']+=splat(40,34,2.6)+scratches(8,20,23,44,40)
I['spd']+=splat(46,44,2)
I['heal']+=splat(16,40,2)+scratches(6,10,30,54,54)
I['kb']+=scratches(5,10,24,30,40)
I['magnet']+=scratches(8,14,30,50,50)
I['crit']+=splat(48,50,2)
I['might']+=scratches(4,26,30,36,48)
DEFS=src.split("\nDEFS=(")[1].split("\njs=")[0]
DEFS=eval("("+DEFS)
extra=('<linearGradient id="gCl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a6068"/><stop offset="1" stop-color="#1a1d22"/></linearGradient>'
 # 거친 질감: 미세 노이즈 + 큰 얼룩(녹/때)을 곱해서 입히고 채도를 낮춘다
 '<filter id="grit" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB">'
 '<feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="4" result="n1"/>'
 '<feColorMatrix in="n1" type="matrix" values="0 0 0 0 .78 0 0 0 0 .74 0 0 0 0 .7 1.3 0 0 0 -.4" result="n1c"/>'
 '<feTurbulence type="fractalNoise" baseFrequency=".07" numOctaves="3" seed="9" result="n2"/>'
 '<feColorMatrix in="n2" type="matrix" values="0 0 0 0 .42 0 0 0 0 .26 0 0 0 0 .14 2.2 0 0 0 -1.15" result="rust"/>'
 '<feComposite in="n1c" in2="SourceAlpha" operator="in" result="g1"/>'
 '<feComposite in="rust" in2="SourceAlpha" operator="in" result="g2"/>'
 '<feBlend in="SourceGraphic" in2="g1" mode="multiply" result="b1"/>'
 '<feBlend in="b1" in2="g2" mode="multiply" result="b2"/>'
 '<feColorMatrix in="b2" type="saturate" values=".72" result="b3"/>'
 '<feComposite in="b3" in2="SourceAlpha" operator="in"/>'
 '</filter>'
 '<filter id="wet" x="-50%" y="-50%" width="200%" height="200%"><feTurbulence type="fractalNoise" baseFrequency=".6" numOctaves="2" seed="2" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="2.2"/></filter>'
 '<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
DEFS=DEFS.replace('</defs></svg>',extra+'</defs></svg>')
js='const ICON='+json.dumps(I,ensure_ascii=False)+';\nconst ic=k=>`<svg viewBox="0 0 64 64" aria-hidden="true"><g filter="url(#grit)"><g stroke="#05070a" stroke-opacity=".75" stroke-width=".8" stroke-linejoin="round" stroke-linecap="round">${ICON[k]}</g></g></svg>`;'
open('icons.js','w',encoding='utf-8').write(js);open('defs.html','w',encoding='utf-8').write(DEFS)
g='<!DOCTYPE html><meta charset="utf-8"><body style="background:#0b0e15;margin:0">'+DEFS+'<div id=g style="display:grid;grid-template-columns:repeat(5,170px);gap:10px;padding:10px"></div><script>'+js+';document.getElementById("g").innerHTML=Object.keys(ICON).map(k=>`<div style="background:#14171d;border-radius:10px;padding:8px;color:#aaa;font:12px sans-serif">${ic(k)}${k}</div>`).join("")</script><style>svg{width:150px;height:150px;display:block}</style>'
open('C:/vscode/.claude/zombie-preview/icons.html','w',encoding='utf-8').write(g)
print('ok',len(I))
