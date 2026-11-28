# -*- coding: utf-8 -*-
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                KeepTogether, PageBreak)

OUT = sys.argv[1]
DEEP = colors.HexColor("#1F3445"); BRAND = colors.HexColor("#40637D"); CORAL = colors.HexColor("#F0907E")
INK = colors.HexColor("#0F1E28"); INK3 = colors.HexColor("#46607A"); LINE = colors.HexColor("#C6D4DE")
SOFT = colors.HexColor("#EEF3F7"); CORAL_SOFT = colors.HexColor("#FDEBE7"); OK_SOFT = colors.HexColor("#D9EFE6")

base = dict(fontName="Helvetica", textColor=INK, leading=13.5, fontSize=9.6)
S = {
    "h1": ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=22, leading=26, textColor=DEEP, spaceAfter=4),
    "lead": ParagraphStyle("lead", fontName="Helvetica", fontSize=11, leading=15.5, textColor=INK3, spaceAfter=10),
    "h2": ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=13.5, leading=17, textColor=DEEP, spaceBefore=12, spaceAfter=6),
    "p": ParagraphStyle("p", **base, spaceAfter=5),
    "cell": ParagraphStyle("cell", **{**base, "fontSize": 8.8, "leading": 11.8}),
    "cellb": ParagraphStyle("cellb", **{**base, "fontName": "Helvetica-Bold", "fontSize": 8.8, "leading": 11.8}),
    "th": ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=8.4, leading=11, textColor=colors.white),
    "small": ParagraphStyle("small", fontName="Helvetica", fontSize=8, leading=10.5, textColor=INK3),
    "bul": ParagraphStyle("bul", **base, leftIndent=12, bulletIndent=2, spaceAfter=3),
}

def P(t, s="cell"): return Paragraph(t, S[s])

def tabla(enc, filas, anchos, destacar=None):
    data = [[P(h, "th") for h in enc]] + [[P(c, "cellb" if j == 0 else "cell") for j, c in enumerate(f)] for f in filas]
    t = Table(data, colWidths=anchos, repeatRows=1)
    st = [("BACKGROUND", (0, 0), (-1, 0), DEEP), ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("LINEBELOW", (0, 1), (-1, -1), .5, LINE), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
          ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6)]
    for i in range(1, len(data)):
        if i % 2 == 0: st.append(("BACKGROUND", (0, i), (-1, i), SOFT))
    for i in (destacar or []): st.append(("BACKGROUND", (0, i), (-1, i), CORAL_SOFT))
    t.setStyle(TableStyle(st))
    return t

def caja(titulo, cuerpo, fondo=SOFT, borde=BRAND):
    t = Table([[P(f"<b>{titulo}</b>", "p")], [cuerpo]], colWidths=[17.6 * cm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), fondo), ("LINEBEFORE", (0, 0), (0, -1), 3, borde),
                           ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                           ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    return t

def pie(c, doc):
    c.saveState()
    c.setFillColor(DEEP); c.rect(0, letter[1] - .55 * cm, letter[0], .55 * cm, fill=1, stroke=0)
    c.setFillColor(CORAL); c.rect(0, letter[1] - .55 * cm, 3.2 * cm, .55 * cm, fill=1, stroke=0)
    c.setFont("Helvetica", 7.5); c.setFillColor(INK3)
    c.drawString(1.8 * cm, 1.1 * cm, "PrebelIA · Asistente de Gestión Humana de Prebel · Inventario tecnológico · 27 de noviembre de 2026")
    c.drawRightString(letter[0] - 1.8 * cm, 1.1 * cm, f"Página {doc.page}")
    c.restoreState()

doc = BaseDocTemplate(OUT, pagesize=letter, leftMargin=1.8 * cm, rightMargin=1.8 * cm, topMargin=1.7 * cm, bottomMargin=1.8 * cm,
                      title="PrebelIA · Inventario tecnológico", author="Proyecto PrebelIA", subject="Tecnologías, suscripciones y herramientas")
doc.addPageTemplates([PageTemplate(frames=[Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")], onPage=pie)])
W = doc.width
s = []

s.append(Paragraph("Inventario tecnológico de PrebelIA", S["h1"]))
s.append(Paragraph("Tecnologías, suscripciones y herramientas que usa el asistente de Gestión Humana de Prebel, "
                   "con las decisiones para pasar a producción. Este documento <b>no incluye costos</b>: es la base para "
                   "consultar los precios reales en el siguiente documento.", S["lead"]))

resumen = Table([[P("<b>2</b><br/>canales: WhatsApp y web", "p"), P("<b>110</b><br/>preguntas oficiales en 14 temas", "p"),
                  P("<b>~100</b><br/>mensajes al día esperados", "p"), P("<b>4</b><br/>servicios externos de pago por uso o con plan", "p")]],
                colWidths=[W / 4] * 4)
resumen.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), SOFT), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEAFTER", (0, 0), (2, 0), .5, LINE),
                             ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8), ("LEFTPADDING", (0, 0), (-1, -1), 10)]))
s += [resumen, Spacer(1, 4)]

C3 = [4.4 * cm, 6.4 * cm, W - 10.8 * cm]

s.append(Paragraph("1. Canales por donde habla la gente", S["h2"]))
s.append(tabla(["Herramienta", "Para qué se usa", "Cuenta / plan actual"], [
    ["WhatsApp Business Cloud API (Meta)", "Canal de WhatsApp del bot.",
     "App \"Chatbot GH Prebel\", portafolio \"Prueba Chatbot GH\". <b>Número de prueba de Meta</b> con token permanente del usuario de sistema n8n-bot."],
    ["Chat web (prebelia.pages.dev)", "Canal web y destino del código QR.", "Publicado en Cloudflare (ver sección 4)."],
], C3))

s.append(Paragraph("2. Cerebro: orquestación e inteligencia artificial", S["h2"]))
s.append(tabla(["Herramienta", "Para qué se usa", "Cuenta / plan actual"], [
    ["n8n (instalación propia)", "Corre los flujos del bot: Flujo 2 (WhatsApp) y Flujo 3 (web). El Flujo 1 (formulario) se retiró.",
     "stagingn8n.ieb.co, el <b>servidor de staging de IEB</b>. No es n8n Cloud."],
    ["OpenAI API · gpt-5-mini", "Redacta las respuestas (nodo \"Agente Gestión Humana\", API Responses).",
     "Credencial en n8n \"API_Ejercicios_Evelyn\". Pago por uso."],
    ["Google Gemini API · gemini-embedding-001", "Convierte preguntas y respuestas en vectores (3.072 dimensiones) para buscar en la base.",
     "Llave propia, usada en n8n y en las páginas. Probablemente en el nivel gratuito."],
    ["Groq · gpt-oss-120b (retirado)", "Modelo anterior, ya reemplazado por OpenAI.", "Plan gratuito; se dejó por el límite de 8.000 tokens por minuto."],
], C3))

s.append(Paragraph("3. Base de conocimiento", S["h2"]))
s.append(tabla(["Herramienta", "Para qué se usa", "Cuenta / plan actual"], [
    ["Qdrant Cloud", "Base de datos vectorial con las 110 preguntas y respuestas (colección gestion_humana).",
     "Clúster en AWS us-east-2. Plan por confirmar (probablemente el gratuito)."],
    ["Excel / CSV", "Fuente editable de la base: 110 preguntas, 14 temas y la hoja \"Pendientes Prebel\" (27 dudas).", "Archivo local, sin costo."],
], C3))

s.append(Paragraph("4. Páginas web", S["h2"]))
s.append(tabla(["Herramienta", "Para qué se usa", "Cuenta / plan actual"], [
    ["Cloudflare Pages + Functions", "Aloja el chat web y su servidor (/api/chat y /api/preguntas).",
     "Proyecto prebelia, cuenta desprotz01@gmail.com, plan gratuito y dominio gratis *.pages.dev. La dirección anterior (quantia-chat.pages.dev) redirige a la nueva."],
    ["Página de administración (admin-web)", "Cargar y editar la base en Qdrant.", "<b>No publicada.</b> Solo corre localmente con wrangler."],
    ["Google Fonts", "Tipografías Familjen Grotesk, Nunito y JetBrains Mono.", "Gratis, licencia libre (OFL)."],
], C3))

s.append(Paragraph("5. Herramientas de desarrollo (solo para construir)", S["h2"]))
s.append(tabla(["Herramienta", "Uso"], [
    ["Claude Code (suscripción de Claude)", "Construcción del proyecto: código, instrucciones del agente, base de conocimiento y video."],
    ["Node.js + wrangler (CLI de Cloudflare)", "Probar y publicar las páginas."],
    ["Python + Playwright, numpy, segno, reportlab", "Generar el Excel, el QR, las capturas, el video y este PDF."],
    ["ffmpeg", "Codificar el video y mezclar el audio."],
    ["Chromium (vía Playwright)", "Render del video y capturas de la web real."],
], [6.2 * cm, W - 6.2 * cm]))

s.append(Paragraph("6. Material de lanzamiento", S["h2"]))
s.append(tabla(["Recurso", "Uso", "Licencia"], [
    ["Música Mixkit #207", "Pista del video de lanzamiento.", "Licencia gratuita de Mixkit (uso comercial)."],
    ["Efectos de sonido", "Video de lanzamiento.", "Sintetizados en código; sin licencia de terceros."],
    ["Código QR", "Acceso al chat web.", "Generado localmente; es estático y no depende de ningún servicio."],
    ["Skills de Claude (motion-design, video-motion-design)", "Guías para el video.", "Gratuitas (MIT). LottieFiles Creator no se conectó."],
], C3))

s.append(Paragraph("7. Cómo se consume cada servicio", S["h2"]))
s.append(Paragraph("Estos datos son los que mueven el costo mensual:", S["p"]))
for b in [
    "<b>Mensaje por WhatsApp:</b> 1 llamada a OpenAI (instrucciones de unas 11 KB más 5 fragmentos de la base) y 1 llamada a Gemini para buscar en Qdrant.",
    "<b>Mensaje por la web:</b> lo mismo, más 1 llamada extra a Gemini y otra búsqueda en Qdrant para mostrar las \"fuentes\".",
    "<b>Al abrir la web:</b> se lee la lista de preguntas de Qdrant para pintar los temas.",
    "<b>Volumen esperado:</b> unos 100 mensajes al día entre usuarios y la herramienta, es decir, unas <b>50 preguntas diarias</b> "
    "(alrededor de 1.500 al mes si se usa todos los días, o 1.100 si solo en días hábiles).",
]:
    s.append(Paragraph(b, S["bul"], bulletText="•"))

s.append(Paragraph("8. Decisiones para producción", S["h2"]))
s.append(tabla(["Tema", "Decisión", "Qué falta verificar"], [
    ["Qdrant Cloud", "Usar el plan gratuito si soporta producción.",
     "Que la capacidad gratuita alcance para 110 preguntas (y crecimiento) y que el clúster no se suspenda por inactividad."],
    ["OpenAI", "Hoy lo paga la empresa desarrolladora. En producción lo ideal es que Prebel tenga su propia cuenta y llave.",
     "Crear cuenta de OpenAI de Prebel, cargar la llave en su n8n y poner un tope de gasto mensual."],
    ["Gemini", "Usar el nivel gratuito solo si soporta producción; si no, que lo pague Prebel.",
     "Límites diarios y por minuto del nivel gratuito frente a unas 50 a 100 búsquedas diarias, y sus condiciones de uso de datos."],
    ["Servidor n8n", "Prebel debe tener su propio servidor de n8n (no el staging de IEB).",
     "Elegir entre n8n Cloud o una instalación propia, y migrar los Flujos 2 y 3."],
    ["WhatsApp", "Pasar del número de prueba a un número propio de Prebel.",
     "Número dedicado, verificación del negocio de Prebel en Meta y cuenta de WhatsApp Business a nombre de Prebel."],
    ["Chat web", "Sigue en Cloudflare (plan gratuito).", "Idealmente en una cuenta de Prebel, con dominio propio opcional."],
], [3.2 * cm, 6.6 * cm, W - 9.8 * cm]))
s.append(Spacer(1, 10))
s.append(caja("Siguiente paso", P("Con este inventario se arma el documento de <b>costos reales</b>: precio de cada servicio, "
                                  "consumo estimado con unas 50 preguntas diarias y el <b>costo mensual total</b> de PrebelIA en producción.", "p"),
              fondo=CORAL_SOFT, borde=CORAL))

doc.build(s)
print("ok", OUT)
