#!/usr/bin/env python3
"""Genera los SVG de la portada: cada pieza en escritorio (840 px) y en móvil (-m, 400 px).
Uso: python3 scripts/generar.py && python3 scripts/readme.py"""
import base64, html, pathlib, random, re
R = pathlib.Path(__file__).resolve().parent
OUT = R.parent / "assets"
b64 = lambda p: base64.b64encode((R / p).read_bytes()).decode()
FUENTE = {w: f"@font-face{{font-family:Inter;font-weight:{w};src:url(data:font/woff2;base64,{b64(f'fuentes/inter-{w}.woff2')}) format('woff2')}}" for w in (400, 600, 800)}
icon = lambda n: re.search(r'<path d="([^"]+)"', (R / f"iconos/ic-{n}.svg").read_text()).group(1)

FONDO, PANEL, LINEA = "#070d1b", "#0e1830", "#22335a"
TINTA, SUAVE, AZUL, CIAN, AMBAR = "#f3f7ff", "#aebcd6", "#5aa2ff", "#4fe0ff", "#ffb930"
MOV = """
@keyframes borde{to{stroke-dashoffset:-1000}}
@keyframes flujo{to{stroke-dashoffset:-48}}
@keyframes flota{50%{transform:translateY(-7px)}}
@keyframes parpadeo{0%,91%,97%,100%{transform:scaleY(1)}94%{transform:scaleY(.06)}}
@keyframes mirada{0%,38%,100%{transform:translateX(0)}44%,62%{transform:translateX(5px)}68%,88%{transform:translateX(-4px)}}
@keyframes gira{to{transform:rotate(360deg)}}
@keyframes contra{to{transform:rotate(-360deg)}}
@keyframes suelo{to{transform:translateY(100%)}}
@keyframes cae{from{transform:translateY(-240px)}to{transform:translateY(0)}}
@keyframes pulso{50%{opacity:.35}}
@keyframes onda{0%{transform:scale(.55);opacity:.9}100%{transform:scale(1.25);opacity:0}}
@keyframes sube{from{transform:scaleY(0)}}
@keyframes rueda{from{transform:translateY(0)}}
@keyframes enciende{0%,30%,100%{stroke-opacity:.35}12%{stroke-opacity:1}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""
e = html.escape
def txt(x, y, s, size, color=TINTA, w=400, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{color}" text-anchor="{anchor}"{extra}>{e(s)}</text>'
def ico(n, x, y, s, color=AZUL):
    return f'<path transform="translate({x} {y}) scale({s/24})" fill="{color}" d="{icon(n)}"/>'
def save(name, W, H, title, body):
    pesos = {int(w) for w in re.findall(r'font-weight="(\d+)"', body)}
    usadas = "".join(re.findall(r'animation:\s*([a-z]+)', body)); mov = MOV if usadas else ""
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img"><title>{e(title)}</title>'
        f'<style>{"".join(FUENTE[w] for w in sorted(pesos))}text{{font-family:Inter,-apple-system,"Segoe UI",sans-serif}}{mov}</style>{body}</svg>')
def marco(W, H, color=AZUL, r=22, vuelta=10):
    """Panel con halo de color y un destello que recorre el borde. Devuelve (fondo, borde)."""
    f = (f'<defs><radialGradient id="h" cx="1" cy="0" r="1"><stop stop-color="{color}" stop-opacity=".30"/><stop offset=".7" stop-color="{color}" stop-opacity="0"/></radialGradient>'
         f'<clipPath id="p"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="{r}"/></clipPath></defs>'
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="{r}" fill="{FONDO}"/><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="{r}" fill="url(#h)"/>')
    b = (f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="{r}" fill="none" stroke="{LINEA}" stroke-width="2"/>'
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="{r}" fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round" pathLength="1000" stroke-dasharray="110 890" style="animation:borde {vuelta}s linear infinite"/>')
    return f, b
def pastilla(xder, y, s, color, izq=False, size=17):
    w = round(len(s) * size * .56 + 34); x = xder if izq else xder - w
    return f'<rect x="{x}" y="{y}" width="{w}" height="36" rx="18" fill="{color}" fill-opacity=".14" stroke="{color}" stroke-opacity=".5"/>' + txt(x + w / 2, y + 24, s, size, color, 600, "middle")

# ---------- Portada ----------
def pinguino(cx, cy, k):
    """El pingüino del logo de Ingeniero Binario, en vectorial (lienzo 200x208)."""
    return f'''<g transform="translate({cx-103*k} {cy-104*k}) scale({k})"><g style="animation:flota 6s ease-in-out infinite">
<path d="M103 3C75 3 53 25 53 55V119C45 142 25 168 5 236H200C195 180 165 150 154 122V55C154 25 131 3 103 3Z" fill="#04070f" stroke="{CIAN}" stroke-width="2.4"/>
<path d="M66 40C70 22 84 13 101 12" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="5" stroke-linecap="round"/>
<path d="M63 122C55 150 42 180 30 236H164C152 182 136 150 126 121C108 134 78 135 63 122Z" fill="#f6f9ff"/>
<g style="animation:parpadeo 5.5s infinite;transform-box:fill-box;transform-origin:center"><ellipse cx="69" cy="76" rx="12" ry="19" fill="#fff"/><ellipse cx="114" cy="73" rx="15.5" ry="19.5" fill="#fff"/>
<g style="animation:mirada 9s ease-in-out infinite"><ellipse cx="70" cy="80" rx="7.5" ry="11.5" fill="#04070f"/><ellipse cx="112" cy="78" rx="9" ry="12" fill="#04070f"/><circle cx="72" cy="75" r="2.6" fill="{CIAN}"/><circle cx="115" cy="73" r="3" fill="{CIAN}"/></g></g>
<path d="M55 105C62 98 78 94 84 85C89 79 96 79 101 85C108 93 122 98 130 101C137 106 134 115 128 119C118 129 102 132 88 132C72 132 62 124 57 117C53 113 53 108 55 105Z" fill="#fff" stroke="#04070f" stroke-width="3.5"/>
</g></g>'''
def nucleo(cx, cy, r, orb):
    """Disco con el pingüino, ondas y las redes en órbita."""
    b = f'<defs><radialGradient id="d"><stop stop-color="#2f7dff"/><stop offset=".62" stop-color="#143a8c"/><stop offset="1" stop-color="#0b1a3f"/></radialGradient><clipPath id="dc"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>'
    for i in range(2): b += f'<circle cx="{cx}" cy="{cy}" r="{orb}" fill="none" stroke="{CIAN}" stroke-width="1.5" opacity="0" style="animation:onda 6s linear {-3*i}s infinite;transform-origin:{cx}px {cy}px"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="{orb}" fill="none" stroke="{AZUL}" stroke-opacity=".45" stroke-width="1.5" stroke-dasharray="2 9" stroke-linecap="round"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="{r+13}" fill="none" stroke="{CIAN}" stroke-width="2.5" pathLength="100" stroke-dasharray="22 11 4 13" style="animation:gira 24s linear infinite;transform-origin:{cx}px {cy}px"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#d)"/><g clip-path="url(#dc)">'
    for i in range(-3, 4): b += f'<path d="M{cx-r} {cy+i*r/3.5:.0f}H{cx+r}" stroke="#fff" stroke-opacity=".07"/><path d="M{cx+i*r/3.5:.0f} {cy-r}V{cy+r}" stroke="#fff" stroke-opacity=".07"/>'
    b += pinguino(cx, cy + r * .2, r / 100) + '</g>'
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{AZUL}" stroke-width="2"/>'
    import math
    b += f'<g style="animation:gira 48s linear infinite;transform-origin:{cx}px {cy}px">'
    for i, n in enumerate(("instagram", "tiktok", "facebook", "youtube", "linkedin")):
        a = math.radians(-90 + 72 * i); x, y = round(cx + orb * math.cos(a), 1), round(cy + orb * math.sin(a), 1)
        b += f'<g style="animation:contra 48s linear infinite;transform-origin:{x}px {y}px"><circle cx="{x}" cy="{y}" r="21" fill="{PANEL}" stroke="{AZUL}" stroke-width="1.5"/>{ico(n, x-10, y-10, 20, TINTA)}</g>'
    return b + '</g>'
def suelo(W, H, y0):
    """Rejilla en perspectiva que avanza hacia quien mira."""
    b = f'<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".55"/></linearGradient><mask id="sm"><rect y="{y0}" width="{W}" height="{H-y0}" fill="url(#s)"/></mask></defs><g mask="url(#sm)" stroke="{AZUL}" fill="none">'
    for i in range(-12, 13): b += f'<path d="M{W/2+i*W/40:.0f} {y0}L{W/2+i*W/7:.0f} {H}"/>'
    for i in range(7): b += f'<path d="M0 {y0}H{W}" style="animation:linea 7s linear {-i}s infinite"/>'
    return b + f'</g><style>@keyframes linea{{0%{{transform:translateY(0)}}25%{{transform:translateY({(H-y0)*.08:.0f}px)}}50%{{transform:translateY({(H-y0)*.27:.0f}px)}}75%{{transform:translateY({(H-y0)*.58:.0f}px)}}100%{{transform:translateY({H-y0}px)}}}}</style>'
def binario(xs, H):
    rnd = random.Random(7); b = '<g font-family="monospace">'
    for i, x in enumerate(xs):
        col = "".join(f'<tspan x="{x}" dy="20">{rnd.randint(0,1)}</tspan>' for _ in range(H // 20 + 12))
        b += f'<g style="animation:cae {14+rnd.random()*12:.1f}s linear {-rnd.random()*12:.1f}s infinite"><text y="0" font-size="14" fill="{AZUL}" fill-opacity="{.13+rnd.random()*.2:.2f}" style="font-family:ui-monospace,Menlo,monospace">{col}</text></g>'
    return b + '</g>'
def contador(x, y, size, digitos):
    """Cifra que rueda hasta su valor, como un marcador."""
    paso, alto = size * .655, round(size * 1.2); cur = x
    b = f'<clipPath id="k"><rect x="{x-4}" y="{y-size*.86:.1f}" width="{size*7}" height="{size*1.02:.1f}"/></clipPath><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="{x}" x2="{x+size*4.6:.0f}" y1="0" y2="0"><stop stop-color="#fff"/><stop offset="1" stop-color="{CIAN}"/></linearGradient><g clip-path="url(#k)">'
    for i, d in enumerate(digitos):
        if d.isdigit():
            n = int(d) + 10; col = "".join(f'<tspan x="{cur+paso/2:.1f}" dy="{alto if j else 0}">{j%10}</tspan>' for j in range(n + 1))
            b += f'<g style="transform:translateY({-n*alto}px);animation:rueda {1.6+i*.22:.2f}s cubic-bezier(.15,.8,.2,1) .05s"><text y="{y}" font-size="{size}" font-weight="800" fill="{"#fff" if i<3 else "#bff3ff" if i<5 else "#8debff"}" text-anchor="middle">{col}</text></g>'; cur += paso
        else:
            w = size * (.62 if d == "+" else .3); b += txt(round(cur + w / 2, 1), y, d, size, CIAN if d == "+" else "#dff9ff", 800, "middle"); cur += w
    return b + '</g>'
TIT = "Alexander Deroui, @ingenierobinario"
f, bd = marco(840, 440, "#2f7dff", vuelta=12)
b = f + f'<g clip-path="url(#p)">{suelo(840, 440, 352)}{binario(range(500, 840, 26), 440)}</g>' + nucleo(646, 212, 104, 158)
b += txt(40, 66, "@ingenierobinario", 21, CIAN, 600) + txt(38, 124, "Alexander Deroui", 50, TINTA, 800)
b += txt(40, 168, "MuleSoft Developer & Architect", 24, TINTA, 600) + txt(40, 202, "Fundador de Ingeniero Binario", 21, SUAVE) + txt(40, 231, "y creador de contenido tech", 21, SUAVE)
b += contador(38, 338, 76, "+200.000") + txt(40, 378, "en mi comunidad, sumando todas las redes", 22, TINTA, 600)
save("portada", 840, 440, TIT, b + bd)
f, bd = marco(400, 660, "#2f7dff", vuelta=12)
b = f + f'<g clip-path="url(#p)">{suelo(400, 660, 592)}{binario(range(14, 400, 26), 320)}</g>' + nucleo(200, 176, 88, 134)
b += txt(200, 378, "@ingenierobinario", 20, CIAN, 600, "middle") + txt(200, 424, "Alexander Deroui", 42, TINTA, 800, "middle")
b += txt(200, 460, "MuleSoft Developer & Architect", 21, TINTA, 600, "middle") + txt(200, 490, "y creador de contenido tech", 20, SUAVE, 400, "middle")
b += contador(48, 576, 64, "+200.000") + txt(200, 612, "en mi comunidad, todas las redes", 20, TINTA, 600, "middle")
save("portada-m", 400, 660, TIT, b + bd)

# ---------- Redes (seguidores a 27-dic-2026) ----------
for i, (n, num, l) in enumerate((("instagram", "154 mil", "Instagram"), ("tiktok", "16 mil", "TikTok"), ("facebook", "15,5 mil", "Facebook"), ("youtube", "13,8 mil", "YouTube"), ("linkedin", "2 mil", "LinkedIn"))):
    for suf, w, h, t, xn in (("", 160, 88, 24, 48), ("-m", 134, 78, 20, 40)):
        b = f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="{FONDO}" stroke="{LINEA}" stroke-width="2"/><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="{AZUL}" fill-opacity=".07" stroke="{CIAN}" stroke-opacity=".35" stroke-width="2" style="animation:enciende 7.5s ease-in-out {i*1.5}s infinite"/>'
        save(f"red-{n}{suf}", w, h, f"{l}: {num} seguidores", b + ico(n, 14, 18, t - 2, CIAN) + txt(xn, 38 if not suf else 35, num, t, TINTA, 800) + txt(14, h - 18, l, 18 if not suf else 17, SUAVE))

# ---------- Forward Deployed Engineer ----------
GLIFO = {"empresa": "M4 21V5l8-3v19M12 9l8 3v9M2 21h20M7 8h2M7 12h2M7 16h2M15 14h2M15 18h2", "proceso": "M4 3h6v5H4zM14 16h6v5h-6zM14 3h6v5h-6zM10 5.500h4M17 8v8M7 8v10.500h7", "ia": "M7 7h10v10H7zM10 10h4v4h-4zM9 7V3M15 7V3M9 21v-4M15 21v-4M7 9H3M7 15H3M21 9h-4M21 15h-4"}
PASOS = (("empresa", "Entra en", "la empresa"), ("proceso", "Entiende", "el proceso"), ("ia", "Conecta la IA", "a sus sistemas"))
def paso(x, y, w, h, i):
    g, a, c = PASOS[i]
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{PANEL}" stroke="{AMBAR}" stroke-opacity=".35" stroke-width="2" style="animation:enciende 6s ease-in-out {i*2}s infinite"/>'
            f'<path transform="translate({x+18} {y+h/2-20}) scale(1.667)" d="{GLIFO[g]}" fill="none" stroke="{AMBAR}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>' + txt(x + 74, y + h / 2 - 5, a, 19, TINTA, 600) + txt(x + 74, y + h / 2 + 20, c, 19, TINTA, 600))
cable = lambda d: f'<path d="{d}" stroke="{AMBAR}" stroke-width="3" stroke-linecap="round" stroke-dasharray="1 11" fill="none" style="animation:flujo 1.6s linear infinite"/>'
def cta(x, y, w, s, color, tinta="#1a1200"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="50" rx="25" fill="{color}"/>' + txt(x + w / 2, y + 32, s, 19, tinta, 600, "middle")
FT = "Forward Deployed Engineer"
f, bd = marco(840, 404, AMBAR, vuelta=9)
b = f + pastilla(36, 32, "Próximo curso", AMBAR, True) + txt(36, 118, FT, 42, TINTA, 800)
b += txt(36, 158, "El ingeniero que pone la IA a funcionar dentro de una empresa real.", 21, SUAVE) + txt(36, 188, "Preparo un curso en español para llegar ahí desde el backend.", 21, SUAVE)
for i, x in enumerate((36, 304, 572)): b += paso(x, 216, 232, 88, i)
b += cable("M274 260H298") + cable("M542 260H566") + cta(36, 328, 262, "Avísame cuando abra  →", AMBAR)
save("fde", 840, 404, FT, b + bd)
f, bd = marco(400, 700, AMBAR, vuelta=9)
b = f + pastilla(26, 28, "Próximo curso", AMBAR, True) + txt(26, 112, "Forward Deployed", 36, TINTA, 800) + txt(26, 154, "Engineer", 36, TINTA, 800)
for i, l in enumerate(("El ingeniero que pone la IA a", "funcionar en una empresa real.", "Curso en español en preparación.")): b += txt(26, 194 + 29 * i, l, 20, SUAVE)
for i in range(3): b += paso(26, 280 + 116 * i, 348, 88, i)
b += cable("M200 372V394") + cable("M200 488V510") + cta(26, 624, 348, "Avísame cuando abra  →", AMBAR)
save("fde-m", 400, 700, FT, b + bd)

# ---------- Training ----------
TT, VERDE = "Training MuleSoft Developer", "#3b8bff"
f, bd = marco(840, 212, VERDE)
b = f + ico("mulesoft", 36, 36, 46, CIAN) + txt(100, 70, TT, 32, TINTA, 800) + txt(36, 124, "De cero a MuleSoft Developer en español, con un proyecto", 21, SUAVE) + txt(36, 153, "real, sesiones en directo, comunidad y preparación", 21, SUAVE) + txt(36, 182, "de la certificación.", 21, SUAVE)
b += txt(804, 146, "+3.000", 40, CIAN, 800, "end") + txt(804, 176, "alumnos", 20, TINTA, 600, "end")
save("training", 840, 212, TT, b + bd)
f, bd = marco(400, 330, VERDE)
b = f + ico("mulesoft", 26, 28, 42, CIAN) + txt(26, 112, "Training MuleSoft", 32, TINTA, 800) + txt(26, 150, "Developer", 32, TINTA, 800)
for i, l in enumerate(("De cero a MuleSoft Developer en", "español, con proyecto real y", "sesiones en directo.")): b += txt(26, 188 + 28 * i, l, 20, SUAVE)
b += txt(26, 300, "+3.000", 34, CIAN, 800) + txt(158, 300, "alumnos", 20, TINTA, 600)
save("training-m", 400, 330, TT, b + bd)

# ---------- Productos ----------
def producto(n, tit, etiqueta, color, lineas, lineas_m, logo, alto, alto_m):
    mime = "svg+xml" if logo.endswith("svg") else "png"
    lg = lambda x, y, s: f'<clipPath id="l"><rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s*.26:.0f}"/></clipPath><image clip-path="url(#l)" x="{x}" y="{y}" width="{s}" height="{s}" href="data:image/{mime};base64,{b64("iconos/"+logo)}"/>'
    def ventana(foto, x, y, w, h, H):
        """Captura con barra de ventana que se sale por abajo de la tarjeta."""
        v = f'<g clip-path="url(#p)"><rect x="{x-5}" y="{y-5}" width="{w+10}" height="{H}" rx="19" fill="{color}" fill-opacity=".16"/><clipPath id="v"><rect x="{x}" y="{y}" width="{w}" height="{H}" rx="14"/></clipPath><g clip-path="url(#v)"><rect x="{x}" y="{y}" width="{w}" height="30" fill="#17213a"/>'
        for i in range(3): v += f'<circle cx="{x+20+i*18}" cy="{y+15}" r="5" fill="{color}" fill-opacity="{.95-.3*i:.2f}"/>'
        v += f'<image x="{x}" y="{y+30}" width="{w}" height="{h}" preserveAspectRatio="xMidYMin slice" href="data:image/jpeg;base64,{b64(f"capturas/{foto}.jpg")}"/></g>'
        return v + f'<rect x="{x}" y="{y}" width="{w}" height="{H}" rx="14" fill="none" stroke="{color}" stroke-opacity=".6" stroke-width="2"/></g>'
    y = 118 + 29 * len(lineas); H = y + 30 + alto
    f, bd = marco(840, H, color)
    b = f + lg(36, 30, 54) + txt(108, 68, tit, 34, TINTA, 800) + pastilla(804, 39, etiqueta, color)
    for i, l in enumerate(lineas): b += txt(36, 122 + 29 * i, l, 21, SUAVE)
    save(n, 840, H, tit, b + ventana(n, 36, y, 768, alto, H) + bd)
    y = 170 + 28 * len(lineas_m); H = y + 30 + alto_m
    f, bd = marco(400, H, color)
    b = f + lg(26, 28, 48) + txt(88, 63, tit, 30, TINTA, 800) + pastilla(26, 92, etiqueta, color, True)
    for i, l in enumerate(lineas_m): b += txt(26, 164 + 28 * i, l, 20, SUAVE)
    save(n + "-m", 400, H, tit, b + ventana(n + "-m", 26, y, 348, alto_m, H) + bd)
producto("colonia", "Colonia", "Producto de pago", "#1fd1a0",
    ["Un equipo de agentes de IA que trabaja en tu propio ordenador. Lee tu correo", "y tus chats, prepara el día y no envía nada sin tu sí. Windows, Mac y Linux."],
    ["Un equipo de agentes de IA en tu", "propio ordenador. Prepara el día y", "no envía nada sin tu sí."], "logo-colonia.png", 338, 400)
producto("business-stack", "Business Stack", "Producto de pago", "#f08a5b",
    ["WhatsApp, Instagram y Facebook en una sola bandeja, con CRM, métricas,", "automatizaciones y publicación en redes. Cada cliente, en su servidor."],
    ["WhatsApp, Instagram y Facebook en", "una sola bandeja, con CRM,", "automatizaciones y métricas."], "logo-business-stack.png", 339, 400)
producto("fluxmule", "FluxMule", "Extensión de Chrome", "#4c9dff",
    ["Diseña, edita y despliega aplicaciones MuleSoft desde el navegador,", "sobre GitHub y Azure DevOps."],
    ["Diseña, edita y despliega", "aplicaciones MuleSoft desde el", "navegador."], "logo-fluxmule.svg", 339, 279)

# ---------- Actividad ----------
# Contribuciones que GitHub muestra en público (27-dic-2026): cuenta de trabajo con clientes y esta cuenta.
ACT = [(2021, 436, 12), (2022, 1953, 8), (2023, 1762, 4), (2024, 3507, 42), (2025, 2240, 0), (2026, 1851, 4637)]
TRAB, PROP = "#3b82f6", "#d97706"
def actividad(W, m):
    tope, alto, X = 6500, 230, 26 if m else 36
    base = 392 if m else 352; H = base + 56; f, bd = marco(W, H, AZUL); mil = lambda n: f"{n:,}".replace(",", ".")
    b = f + (txt(X, 58, "Mi actividad en GitHub", 27, TINTA, 800) if m else txt(X, 60, "Mi actividad en GitHub, año a año", 28, TINTA, 800))
    ley = ((X, 86), (X, 114)) if m else ((X, 84), (X + 242, 84))
    for (x, y), k, l in zip(ley, (TRAB, PROP), ("Trabajo para clientes", "Proyectos propios")): b += f'<rect x="{x}" y="{y}" width="16" height="16" rx="4" fill="{k}"/>' + txt(x + 26, y + 14, l, 19, SUAVE)
    p = (W - 2 * X) / 6; an = 38 if m else 68
    b += f'<path d="M{X} {base}H{W-X}" stroke="{LINEA}" stroke-width="2"/>'
    for i, (y, w, o) in enumerate(ACT):
        cx = X + p * (i + .5); x = cx - an / 2; hw, ho = w / tope * alto, o / tope * alto
        r = lambda top, h, k, red: f'<path fill="{k}" d="M{x:.1f} {top+h:.1f}V{top+red:.1f}q0 -{red} {red} -{red}h{an-2*red:.1f}q{red} 0 {red} {red}V{top+h:.1f}z"/>'
        top = base - 1 - hw; barras = r(top, hw, TRAB, 0 if ho > 3 else 4)
        if ho > 3: barras += r(top - 2 - ho, ho, PROP, 4); top -= 2 + ho
        b += f'<g style="animation:sube {.9+i*.16:.2f}s cubic-bezier(.2,.8,.2,1) .05s;transform-origin:0 {base}px">{barras}</g>'
        b += txt(round(cx, 1), round(top - 10, 1), mil(w + o), 17 if m else 20, TINTA, 600, "middle") + txt(round(cx, 1), base + 31, str(y), 17 if m else 19, SUAVE, 400, "middle")
    save("actividad" + ("-m" if m else ""), W, H, "Contribuciones en GitHub por año", b + bd)
actividad(840, False); actividad(400, True)

# ---------- Con qué trabajo ----------
ST = [("mulesoft", "MuleSoft"), ("salesforce", "Salesforce"), ("nodedotjs", "Node.js"), ("typescript", "TypeScript"), ("postgresql", "PostgreSQL"), ("docker", "Docker"), ("claude", "Claude"), ("modelcontextprotocol", "MCP")]
for m, W, cols, an in ((0, 840, 4, 204), (1, 400, 2, 195)):
    b = ""
    for i, (ic, l) in enumerate(ST):
        x, y = (i % cols) * (an + (W - cols * an) / (cols - 1)), (i // cols) * 76
        b += f'<rect x="{x+1:.0f}" y="{y+1}" width="{an-2}" height="62" rx="16" fill="{FONDO}" stroke="{AZUL}" stroke-opacity=".35" stroke-width="2" style="animation:enciende 8s ease-in-out {i}s infinite"/>' + ico(ic, round(x) + 18, y + 20, 24, CIAN) + txt(round(x) + 54, y + 39, l, 20, TINTA, 600)
    save("stack" + ("-m" if m else ""), W, 76 * (8 // cols) - 12, "Con qué trabajo", b)
