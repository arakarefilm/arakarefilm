"""Draws shaft.svg: an endless square shaft, looping forever. Run: python shaft.py

Every floor is the in-between of the one above and the one below: same ratio,
same turn. So moving the whole stack by one floor lands exactly where it began.
"""
W, H = 1280, 440
CX, CY = W / 2, H * 0.47
K = 1.16          # size ratio between floors
TURN = 7.5        # degrees between floors
FLOORS = 40
SECONDS = 3.2     # time to fall one floor
RED, CREAM, BLACK = "#E5482C", "#F1EADB", "#0B0A0E"

outer = 1500      # half-size of the widest floor
floors = []
for i in range(FLOORS):
    s = outer / K**i
    a = -TURN * i
    w = s * 0.016
    floors.append(
        f'<g transform="rotate({a:.3f})">'
        f'<rect x="{-s:.2f}" y="{-s:.2f}" width="{2*s:.2f}" height="{2*s:.2f}" fill="#150d11" stroke="{RED}" stroke-width="{w:.3f}"/>'
        f'<rect x="{-s*.955:.2f}" y="{-s*.955:.2f}" width="{1.91*s:.2f}" height="{1.91*s:.2f}" fill="none" stroke="{CREAM}" '
        f'stroke-opacity=".5" stroke-width="{s*.007:.3f}" stroke-dasharray="{s*.012:.3f} {s*.05:.3f} {s*.03:.3f} {s*.11:.3f}"/>'
        f'</g>')

h = 58            # the one who looks
px, py = CX, CY + 34
person = (f'<g fill="{BLACK}"><circle cx="{px}" cy="{py-h*.9:.1f}" r="{h*.085:.1f}"/>'
          f'<path d="M{px-h*.12:.1f} {py-h*.77:.1f} Q{px} {py-h*.84:.1f} {px+h*.12:.1f} {py-h*.77:.1f} L{px+h*.10:.1f} {py-h*.38:.1f} '
          f'L{px+h*.085:.1f} {py} L{px+h*.02:.1f} {py} L{px} {py-h*.36:.1f} L{px-h*.02:.1f} {py} L{px-h*.085:.1f} {py} L{px-h*.10:.1f} {py-h*.38:.1f}Z"/>'
          f'<path d="M{px-9} {py-1} L{px+9} {py-1} L{px+74} {H} L{px-74} {H}Z"/></g>')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="An endless square shaft turning around a light. One person stands in front of it.">
<style>
.fall{{animation:fall {SECONDS}s linear infinite}}
@keyframes fall{{from{{transform:scale(1) rotate(0deg)}}to{{transform:scale({K}) rotate({TURN}deg)}}}}
.glow{{animation:breathe {SECONDS*2}s ease-in-out infinite;transform-origin:{CX}px {CY}px}}
@keyframes breathe{{50%{{transform:scale(1.09)}}}}
@media (prefers-reduced-motion:reduce){{.fall,.glow{{animation:none}}}}
</style>
<defs>
<radialGradient id="g" gradientUnits="userSpaceOnUse" cx="{CX}" cy="{CY}" r="330">
<stop offset="0" stop-color="#fffaf0"/><stop offset=".11" stop-color="#ffe9cf"/><stop offset=".2" stop-color="#ff8a5a" stop-opacity=".85"/>
<stop offset=".45" stop-color="{RED}" stop-opacity=".34"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>
<radialGradient id="v" gradientUnits="userSpaceOnUse" cx="{CX}" cy="{CY}" r="{W*.56:.0f}" gradientTransform="translate(0 {CY*.25:.1f}) scale(1 .75)">
<stop offset=".3" stop-color="{BLACK}" stop-opacity="0"/><stop offset="1" stop-color="{BLACK}" stop-opacity=".93"/></radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="{BLACK}"/>
<g transform="translate({CX} {CY})"><g class="fall">{"".join(floors)}</g></g>
<rect width="{W}" height="{H}" fill="url(#v)"/>
<circle class="glow" cx="{CX}" cy="{CY}" r="330" fill="url(#g)"/>
{person}
</svg>'''
open("shaft.svg", "w", encoding="utf-8", newline="\n").write(svg)
print(len(svg) // 1024, "KB")
