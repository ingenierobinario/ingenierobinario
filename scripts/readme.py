#!/usr/bin/env python3
"""Escribe el README de la portada."""
import pathlib
def pic(n, alt, attr='width="100%"'):
    return f'<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/{n}-dark.svg"><img alt="{alt}" src="./assets/{n}-light.svg" {attr}></picture>'
def a(u, p): return f'<a href="{u}">{p}</a>'
IG, YT, LI, WEB = "https://www.instagram.com/ingenierobinario/", "https://www.youtube.com/@ingenierobinario", "https://linkedin.com/in/alexander-deroui-villar-66297ba7", "https://training.ingenierobinario.com/"
NL = WEB + "newsletter"
h = 'height="46"'
md = f'''{pic("portada", "Alexander Deroui, @ingenierobinario. MuleSoft Developer y Architect, fundador de Ingeniero Binario y creador de contenido tech. Más de 150 mil seguidores en Instagram, más de 13 mil en YouTube y más de 3.000 alumnos.")}

<p align="center">
{a(IG, pic("red-instagram", "Instagram", h))}
{a(YT, pic("red-youtube", "YouTube", h))}
{a(LI, pic("red-linkedin", "LinkedIn", h))}
{a(WEB, pic("red-web", "Web del training", h))}
</p>

Soy Alex. Conecto sistemas de grandes empresas con APIs y enseño a hacerlo, en español. Hace unos años trabajaba de noche revisando copias de seguridad, algo que podía hacer una máquina. Lo dejé, acepté ganar menos al principio y me puse a aprender de verdad.

Hoy trabajo en remoto como MuleSoft Developer y Architect, dirijo [Ingeniero Binario]({WEB}) y construyo mis propios productos con IA.

### Hacia dónde voy

{a(NL, pic("tarjeta-fde", "Forward Deployed Engineer: el ingeniero que entra en la empresa, entiende sus procesos y pone la IA a funcionar con los sistemas que ya tiene. Curso en español en preparación."))}

¿Quieres enterarte cuando abra? Lo contaré primero en la [newsletter]({NL}).

### Aprende conmigo

{a(WEB + "training-mulesoft-developer", pic("tarjeta-training", "Training MuleSoft Developer: de cero a MuleSoft Developer en español, con proyecto real, sesiones en directo, comunidad y preparación de la certificación."))}

**Gratis, para empezar hoy**

- [YouTube]({YT}): vídeos de APIs, integración e IA aplicada
- [Instagram]({IG}): programación, carrera y herramientas, casi a diario
- [Newsletter]({NL}): lo último en tecnología, en tu correo

### Lo que construyo

Son productos comerciales, así que su código no está en este GitHub.

{a("https://colonia.ingenierobinario.com/", pic("tarjeta-colonia", "Colonia, producto de pago: un equipo de agentes de IA que trabaja en tu propio ordenador y no envía nada sin tu sí. Windows, Mac y Linux."))}

{a("https://leadmatch-lab.ingenierobinario.com/business-stack", pic("tarjeta-business-stack", "Business Stack, producto de pago: WhatsApp, Instagram y Facebook en una sola bandeja, con CRM, automatizaciones, publicación en redes y métricas."))}

### Con qué trabajo

{pic("stack", "MuleSoft, Salesforce, Node.js, TypeScript, PostgreSQL, Docker, Claude y MCP.")}
'''
(pathlib.Path(__file__).resolve().parent.parent / "README.md").write_text(md)
