#!/usr/bin/env python3
"""Genera los SVG de la portada (claro y oscuro). Uso: python3 scripts/generar.py"""
import base64, html, pathlib, re
R = pathlib.Path(__file__).resolve().parent
OUT = R.parent / "assets"
b64 = lambda p: base64.b64encode((R / p).read_bytes()).decode()
FONT = "".join(f"@font-face{{font-family:Inter;font-weight:{w};src:url(data:font/woff2;base64,{b64(f'fuentes/inter-{w}.woff2')}) format('woff2')}}" for w in (400, 600, 800))
icon = lambda n: re.search(r'<path d="([^"]+)"', (R / f"iconos/ic-{n}.svg").read_text()).group(1)
T = {
 "light": dict(bg="#ffffff", line="#d5dbe5", ink="#0b1b33", soft="#4c5a70", blue="#0f62e6", tint="#eaf2ff", amber="#8a5200", amberbg="#fff1d6"),
 "dark":  dict(bg="#0d1626", line="#28374f", ink="#f2f6fc", soft="#a9b7cc", blue="#6aa8ff", tint="#16294a", amber="#ffc45c", amberbg="#3a2a0c"),
}
e = html.escape
def txt(x, y, s, size, color, w=400, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{color}" text-anchor="{anchor}">{e(s)}</text>'
def ico(n, x, y, s, color):
    return f'<path transform="translate({x} {y}) scale({s/24})" fill="{color}" d="{icon(n)}"/>'
def save(name, W, H, title, body):
    for t, c in T.items():
        (OUT / f"{name}-{t}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img"><title>{e(title)}</title>'
            f'<style>{FONT}text{{font-family:Inter,-apple-system,"Segoe UI",sans-serif}}</style>{body(c)}</svg>')

def hero(c):
    b = f'<rect x="1" y="1" width="838" height="358" rx="20" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="2"/>'
    b += f'<clipPath id="f"><rect x="574" y="40" width="226" height="226" rx="113"/></clipPath><image clip-path="url(#f)" x="574" y="40" width="226" height="226" href="data:image/jpeg;base64,{b64("foto.jpg")}"/>'
    b += f'<circle cx="687" cy="153" r="117" fill="none" stroke="{c["blue"]}" stroke-width="4"/>'
    b += txt(40, 68, "@ingenierobinario", 21, c["blue"], 600)
    b += txt(40, 126, "Alexander Deroui", 50, c["ink"], 800)
    b += txt(40, 172, "MuleSoft Developer & Architect", 24, c["ink"], 600)
    b += txt(40, 206, "Fundador de Ingeniero Binario", 22, c["soft"])
    b += txt(40, 237, "y creador de contenido tech", 22, c["soft"])
    for x, n, l in ((40, "+150 mil", "en Instagram"), (232, "+13 mil", "en YouTube"), (406, "+3.000", "alumnos")):
        b += txt(x, 302, n, 32, c["ink"], 800) + txt(x, 330, l, 20, c["soft"])
    return b
save("portada", 840, 360, "Alexander Deroui, @ingenierobinario", hero)

def boton(ic, label, w):
    def f(c):
        b = f'<rect x="1" y="1" width="{w-2}" height="54" rx="14" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="2"/>'
        x = 20
        if ic: b += ico(ic, 20, 17, 22, c["blue"]); x = 54
        return b + txt(x, 35, label, 20, c["ink"], 600)
    return f
for n, ic, l, w in (("instagram", "instagram", "Instagram", 172), ("youtube", "youtube", "YouTube", 158), ("linkedin", "linkedin", "LinkedIn", 158), ("web", None, "Web del training", 198)):
    save(f"red-{n}", w, 56, l, boton(ic, l, w))

def tarjeta(tit, lineas, etiqueta, ambar=False):
    H = 116 + 30 * len(lineas)
    def f(c):
        fg, bg = (c["amber"], c["amberbg"]) if ambar else (c["blue"], c["tint"])
        pw = round(len(etiqueta) * 10.2 + 36)
        b = f'<rect x="1" y="1" width="758" height="{H-2}" rx="18" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="2"/>'
        b += txt(34, 62, tit, 30, c["ink"], 800)
        b += f'<rect class="pill" x="{726-pw}" y="33" width="{pw}" height="38" rx="19" fill="{bg}"/>' + txt(726 - pw / 2, 59, etiqueta, 18, fg, 600, "middle")
        for i, l in enumerate(lineas): b += txt(34, 106 + 30 * i, l, 21, c["soft"])
        return b
    return H, f
for n, *a in (
 ("fde", "Forward Deployed Engineer", ["El ingeniero que entra en la empresa, entiende sus procesos y pone", "la IA a funcionar con los sistemas que ya tiene. Preparo un curso", "en español para llegar ahí desde el backend y la integración."], "Curso en preparación", True),
 ("training", "Training MuleSoft Developer", ["De cero a MuleSoft Developer en español: un proyecto real,", "sesiones en directo, comunidad y preparación de la certificación."], "Formación"),
 ("colonia", "Colonia", ["Un equipo de agentes de IA que trabaja en tu propio ordenador.", "Lee tu correo y tus chats, prepara el día y no envía nada sin tu sí.", "Windows, Mac y Linux."], "Producto de pago"),
 ("business-stack", "Business Stack", ["WhatsApp, Instagram y Facebook en una sola bandeja, con CRM,", "automatizaciones, publicación en redes y métricas.", "Cada cliente, con su propio servidor y su propia base de datos."], "Producto de pago"),
):
    H, f = tarjeta(*a); save(f"tarjeta-{n}", 760, H, a[0], f)

ST = [("mulesoft", "MuleSoft"), ("salesforce", "Salesforce"), ("nodedotjs", "Node.js"), ("typescript", "TypeScript"), ("postgresql", "PostgreSQL"), ("docker", "Docker"), ("claude", "Claude"), ("modelcontextprotocol", "MCP")]
def stack(c):
    b = ""
    for i, (ic, l) in enumerate(ST):
        x, y = (i % 4) * 212, (i // 4) * 76
        b += f'<rect x="{x+1}" y="{y+1}" width="202" height="62" rx="14" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="2"/>' + ico(ic, x + 20, y + 20, 24, c["blue"]) + txt(x + 56, y + 39, l, 20, c["ink"], 600)
    return b
save("stack", 840, 140, "Con qué trabajo", stack)
