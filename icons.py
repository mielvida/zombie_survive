import math,json
N='stroke="none"'
def flame(x,b,h,w,g='gFl'):
    return f'<path d="M{x} {b} C{x-w} {b-h*.35} {x-w*.35} {b-h*.7} {x+w*.1} {b-h} C{x+w*.25} {b-h*.6} {x+w} {b-h*.45} {x+w*.55} {b-h*.15} C{x+w*.5} {b-h*.05} {x+w*.3} {b} {x} {b}Z" fill="url(#{g})"/>'
def star(cx,cy,r1,r2,n,fill,rot=0,extra=''):
    pts=[]
    for i in range(n*2):
        a=rot+i*math.pi/n;r=r1 if i%2==0 else r2
        pts.append(f'{cx+math.cos(a)*r:.1f},{cy+math.sin(a)*r:.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" {extra}/>'
I={}
I['rifle']=('<g transform="translate(-5 6) rotate(-14 32 30)">'
 +star(64,27,7,2.5,6,'url(#gY)',0,N)
 +'<path d="M1 25 L15 22 V33 L11 33 L3 37 Q0 37 0 34 Z" fill="url(#gW)"/>'
 '<path d="M15 21 H35 V32 H15 Z" fill="url(#gK)"/>'
 '<path d="M18 32 H24 L21.5 43 Q21 44 19.5 44 H16 Z" fill="url(#gW)"/>'
 '<path d="M26 32 H32 C32 38 34 42 37 46 L31 49 C27.5 44 26 38 26 32 Z" fill="url(#gK)"/>'
 '<rect x="35" y="22" width="15" height="9" rx="2" fill="url(#gK)"/>'
 '<rect x="50" y="24.5" width="10" height="3.4" fill="url(#gM)"/>'
 '<rect x="58" y="23" width="5" height="6.4" rx="1" fill="url(#gK)"/>'
 '<rect x="18" y="13" width="17" height="6" rx="3" fill="url(#gK)"/>'
 '<circle cx="34" cy="16" r="2.6" fill="url(#gB)"/>'
 '<path d="M22 19 V21 M30 19 V21"/>'
 f'<g fill="#8794a6" {N}><rect x="37.5" y="24.5" width="2" height="4" rx=".6"/><rect x="41" y="24.5" width="2" height="4" rx=".6"/><rect x="44.5" y="24.5" width="2" height="4" rx=".6"/><rect x="17" y="23" width="12" height="1.4" rx=".6"/></g>'
 f'<rect x="27" y="35" width="3" height="7" rx="1" fill="#ff9a3d" {N} opacity=".8"/>'
 f'<path d="M3 26 L13 24" stroke="#f0c48c" stroke-width="1.2" opacity=".7"/>'
 '</g>')
I['shotgun']=('<g transform="translate(-6 3) rotate(-12 32 30)">'
 +f'<path d="M62 24 L70 18 L68 25 L72 28 L67 30 L70 36 L62 31Z" fill="url(#gY)" {N}/>'
 '<path d="M1 27 L16 23 V34 L5 39 Q1 39 1 35Z" fill="url(#gW)"/>'
 '<rect x="15" y="22" width="15" height="11" rx="1.5" fill="url(#gK)"/>'
 f'<rect x="19" y="25" width="7" height="3" rx="1" fill="#c9a24a" {N}/>'
 '<path d="M20 33 Q21 39 27 38 L27 33" fill="none"/>'
 '<rect x="30" y="22.5" width="33" height="4.2" rx="1" fill="url(#gM)"/>'
 '<rect x="30" y="27.5" width="28" height="3.4" rx="1" fill="url(#gK)"/>'
 '<rect x="35" y="25.8" width="13" height="7.4" rx="2.4" fill="url(#gW)"/>'
 '<path d="M38 27 V32 M41 27 V32 M44 27 V32" stroke="#5a3010" stroke-width="1"/>'
 '</g>'
 '<g transform="translate(30 44) rotate(-20)"><rect x="0" y="0" width="13" height="6.5" rx="1" fill="url(#gR)"/><rect x="-4" y="-.5" width="4.5" height="7.5" rx="1" fill="url(#gBr)"/></g>'
 '<g transform="translate(40 50) rotate(10)"><rect x="0" y="0" width="13" height="6.5" rx="1" fill="url(#gR)"/><rect x="-4" y="-.5" width="4.5" height="7.5" rx="1" fill="url(#gBr)"/></g>'
 f'<path d="M33 45 L40 42" stroke="#ffd0d0" stroke-width="1" opacity=".7"/>')
bl='<path d="M32 27 C38 15 50 8 61 9 C55 13 47 20 39 31 Z" fill="url(#gC)"/><path d="M36 25 C42 16 50 11 57 10.5" fill="none" stroke="#ffffff" stroke-width="1" opacity=".9"/>'
I['blades']=(f'<circle cx="32" cy="32" r="27" fill="none" stroke="#5fd4ff" stroke-width="2.4" stroke-dasharray="10 7" opacity=".55"/>'
 f'<path d="M8 20 A26 26 0 0 1 20 8" fill="none" stroke="#bff0ff" stroke-width="3" opacity=".8"/><path d="M56 44 A26 26 0 0 1 44 56" fill="none" stroke="#bff0ff" stroke-width="3" opacity=".8"/>'
 +''.join(f'<g transform="rotate({a} 32 32)">{bl}</g>' for a in (0,120,240))
 +'<circle cx="32" cy="32" r="8" fill="url(#gK)"/><circle cx="32" cy="32" r="4.2" fill="url(#gM)"/>'
 +''.join(f'<circle cx="{32+math.cos(math.radians(a))*6.2:.1f}" cy="{32+math.sin(math.radians(a))*6.2:.1f}" r=".9" fill="#c9d3e0" {N}/>' for a in (30,150,270)))
grid=''.join(f'<path d="M8 {y} H52" />' for y in (31,38,45))+''.join(f'<path d="M{x} 18 V60" />' for x in (21,30,39))
I['grenade']=('<ellipse cx="30" cy="39" rx="17.5" ry="19.5" fill="url(#gO)"/>'
 f'<g clip-path="url(#cG)" stroke="#262f12" stroke-width="2.2" opacity=".85">{grid}</g>'
 f'<ellipse cx="23" cy="30" rx="4.5" ry="7" fill="#ffffff" opacity=".28" {N} transform="rotate(20 23 30)"/>'
 '<rect x="23" y="14" width="14" height="8" rx="1.5" fill="url(#gK)"/>'
 '<path d="M36 15 C45 13 49 20 47 36 L43.5 36 C45 23 42 19 35 19.5 Z" fill="url(#gM)"/>'
 '<circle cx="19" cy="13" r="5.5" fill="none" stroke="#0b0d12" stroke-width="4"/><circle cx="19" cy="13" r="5.5" fill="none" stroke="#d6dde6" stroke-width="2"/>'
 '<path d="M23.5 15 L25 17" stroke="#d6dde6" stroke-width="2"/>'
 +star(30,8,6,2,5,'url(#gY)',-math.pi/2,N)+f'<circle cx="30" cy="8" r="1.6" fill="#fff" {N}/>')
I['lightning']=('<path d="M8 27 a8.5 8.5 0 0 1 9-11 a12 12 0 0 1 22-3.5 a9 9 0 0 1 14 8 a7 7 0 0 1 -2 13.5 H13 a7 7 0 0 1 -5-7z" fill="url(#gK)"/>'
 f'<path d="M14 20 a7 7 0 0 1 6-3 M27 11 a10 10 0 0 1 10 1" fill="none" stroke="#8a95a8" stroke-width="1.6" {""}/>'
 '<path d="M34 30 L21 47 H30.5 L25 63 L45 39 H35.5 L41 30 Z" fill="url(#gY)"/>'
 f'<path d="M33 33 L25 44 H31" fill="none" stroke="#ffffff" stroke-width="1.4" opacity=".9"/>'
 '<path d="M21 47 L13 52 L17 53 L10 60" fill="none" stroke="#0b0d12" stroke-width="4"/><path d="M21 47 L13 52 L17 53 L10 60" fill="none" stroke="#ffe04a" stroke-width="2"/>'
 '<path d="M45 39 L52 44 L49 46 L55 52" fill="none" stroke="#0b0d12" stroke-width="3.6"/><path d="M45 39 L52 44 L49 46 L55 52" fill="none" stroke="#fff6a8" stroke-width="1.8"/>'
 +''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6a8" {N}/>' for x,y,r in ((15,40,1.4),(52,30,1.2),(40,56,1.3),(9,48,1))))
fl=[]
for i in range(9):
    a=math.pi+i*math.pi/8  # back half
    fl.append((32+math.cos(a)*25,46+math.sin(a)*9,9,4))
front=[]
for i in range(1,8):
    a=i*math.pi/8
    front.append((32+math.cos(a)*25,46+math.sin(a)*9,16,6))
I['aura']=('<ellipse cx="32" cy="46" rx="27" ry="11" fill="url(#gFr)" opacity=".9" stroke="none"/>'
 +''.join(flame(round(x,1),round(y,1),h,w) for x,y,h,w in fl)
 +'<ellipse cx="32" cy="46" rx="25" ry="9" fill="none" stroke="#ffcf5a" stroke-width="2"/>'
 +''.join(flame(round(x,1),round(y,1),h,w) for x,y,h,w in front)
 +flame(32,30,24,9)+flame(32,30,14,5,'gFi')
 +''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd24a" {N}/>' for x,y,r in ((14,20,1.4),(50,16,1.2),(42,8,1),(22,10,1.1),(56,28,1))))
heart='M32 57 C32 57 6 42 6 22 A13 13 0 0 1 32 15 A13 13 0 0 1 58 22 C58 42 32 57 32 57Z'
I['hp']=(f'<path d="{heart}" fill="url(#gR)"/>'
 f'<path d="{heart}" fill="none" stroke="url(#gM)" stroke-width="3.4" transform="translate(32 34) scale(.86) translate(-32 -34)"/>'
 f'<ellipse cx="19" cy="23" rx="5" ry="8" fill="#fff" opacity=".45" {N} transform="rotate(35 19 23)"/>'
 +''.join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="url(#gM)"/>' for x,y in ((14,20),(50,20),(32,49),(32,21)))
 +'<rect x="40" y="38" width="19" height="19" rx="5" fill="url(#gG)"/>'
 f'<path d="M49.5 42 V53 M44 47.5 H55" stroke="#ffffff" stroke-width="3.2" stroke-linecap="round"/>')
I['spd']=(''.join(f'<path d="M{x} {y} H{x+w}" stroke="#5effc0" stroke-width="3" opacity="{o}"/>' for x,y,w,o in ((1,26,9,.9),(3,33,8,.7),(1,40,7,.5)))
 +'<path d="M16 24 C10 20 6 14 8 10 C12 14 16 16 20 17 C16 13 15 9 17 6 C20 11 24 14 27 16" fill="#f4f7fb"/>'
 '<path d="M12 46 C12 35 15 27 21 24 L31 21 C33 29 41 32 53 35 C59 36.5 60 42 58 46 Z" fill="url(#gT)"/>'
 '<path d="M21 24 L31 21 C32 25 30 27 26 28 Z" fill="#0b5a46"/>'
 '<path d="M30 28 L36 26 M33 31 L39 29 M37 33 L42 31" stroke="#f4f7fb" stroke-width="1.6"/>'
 '<path d="M16 40 L28 33 L26 38 L40 36" fill="none" stroke="#ffe04a" stroke-width="2.4"/>'
 '<path d="M9 46 H58 C62 46 63 51 60 53 H11 C7 53 6 48 9 46Z" fill="#f2f4f7"/>'
 f'<path d="M12 50 H58" stroke="#9aa7b6" stroke-width="1.2"/>')
I['might']=(star(32,34,30,14,9,'url(#gFr)',0.2,'stroke="none" opacity=".95"')+star(32,34,20,10,9,'url(#gY)',0.5,'stroke="none" opacity=".9"')
 +'<g transform="rotate(30 32 32)">'
 '<rect x="25" y="30" width="14" height="22" rx="1.5" fill="url(#gBr)"/>'
 '<rect x="23.5" y="51" width="17" height="4" rx="1" fill="url(#gBr)"/>'
 '<path d="M25 30 C25 19 29 12 32 9 C35 12 39 19 39 30 Z" fill="url(#gCu)"/>'
 f'<rect x="28" y="32" width="3" height="18" rx="1.2" fill="#fff6d0" opacity=".55" {N}/>'
 f'<path d="M29 14 C28 18 27.5 23 27.5 29" stroke="#ffe8c4" stroke-width="1.6" fill="none"/>'
 '</g>')
ticks=''.join(f'<path d="M{32+math.cos(a)*13:.1f} {37+math.sin(a)*13:.1f} L{32+math.cos(a)*15.5:.1f} {37+math.sin(a)*15.5:.1f}" stroke="#e8ecf2" stroke-width="{2 if k%3==0 else 1.1}"/>' for k in range(12) for a in [k*math.pi/6])
I['haste']=('<path d="M10 22 A26 26 0 0 1 20 11" fill="none" stroke="#b48cff" stroke-width="3" opacity=".8"/><path d="M5 32 A27 27 0 0 1 7 24" fill="none" stroke="#b48cff" stroke-width="3" opacity=".5"/>'
 '<rect x="27" y="4" width="10" height="6" rx="2" fill="url(#gM)"/><rect x="30" y="9" width="4" height="6" fill="url(#gK)"/>'
 '<rect x="47" y="13" width="7" height="5" rx="1.5" fill="url(#gM)" transform="rotate(45 50 15)"/>'
 '<circle cx="32" cy="37" r="22" fill="url(#gM)"/><circle cx="32" cy="37" r="18" fill="#141824"/>'
 f'<path d="M32 37 L32 21 A16 16 0 0 1 47 33 Z" fill="#b48cff" opacity=".35" {N}/>'
 +ticks
 +'<path d="M31 38 L35 26 L33 33 L38 31 L33 44 L35 37 Z" fill="url(#gY)"/>'
 '<circle cx="32" cy="37" r="2.2" fill="url(#gM)"/>'
 f'<path d="M18 24 A20 20 0 0 1 28 18" stroke="#fff" stroke-width="2" opacity=".5" fill="none"/>')
gem='<path d="M0 -4 L3 0 L0 4 L-3 0Z" fill="url(#gB)"/>'
I['magnet']=('<path d="M14 20 Q32 -2 50 20" fill="none" stroke="#4f9dff" stroke-width="1.6" stroke-dasharray="3 3" opacity=".8"/>'
 '<path d="M8 22 Q32 -12 56 22" fill="none" stroke="#4f9dff" stroke-width="1.6" stroke-dasharray="3 3" opacity=".5"/>'
 +''.join(f'<g transform="translate({x} {y}) scale({s})">{gem}</g>' for x,y,s in ((32,7,1.3),(20,12,1),(45,11,1.1),(26,2,.8)))
 +'<path d="M12 22 H26 V42 A6 6 0 0 0 38 42 V22 H52 V42 A20 20 0 0 1 12 42 Z" fill="url(#gR)"/>'
 '<rect x="12" y="20" width="14" height="9" rx="1" fill="url(#gM)"/><rect x="38" y="20" width="14" height="9" rx="1" fill="url(#gM)"/>'
 f'<path d="M16 32 V43 A16 16 0 0 0 22 55" stroke="#ffb3b3" stroke-width="2.4" fill="none" opacity=".6"/>')
I['regen']=(''.join(f'<g transform="translate({x} {y}) scale({s})"><path d="M-1.5 -5 H1.5 V-1.5 H5 V1.5 H1.5 V5 H-1.5 V1.5 H-5 V-1.5 H-1.5Z" fill="#5aff8a" stroke="#0b0d12" stroke-width=".8"/></g>' for x,y,s in ((12,12,1.1),(52,48,1),(50,14,.8),(14,52,.7)))
 +'<g transform="rotate(-40 32 32)">'
 '<path d="M2 32 H13" stroke="#dfe6ee" stroke-width="1.6"/>'
 '<rect x="12" y="29" width="6" height="6" rx="1" fill="url(#gM)"/>'
 '<rect x="18" y="25" width="25" height="14" rx="2.5" fill="#dff1ff" opacity=".95"/>'
 f'<rect x="19.5" y="27" width="17" height="10" rx="1.5" fill="url(#gG)" {N}/>'
 '<rect x="36" y="26.5" width="3" height="11" fill="url(#gK)"/>'
 f'<path d="M23 25 V29 M27 25 V28 M31 25 V29 M35 25 V28" stroke="#4a5361" stroke-width="1"/>'
 f'<rect x="20" y="28" width="15" height="2" rx="1" fill="#fff" opacity=".6" {N}/>'
 '<rect x="42" y="22" width="3" height="20" rx="1" fill="url(#gK)"/>'
 '<rect x="45" y="30" width="10" height="4" fill="url(#gM)"/>'
 '<rect x="55" y="25" width="4" height="14" rx="1.5" fill="url(#gK)"/>'
 '</g>')
I['armor']=('<path d="M18 6 H26 C27 13 37 13 38 6 H46 L50 16 L55 21 V54 Q55 59 50 59 H14 Q9 59 9 54 V21 L14 16 Z" fill="url(#gV)"/>'
 '<path d="M14 16 L18 6 M50 16 L46 6" stroke="#0b0d12" stroke-width="1.4"/>'
 '<rect x="19" y="22" width="26" height="19" rx="3.5" fill="url(#gM)"/>'
 f'<circle cx="38" cy="29" r="2.4" fill="#3b444f" {N}/><path d="M38 29 L42 26 M38 29 L41 33 M38 29 L35 26" stroke="#3b444f" stroke-width="1"/>'
 f'<circle cx="25" cy="35" r="1.6" fill="#3b444f" {N}/>'
 f'<path d="M21 25 H33" stroke="#fff" stroke-width="1.6" opacity=".6"/>'
 '<path d="M9 44 H55" stroke="#1f2618" stroke-width="2"/>'
 +''.join(f'<rect x="{x}" y="45" width="11" height="11" rx="1.8" fill="#43502f"/><rect x="{x}" y="45" width="11" height="4" rx="1.2" fill="#56653c"/>' for x in (12,26.5,41))
 +f'<path d="M11 21 H17 M47 21 H53" stroke="#ffd24a" stroke-width="2" {""}/>')
I['heal']=('<path d="M24 20 V13 Q24 10 27 10 H37 Q40 10 40 13 V20" fill="none" stroke="#0b0d12" stroke-width="6"/>'
 '<path d="M24 20 V13 Q24 10 27 10 H37 Q40 10 40 13 V20" fill="none" stroke="url(#gM)" stroke-width="3.4"/>'
 '<rect x="7" y="19" width="50" height="38" rx="6" fill="url(#gR)"/>'
 '<path d="M7 29 H57" stroke="#7a0c1c" stroke-width="1.6"/>'
 '<rect x="13" y="25" width="6" height="7" rx="1.2" fill="url(#gM)"/><rect x="45" y="25" width="6" height="7" rx="1.2" fill="url(#gM)"/>'
 '<rect x="20" y="33" width="24" height="20" rx="3" fill="#ffffff"/>'
 '<path d="M32 36 V50 M25 43 H39" stroke="#e0283f" stroke-width="5" stroke-linecap="round"/>'
 f'<path d="M11 22 H30" stroke="#fff" stroke-width="2" opacity=".5"/>')
DEFS=('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
 '<linearGradient id="gM" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f7fb"/><stop offset=".5" stop-color="#9ba8b7"/><stop offset="1" stop-color="#4a5361"/></linearGradient>'
 '<linearGradient id="gK" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#606b7a"/><stop offset="1" stop-color="#1b1f26"/></linearGradient>'
 '<linearGradient id="gW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0a263"/><stop offset="1" stop-color="#7a4520"/></linearGradient>'
 '<linearGradient id="gO" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a6bb68"/><stop offset="1" stop-color="#3a4720"/></linearGradient>'
 '<linearGradient id="gV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#76855f"/><stop offset="1" stop-color="#2c3424"/></linearGradient>'
 '<linearGradient id="gR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff8a8a"/><stop offset=".5" stop-color="#e8283f"/><stop offset="1" stop-color="#8e0c20"/></linearGradient>'
 '<linearGradient id="gY" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffbe0"/><stop offset=".45" stop-color="#ffd23a"/><stop offset="1" stop-color="#ff8a00"/></linearGradient>'
 '<linearGradient id="gB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d4f1ff"/><stop offset="1" stop-color="#2f7dff"/></linearGradient>'
 '<linearGradient id="gG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b6ffc8"/><stop offset="1" stop-color="#14a046"/></linearGradient>'
 '<linearGradient id="gC" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#8fe6ff"/><stop offset="1" stop-color="#2a7fb8"/></linearGradient>'
 '<linearGradient id="gT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7dffd6"/><stop offset="1" stop-color="#0d8a6b"/></linearGradient>'
 '<linearGradient id="gBr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9a6d1f"/><stop offset=".4" stop-color="#ffe7a0"/><stop offset="1" stop-color="#a8781f"/></linearGradient>'
 '<linearGradient id="gCu" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a8461a"/><stop offset=".4" stop-color="#ffcf9a"/><stop offset="1" stop-color="#b5521c"/></linearGradient>'
 '<linearGradient id="gFl" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff6c0"/><stop offset=".4" stop-color="#ffb030"/><stop offset="1" stop-color="#ff3a10"/></linearGradient>'
 '<linearGradient id="gFi" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#ffe680"/></linearGradient>'
 '<radialGradient id="gFr"><stop offset="0" stop-color="#ffe9a0"/><stop offset=".5" stop-color="#ff7a20"/><stop offset="1" stop-color="#a01000" stop-opacity=".2"/></radialGradient>'
 '<clipPath id="cG"><ellipse cx="30" cy="39" rx="17.5" ry="19.5"/></clipPath>'
 '</defs></svg>')
js='const ICON='+json.dumps(I,ensure_ascii=False)+';\nconst ic=k=>`<svg viewBox="0 0 64 64" aria-hidden="true"><g stroke="#0b0d12" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round">${ICON[k]}</g></svg>`;'
open('icons.js','w',encoding='utf-8').write(js)
open('defs.html','w',encoding='utf-8').write(DEFS)
g='<!DOCTYPE html><meta charset="utf-8"><body style="background:#0b0e15;margin:0">'+DEFS+'<div id=g style="display:grid;grid-template-columns:repeat(5,170px);gap:10px;padding:10px"></div><script>'+js+';document.getElementById("g").innerHTML=Object.keys(ICON).map(k=>`<div style="background:#1a1f2b;border-radius:12px;padding:8px;color:#fff;font:12px sans-serif">${ic(k)}${k}</div>`).join("")</script><style>svg{width:150px;height:150px;display:block}</style>'
open('/c/vscode/.claude/zombie-preview/icons.html'.replace('/c/','C:/'),'w',encoding='utf-8').write(g)
print('ok',len(js))
