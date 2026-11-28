# -*- coding: utf-8 -*-
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, KeepTogether

OUT = sys.argv[1]
DEEP = colors.HexColor("#1F3445"); BRAND = colors.HexColor("#40637D"); CORAL = colors.HexColor("#F0907E")
INK = colors.HexColor("#0F1E28"); INK3 = colors.HexColor("#46607A"); LINE = colors.HexColor("#C6D4DE")
SOFT = colors.HexColor("#EEF3F7"); CORAL_SOFT = colors.HexColor("#FDEBE7"); WARN_SOFT = colors.HexColor("#FFF4DC"); WARN = colors.HexColor("#C98A00")

base = dict(fontName="Helvetica", textColor=INK, leading=13.5, fontSize=9.6)
S = {
    "h1": ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=22, leading=26, textColor=DEEP, spaceAfter=4),
    "lead": ParagraphStyle("lead", fontName="Helvetica", fontSize=11, leading=15.5, textColor=INK3, spaceAfter=10),
    "h2": ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=13.5, leading=17, textColor=DEEP, spaceBefore=12, spaceAfter=6, keepWithNext=1),
    "p": ParagraphStyle("p", **base, spaceAfter=5),
    "cell": ParagraphStyle("cell", **{**base, "fontSize": 8.6, "leading": 11.5}),
    "cellb": ParagraphStyle("cellb", **{**base, "fontName": "Helvetica-Bold", "fontSize": 8.6, "leading": 11.5}),
    "num": ParagraphStyle("num", **{**base, "fontName": "Helvetica-Bold", "fontSize": 8.6, "leading": 11.5, "alignment": 2}),
    "th": ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=8.3, leading=11, textColor=colors.white),
    "big": ParagraphStyle("big", fontName="Helvetica-Bold", fontSize=24, leading=27, textColor=DEEP),
    "bigl": ParagraphStyle("bigl", fontName="Helvetica", fontSize=8.8, leading=11.5, textColor=INK3),
    "small": ParagraphStyle("small", fontName="Helvetica", fontSize=7.8, leading=10.3, textColor=INK3),
    "bul": ParagraphStyle("bul", **base, leftIndent=12, bulletIndent=2, spaceAfter=3),
}
P = lambda t, s="cell": Paragraph(t, S[s])

def tabla(enc, filas, anchos, total=None, numcols=()):
    data = [[P(h, "th") for h in enc]]
    for f in filas:
        data.append([P(c, "num" if j in numcols else ("cellb" if j == 0 else "cell")) for j, c in enumerate(f)])
    st = [("BACKGROUND", (0, 0), (-1, 0), DEEP), ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("LINEBELOW", (0, 1), (-1, -1), .5, LINE), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
          ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6)]
    for i in range(1, len(data)):
        if i % 2 == 0: st.append(("BACKGROUND", (0, i), (-1, i), SOFT))
    if total:
        data.append([P(c, "num" if j in numcols else "cellb") for j, c in enumerate(total)])
        st += [("BACKGROUND", (0, len(data) - 1), (-1, len(data) - 1), CORAL_SOFT), ("LINEABOVE", (0, len(data) - 1), (-1, len(data) - 1), 1, CORAL)]
    t = Table(data, colWidths=anchos, repeatRows=1); t.setStyle(TableStyle(st)); return t

def caja(titulo, items, fondo, borde):
    rows = [[P(f"<b>{titulo}</b>", "p")]] + [[Paragraph(i, S["bul"], bulletText="•")] for i in items]
    t = Table(rows, colWidths=[17.6 * cm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), fondo), ("LINEBEFORE", (0, 0), (0, -1), 3, borde),
                           ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                           ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    return t

def pie(c, doc):
    c.saveState()
    c.setFillColor(DEEP); c.rect(0, letter[1] - .55 * cm, letter[0], .55 * cm, fill=1, stroke=0)
    c.setFillColor(CORAL); c.rect(0, letter[1] - .55 * cm, 3.2 * cm, .55 * cm, fill=1, stroke=0)
    c.setFont("Helvetica", 7.5); c.setFillColor(INK3)
    c.drawString(1.8 * cm, 1.1 * cm, "PrebelIA · Costos de operación · Precios consultados el 27 de noviembre de 2026 · Valores en USD")
    c.drawRightString(letter[0] - 1.8 * cm, 1.1 * cm, f"Página {doc.page}")
    c.restoreState()

doc = BaseDocTemplate(OUT, pagesize=letter, leftMargin=1.8 * cm, rightMargin=1.8 * cm, topMargin=1.7 * cm, bottomMargin=1.8 * cm,
                      title="PrebelIA · Costos de operación", author="Proyecto PrebelIA", subject="Costo mensual estimado en producción")
doc.addPageTemplates([PageTemplate(frames=[Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")], onPage=pie)])
W = doc.width; s = []

s.append(Paragraph("Costos de operación de PrebelIA", S["h1"]))
s.append(Paragraph("Cuánto cuesta al mes tener PrebelIA funcionando en producción para Prebel, por servicio y en total. "
                   "Base: unas <b>50 preguntas al día</b> (≈ 100 mensajes entre colaboradores y el bot), es decir, "
                   "<b>1.500 preguntas al mes</b>. Precios oficiales consultados el 27 de noviembre de 2026, en dólares (USD).", S["lead"]))

def tile(n, l, fondo=SOFT):
    return [P(n, "big"), P(l, "bigl")]
tiles = Table([[P("US$ 9", "big"), P("US$ 22", "big"), P("US$ 75", "big")],
               [P("<b>Económico</b><br/>modelo gpt-6-luna y n8n en un servidor propio", "bigl"),
                P("<b>Recomendado</b><br/>modelo gpt-6.1-terra y n8n en un servidor propio", "bigl"),
                P("<b>Todo gestionado</b><br/>modelo gpt-6.1-terra y n8n Cloud Pro", "bigl")]],
              colWidths=[W / 3] * 3)
tiles.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), SOFT), ("BACKGROUND", (1, 0), (1, -1), CORAL_SOFT),
                           ("LINEAFTER", (0, 0), (1, -1), .5, LINE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("TOPPADDING", (0, 0), (-1, 0), 10), ("BOTTOMPADDING", (0, 1), (-1, 1), 10), ("LEFTPADDING", (0, 0), (-1, -1), 12)]))
s += [tiles, Spacer(1, 4), P("Costo mensual total estimado con 1.500 preguntas al mes. El desglose y los supuestos están en las secciones 1 a 3.", "small"), Spacer(1, 6)]

s.append(caja("Urgente: el modelo actual se apaga el 11 de diciembre de 2026", [
    "OpenAI retira <b>gpt-5-mini</b> el <b>11 de diciembre de 2026</b> (página oficial de deprecaciones). Si no se cambia antes, el bot deja de responder por WhatsApp y por la web.",
    "Su reemplazo oficial es <b>gpt-6.1-terra</b>: más capaz, pero unas 3 veces más caro por pregunta. La opción barata es <b>gpt-6-luna</b>: unas 3 veces más barato que gpt-5-mini.",
    "Acción: en los Flujos 2 y 3 de n8n, cambiar el modelo del nodo de OpenAI y repetir las pruebas de calidad antes de esa fecha.",
], WARN_SOFT, WARN))

s.append(Paragraph("1. Costo por servicio (escenario recomendado)", S["h2"]))
C = [3.3 * cm, 3.9 * cm, 4.6 * cm, 3.6 * cm, W - 15.4 * cm]
s.append(tabla(["Servicio", "Plan", "Precio oficial", "Consumo al mes", "Costo / mes"], [
    ["OpenAI (respuestas)", "gpt-6.1-terra, pago por uso", "US$ 1,00 entrada · US$ 0,05 entrada en caché · US$ 5,00 salida, por millón de tokens",
     "≈ 12 M tokens de entrada y 1,5 M de salida", "US$ 14,51"],
    ["Servidor de n8n", "Servidor virtual (VPS) propio de Prebel, 2 vCPU y 4 GB", "US$ 5 a 10 al mes según proveedor (Hetzner, Hostinger, Contabo)",
     "1 servidor, ejecuciones ilimitadas", "≈ US$ 7,00"],
    ["WhatsApp (Meta)", "Cloud API, número propio de Prebel", "1.000 mensajes de servicio gratis al mes por número; después, tarifa de utilidad de Colombia (≈ US$ 0,0008 por mensaje)",
     "≈ 1.500 respuestas; 500 se cobran", "≈ US$ 0,40"],
    ["Gemini (búsqueda)", "gemini-embedding-001, nivel de pago", "US$ 0,15 por millón de tokens", "≈ 60.000 tokens (2 búsquedas por pregunta)", "≈ US$ 0,01"],
    ["Qdrant Cloud", "Plan gratuito (1 GB RAM, 4 GB disco)", "US$ 0", "110 vectores ≈ 1,4 MB; cabe de sobra", "US$ 0"],
    ["Cloudflare Pages", "Plan gratuito", "US$ 0 (hasta 100.000 solicitudes al día a las funciones)", "≈ 3.000 solicitudes al mes", "US$ 0"],
], C, total=["Total", "", "", "", "≈ US$ 22"], numcols=(4,)))

s.append(Paragraph("2. Escenarios mensuales", S["h2"]))
C2 = [4.4 * cm, (W - 4.4 * cm) / 3, (W - 4.4 * cm) / 3, (W - 4.4 * cm) / 3]
s.append(tabla(["Concepto", "Económico", "Recomendado", "Todo gestionado"], [
    ["Modelo de OpenAI", "gpt-6-luna · US$ 1,48", "gpt-6.1-terra · US$ 14,51", "gpt-6.1-terra · US$ 14,51"],
    ["n8n", "VPS propio · ≈ US$ 7", "VPS propio · ≈ US$ 7", "n8n Cloud Pro · US$ 60"],
    ["WhatsApp", "≈ US$ 0,40", "≈ US$ 0,40", "≈ US$ 0,40"],
    ["Gemini + Qdrant + Cloudflare", "≈ US$ 0,01", "≈ US$ 0,01", "≈ US$ 0,01"],
    ["Total con 1.500 preguntas / mes", "≈ US$ 9", "≈ US$ 22", "≈ US$ 75"],
    ["Total con 3.000 preguntas / mes", "≈ US$ 12", "≈ US$ 38", "≈ US$ 91"],
], C2))
s.append(Spacer(1, 3))
s.append(P("La fila de 3.000 preguntas sirve por si los 100 mensajes diarios fueran solo de colaboradores. n8n Cloud Starter (US$ 24, 2.500 ejecuciones) "
           "puede no alcanzar: los avisos de WhatsApp de \"entregado\" y \"leído\" también activan el flujo y cuentan como ejecuciones.", "small"))

s.append(Paragraph("3. Supuestos del cálculo", S["h2"]))
for b in [
    "<b>Volumen:</b> 50 preguntas al día × 30 días = 1.500 al mes. Si solo se usa en días hábiles (≈ 1.100), los costos variables bajan cerca de un 25 %.",
    "<b>Tokens por pregunta</b> (medidos con los archivos reales): instrucciones del agente ≈ 2.700 tokens; memoria de hasta 10 intercambios; "
    "5 fragmentos de la base ≈ 660 tokens; el agente hace <b>2 llamadas</b> al modelo (decide buscar y luego responde). "
    "Total ≈ <b>8.000 tokens de entrada</b> (unos 3.500 en caché) y ≈ <b>1.000 de salida</b>, incluido el razonamiento.",
    "<b>Costo por pregunta:</b> gpt-6-luna ≈ US$ 0,001 · gpt-5-mini ≈ US$ 0,003 · gpt-6.1-terra ≈ US$ 0,010.",
    "<b>WhatsApp:</b> desde el 1 de octubre de 2026 Meta cobra los mensajes de servicio después de los primeros 1.000 de cada mes. "
    "Cada respuesta del bot cuenta como un mensaje; los mensajes de los colaboradores no se cobran.",
    "<b>Moneda:</b> valores en dólares. Para pesos colombianos, multiplicar por la TRM del día de pago.",
]:
    s.append(Paragraph(b, S["bul"], bulletText="•"))

s.append(Paragraph("4. Costos que no son mensuales o que ya están cubiertos", S["h2"]))
s.append(tabla(["Concepto", "Costo", "Nota"], [
    ["Línea telefónica para WhatsApp", "Costo de una línea móvil o fija", "Un número dedicado de Prebel; no puede estar en uso en la app normal de WhatsApp."],
    ["Verificación del negocio en Meta", "US$ 0", "Trámite en Meta Business Suite con documentos de Prebel."],
    ["Dominio propio (opcional)", "≈ US$ 10 a 15 al año", "Por ejemplo, prebelia.prebel.com.co; también puede usarse un subdominio que Prebel ya tenga."],
    ["Construcción del proyecto", "Ya invertido", "Horas del equipo y suscripción de Claude Code usadas para desarrollar; no son costos de operación."],
    ["Música, QR, fuentes y video", "US$ 0", "Licencias gratuitas (Mixkit, Google Fonts) y QR estático."],
], [4.6 * cm, 4.2 * cm, W - 8.8 * cm]))

s.append(Paragraph("5. Riesgos y recomendaciones", S["h2"]))
for b in [
    "<b>Gemini gratuito no es recomendable con datos de Gestión Humana:</b> en el nivel gratuito, Google puede usar las preguntas para mejorar sus productos y personas pueden revisarlas. "
    "Activar facturación cuesta ≈ US$ 0,01 al mes con este volumen y lo evita.",
    "<b>Qdrant gratuito sirve para producción con este tamaño</b>, pero el clúster se suspende tras 1 semana sin actividad y se borra a las 4 semanas. "
    "Con uso diario no pasa; conviene guardar el Excel como respaldo (ya existe) y revisar el clúster en vacaciones colectivas.",
    "<b>OpenAI:</b> crear la cuenta a nombre de Prebel y poner un tope de gasto mensual (por ejemplo, US$ 30) para evitar sorpresas.",
    "<b>n8n propio:</b> un VPS es lo más económico, pero requiere que alguien lo mantenga (actualizaciones, copias de seguridad, certificado SSL). "
    "Si Prebel no tiene quién lo haga, n8n Cloud evita ese trabajo.",
    "<b>Precio de WhatsApp en pesos:</b> Meta publica la tarifa de Colombia en COP en su tabla oficial; el valor en USD de este documento sale de fuentes secundarias y debe confirmarse en Meta Business Suite.",
]:
    s.append(Paragraph(b, S["bul"], bulletText="•"))

s.append(Paragraph("6. Fuentes consultadas (27 de noviembre de 2026)", S["h2"]))
for f in [
    "OpenAI · precios: developers.openai.com/api/docs/pricing · deprecaciones: developers.openai.com/api/docs/deprecations",
    "Meta · precios de WhatsApp Business Platform: developers.facebook.com/docs/whatsapp/pricing",
    "Google · Gemini Embedding: developers.googleblog.com/gemini-embedding-available-gemini-api · términos: ai.google.dev/gemini-api/terms",
    "Qdrant Cloud: qdrant.tech/cloud · Cloudflare: developers.cloudflare.com/pages/functions/pricing",
    "n8n Cloud y VPS (fuentes secundarias): coworker.ai/blog/n8n-pricing, instapods.com/blog/n8n-pricing, findstack.com/resources/best-vps-for-n8n",
    "Tarifa de WhatsApp en Colombia (fuente secundaria): wsmartsender.com/whatsapp-api-pricing/colombia",
]:
    s.append(Paragraph(f, S["bul"], bulletText="•"))

doc.build(s)
print("ok", OUT)
