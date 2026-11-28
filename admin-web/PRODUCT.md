# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

- **Primary (now):** the jury of the Estud-IA hackathon (Alcaldía de Medellín) and Prebel's team evaluating the solution in a live demo. The page has to impress them.
- **Primary (after the demo):** Prebel's Gestión Humana (HR) staff, who maintain the questions and answers that the WhatsApp chatbot uses to reply to employees. They work at a desk, are not technical, and need the page to feel fluid in daily use.

## Product Purpose

A web page where Gestión Humana manages the chatbot's knowledge base: view, search, add, edit and delete question/answer pairs, import them in bulk from Excel/CSV, and export them. Whatever is saved here is what the WhatsApp bot answers with, immediately. Success: the demo audience sees an HR team keeping the bot current without touching code, and HR can actually work in it every day.

## Positioning

The page is not a separate database: it writes straight into the same Qdrant collection (`gestion_humana`) that the n8n WhatsApp bot reads. One record per question, so updates never duplicate. The bot learns the moment HR saves.

## Operating Context

- Part of a larger solution: WhatsApp Business Cloud API → n8n agent (Groq model, Gemini embeddings) → Qdrant Cloud.
- Hosted on Cloudflare Pages (static `public/index.html` + Pages Functions in `functions/api`, logic in `lib/servicio.js`). Free `*.pages.dev` domain.
- HR's real source material comes as documents (PDF/Word) that get converted to Excel with the columns Pregunta | Respuesta | Categoría.

## Capabilities and Constraints

- Functions in place: list with search and category filter, create, edit, delete, Excel/CSV import with a preview (new / updates existing / no change / error), Excel export, template download, cleanup of "fragmentos antiguos" left by the old n8n upload form.
- Duplicate detection normalises the question (accents, case, punctuation).
- No login for now (user decision). Cloudflare Access is the planned option later.
- Import formats: Excel/CSV only for now. Word/PDF with AI extraction is a possible later addition.
- Plain static HTML/CSS/JS, no framework or build step; external scripts only from a CDN (SheetJS today).
- Not published yet: the user is adjusting it before deploy.

## Brand Commitments

- Must feel **completely Prebel's**: no IEB branding anywhere. The IEB tool screenshots the user shared were only examples of how they have used 2.5D/3D before, not a style to copy.
- Use Prebel's official logo (symbol and wordmark SVGs from prebel.com) and Prebel's brand colors.
- Prebel's web font (Acid Grotesk) is not required; a free, similar typeface is fine.
- Requested feel: more technological and visually striking, with 2.5D/3D elements.

## Evidence on Hand

- Brand colors observed on prebel.com: deep blue `#40637D` (logo symbol, headings), blue `#4D85AF`, teal-blue `#30647D`, coral `#F0907E` (main CTA), light cyan `#73C1D7`, sage `#5FA390`, sand `#E3DED8`, slate text `#55606B`, white and black.
- Logo files on prebel.com: `prebel-logosimbolo-blue.svg`, `prebel-logo-white.svg`, `prebel-the-beauty-and-personal-care-partner-logo-white.svg`.
- Brand line from the site: "The Beauty and Personal Care Partner". Prebel S.A.S. BIC, B Corp certified, 85+ years.
- Test content: 50 fictional HR questions in `../documentos_prueba/preguntas_frecuentes_gestion_humana_50.xlsx`. They are not Prebel's official policies and must not be presented as real.

## Product Principles

1. The bot's knowledge is visible: what HR sees is exactly what the bot knows.
2. Nothing breaks or duplicates: every import is previewed and safe to repeat.
3. Non-technical by default: plain Spanish, no jargon, clear next steps.
4. Demo-ready and work-ready: striking in the first viewport, fast and calm once working.

## Accessibility & Inclusion

Spanish-language UI. No specific standard was set; keep WCAG AA contrast and full keyboard use, and respect reduced-motion preferences for the 3D effects.
