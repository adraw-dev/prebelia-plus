---
version: 1
slug: "public-index-html"
primary_target: "public/index.html"
related_targets: []
---

# Base de conocimiento · Gestión Humana (index.html)

Mode: Operate (a working admin screen), with a demo-grade first viewport: the hackathon jury and Prebel see it live, then HR uses it daily.

Audience and job: Prebel's Gestión Humana keeps the WhatsApp bot's answers current: search, add, edit, delete, import Excel/CSV, export. Every save reaches the bot immediately.

Chosen direction: "El carné del colaborador" fused with the panel discipline of "Consola de operaciones" (team choice; the carné leads). Light (Día) and dark (Noche) themes are both required, with a visible Día/Noche switch.

Memorable moment: the bot's own Prebel ID card hanging from its lanyard in 3D, tilting under the pointer, and flipping to report what it just learned after a save or import.

Unresolved: the free Familjen Grotesk stands in for Acid Grotesk; the Prebel logo comes from prebel.com and still needs Prebel's formal OK before production.

## Direction contract

THESIS: The bot carries its own Prebel carné. The screen is that credential plus the manual it answers from. It refuses the stock admin pattern of a stat-card row over a table.

OWN-WORLD: One tonal ramp derived from Prebel blue #40637D supplies every neutral (light: blue-white ground, white panels; dark: blue-graphite ground, hairline seams). Coral #F0907E has one job: the primary action and the "aprendí" moment. Sage #5FA390 means connected or saved. Familjen Grotesk for UI; JetBrains Mono for the GH-### codes and counts. Category tabs read as manual dividers.

STORY: The visitor sees what the bot knows (count, categories, freshness) on the carné, finds a question, edits it in place in the side panel, saves, and watches the carné confirm it.

FIRST VIEWPORT: Header with the Prebel logo, the page name, the connection state and the Día/Noche switch. Left column (about 400px): the 3D carné on its lanyard over the headline "Lo que el asistente sabe responder." Center: search, Importar, Exportar and the coral "+ Nueva pregunta", category tabs, then a dense list of questions with GH codes. Right: the editor panel for the selected question, with Borrar isolated in outline. Below 1200px the editor becomes a sheet; below 760px the carné shrinks into the header band.

FORM: Grounded candidate 7 of 7 (the employee carné and welcome manual), with the consola challenger's panel layout and isolated destructive action borrowed by team request. seed:270dfa2dbea9d95d

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
