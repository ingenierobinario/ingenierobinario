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

### MuleSoft y APIs

{a("https://chromewebstore.google.com/detail/fluxmule/imnkaohplcoblbkccemmdbbpbnenhjec", pic("tarjeta-fluxmule", "FluxMule, extensión de Chrome: diseña, edita y despliega aplicaciones MuleSoft desde el navegador, sobre GitHub y Azure DevOps."))}

La mayor parte de mi trabajo con MuleSoft está en repositorios privados de clientes, en otra cuenta de GitHub. Sumando las dos, llevo más de 16.000 contribuciones desde 2021:

{pic("actividad", "Contribuciones en GitHub por año, sumando la cuenta de trabajo para clientes y esta. 2021: 448. 2022: 1.961. 2023: 1.766. 2024: 3.549. 2025: 2.240. 2026: 6.488.")}

<sub>Datos públicos de GitHub de mis dos cuentas, a 27 de diciembre de 2026.</sub>

Lo que he hecho en esta cuenta:

| Año | Proyecto |
| --- | --- |
| 2021 | [Interfaz para la API de Discord](https://github.com/ingenierobinario/github-packages) |
| 2022 | API de vuelos en Mule 4 |
| 2024 | [Shopify Experience API](https://github.com/ingenierobinario/ib-e-shopify), Salesforce System API y su [dominio Mule compartido](https://github.com/ingenierobinario/ingenierobinario-domain) |
| 2026 | FluxMule, nueva versión de la Salesforce System API y la API de vuelos del training |

### Lo que construyo

Los productos de pago no tienen el código abierto, pero así se ven por dentro.

{a("https://colonia.ingenierobinario.com/", pic("tarjeta-colonia", "Colonia, producto de pago: un equipo de agentes de IA que trabaja en tu propio ordenador y no envía nada sin tu sí. Windows, Mac y Linux."))}

{a("https://leadmatch-lab.ingenierobinario.com/business-stack", pic("tarjeta-business-stack", "Business Stack, producto de pago: WhatsApp, Instagram y Facebook en una sola bandeja, con CRM, automatizaciones, publicación en redes y métricas."))}

{a("https://github.com/ingenierobinario/leadmatch-autopost", pic("tarjeta-autopost", "LeadMatch Autopost, producto de pago: genera carruseles con IA y los publica en tus redes a la vez, desde Claude."))}

{pic("tarjeta-gomailer", "GoMailer, en desarrollo: servidor de envío de correo propio en Go, con colas, reintentos, bajas, panel web y MCP.")}

<sub>GoMailer parte de un proyecto abierto (MIT) de Arthav Jain.</sub>

**Código abierto:** [digital-curl](https://github.com/ingenierobinario/digital-curl), pruebas de API con scripts y curl, y [vimeo-mcp](https://github.com/ingenierobinario/vimeo-mcp), un servidor MCP para Vimeo.

### Con qué trabajo

{pic("stack", "MuleSoft, Salesforce, Node.js, TypeScript, PostgreSQL, Docker, Claude y MCP.")}
'''
(pathlib.Path(__file__).resolve().parent.parent / "README.md").write_text(md)
