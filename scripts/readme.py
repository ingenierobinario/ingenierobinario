#!/usr/bin/env python3
"""Escribe el README de la portada."""
import pathlib
def pic(n, alt): return f'<picture><source media="(max-width: 600px)" srcset="./assets/{n}-m.svg"><img alt="{alt}" src="./assets/{n}.svg" width="100%"></picture>'
def a(u, p): return f'<a href="{u}">{p}</a>'
WEB = "https://training.ingenierobinario.com/"
NL = WEB + "newsletter"
RED = {
 "instagram": ("https://www.instagram.com/ingenierobinario/", "Instagram: 154 mil seguidores"),
 "tiktok": ("https://www.tiktok.com/@ingenierobinario", "TikTok: 16 mil seguidores"),
 "facebook": ("https://www.facebook.com/ingenierobinario/", "Facebook: 15,5 mil seguidores"),
 "youtube": ("https://www.youtube.com/@ingenierobinario", "YouTube: 13,8 mil suscriptores"),
 "linkedin": ("https://linkedin.com/in/alexander-deroui-villar-66297ba7", "LinkedIn: 2 mil seguidores"),
}
redes = "\n".join(a(u, f'<picture><source media="(max-width: 600px)" srcset="./assets/red-{n}-m.svg"><img alt="{t}" src="./assets/red-{n}.svg"></picture>') for n, (u, t) in RED.items())
md = f'''{pic("portada", "Alexander Deroui, @ingenierobinario. MuleSoft Developer y Architect, fundador de Ingeniero Binario y creador de contenido tech. Más de 200.000 seguidores en mi comunidad, sumando todas las redes.")}

<p align="center">
{redes}
</p>

Soy Alex. Conecto sistemas de grandes empresas con APIs y enseño a hacerlo, en español. Hace unos años trabajaba de noche revisando copias de seguridad, algo que podía hacer una máquina. Lo dejé, acepté ganar menos al principio y me puse a aprender de verdad.

Hoy trabajo en remoto como MuleSoft Developer y Architect, dirijo [Ingeniero Binario]({WEB}) y construyo mis propios productos con IA.

### Hacia dónde voy

{a(NL, pic("fde", "Forward Deployed Engineer, próximo curso: el ingeniero que entra en la empresa, entiende el proceso y conecta la IA a sus sistemas. Avísame cuando abra."))}

### Aprende conmigo

{a(WEB + "training-mulesoft-developer", pic("training", "Training MuleSoft Developer: de cero a MuleSoft Developer en español, con un proyecto real, sesiones en directo, comunidad y preparación de la certificación. Más de 3.000 alumnos."))}

Y gratis: vídeos en [YouTube]({RED["youtube"][0]}), programación y carrera casi a diario en [Instagram]({RED["instagram"][0]}) y lo último en tecnología en la [newsletter]({NL}).

### Lo que construyo

Colonia y Business Stack son productos de pago y su código no está abierto, pero así se ven por dentro.

{a("https://colonia.ingenierobinario.com/", pic("colonia", "Colonia, producto de pago: un equipo de agentes de IA que trabaja en tu propio ordenador y no envía nada sin tu sí. Windows, Mac y Linux."))}

{a("https://leadmatch-lab.ingenierobinario.com/business-stack", pic("business-stack", "Business Stack, producto de pago: WhatsApp, Instagram y Facebook en una sola bandeja, con CRM, automatizaciones, publicación en redes y métricas."))}

{a("https://chromewebstore.google.com/detail/fluxmule/imnkaohplcoblbkccemmdbbpbnenhjec", pic("fluxmule", "FluxMule, extensión de Chrome: diseña, edita y despliega aplicaciones MuleSoft desde el navegador, sobre GitHub y Azure DevOps."))}

**Y también**

- [LeadMatch Autopost](https://github.com/ingenierobinario/leadmatch-autopost): crea carruseles con IA y los publica en tus redes desde Claude. De pago.
- **GoMailer**: servidor de envío de correo propio, en Go. En desarrollo, a partir de un proyecto abierto (MIT) de Arthav Jain.
- [digital-curl](https://github.com/ingenierobinario/digital-curl): pruebas de API con scripts y curl. Código abierto.
- [vimeo-mcp](https://github.com/ingenierobinario/vimeo-mcp): servidor MCP para Vimeo. Código abierto.

### MuleSoft y APIs

La mayor parte de mi trabajo con MuleSoft está en repositorios privados de clientes, en mi cuenta de trabajo. Sumando las dos, llevo más de 16.000 contribuciones desde 2021.

{pic("actividad", "Contribuciones en GitHub por año, sumando la cuenta de trabajo para clientes y esta. 2021: 448. 2022: 1.961. 2023: 1.766. 2024: 3.549. 2025: 2.240. 2026: 6.488.")}

<sub>Datos públicos de GitHub de mis dos cuentas, a 27 de diciembre de 2026. El calendario de este perfil incluye las contribuciones de la cuenta de trabajo de 2021 a 2025, cada una en su día.</sub>

| Año | Proyectos en esta cuenta |
| --- | --- |
| 2021 | [Interfaz para la API de Discord](https://github.com/ingenierobinario/github-packages) |
| 2022 | API de vuelos en Mule 4 |
| 2024 | [Shopify Experience API](https://github.com/ingenierobinario/ib-e-shopify), Salesforce System API y su [dominio Mule compartido](https://github.com/ingenierobinario/ingenierobinario-domain) |
| 2026 | FluxMule, nueva versión de la Salesforce System API y la API de vuelos del training |

### Con qué trabajo

{pic("stack", "MuleSoft, Salesforce, Node.js, TypeScript, PostgreSQL, Docker, Claude y MCP.")}
'''
(pathlib.Path(__file__).resolve().parent.parent / "README.md").write_text(md)
