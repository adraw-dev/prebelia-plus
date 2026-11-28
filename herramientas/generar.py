# -*- coding: utf-8 -*-
# Genera el Excel (.xlsx, sin dependencias) y el CSV de la base de conocimiento.
import csv, os, sys, zipfile
from xml.sax.saxutils import escape
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from datos import FILAS, PENDIENTES

salida = sys.argv[1]
os.makedirs(salida, exist_ok=True)
base = os.path.join(salida, "base_conocimiento_gestion_humana_prebel")

# Validaciones
vistas = set()
for r in FILAS:
    k = r["pregunta"].lower()
    assert k not in vistas, f"Pregunta duplicada: {r['pregunta']}"
    vistas.add(k)
    assert len(r["pregunta"]) <= 500 and len(r["respuesta"]) <= 4000, r["pregunta"]

ENC = ["Pregunta", "Respuesta", "Categoría", "Público", "Fuente"]
filas = [[r["pregunta"], r["respuesta"], r["categoria"], r["publico"], r["fuente"]] for r in FILAS]

with open(base + ".csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh)
    w.writerow(ENC)
    w.writerows(filas)

def col(i):
    s = ""
    i += 1
    while i:
        i, rmd = divmod(i - 1, 26)
        s = chr(65 + rmd) + s
    return s

def hoja(enc, datos, anchos):
    out = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
           '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">',
           '<sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews>',
           '<cols>' + "".join(f'<col min="{i+1}" max="{i+1}" width="{a}" customWidth="1"/>' for i, a in enumerate(anchos)) + '</cols>',
           '<sheetData>']
    for n, fila in enumerate([enc] + datos, start=1):
        estilo = 1 if n == 1 else 2
        celdas = "".join(
            f'<c r="{col(i)}{n}" t="inlineStr" s="{estilo}"><is><t xml:space="preserve">{escape(str(v))}</t></is></c>'
            for i, v in enumerate(fila))
        out.append(f'<row r="{n}">{celdas}</row>')
    out.append(f'</sheetData><autoFilter ref="A1:{col(len(enc)-1)}{len(datos)+1}"/></worksheet>')
    return "\n".join(out)

estilos = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
<fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font></fonts>
<fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF0B2B5C"/></patternFill></fill></fills>
<borders count="1"><border/></borders>
<cellStyleXfs count="1"><xf/></cellStyleXfs>
<cellXfs count="3"><xf/><xf fontId="1" fillId="2" applyFont="1" applyFill="1"><alignment vertical="center" wrapText="1"/></xf><xf applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf></cellXfs>
</styleSheet>'''

pend = [[n, t, q, r] for n, t, q, r in PENDIENTES]
with zipfile.ZipFile(base + ".xlsx", "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>
<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
<Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>
</Types>''')
    z.writestr("_rels/.rels", '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>
</Relationships>''')
    z.writestr("xl/workbook.xml", '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
<sheets><sheet name="Preguntas" sheetId="1" r:id="rId1"/><sheet name="Pendientes Prebel" sheetId="2" r:id="rId2"/></sheets>
<definedNames><definedName name="_xlnm._FilterDatabase" localSheetId="0" hidden="1">Preguntas!$A$1:$E$1</definedName></definedNames>
</workbook>''')
    z.writestr("xl/_rels/workbook.xml.rels", '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet2.xml"/>
<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>''')
    z.writestr("xl/styles.xml", estilos)
    z.writestr("xl/worksheets/sheet1.xml", hoja(ENC, filas, [48, 90, 24, 16, 10]))
    z.writestr("xl/worksheets/sheet2.xml", hoja(["#", "Pendiente", "Qué dicen las fuentes", "Qué debe responder Prebel"], pend, [5, 34, 70, 36]))

from collections import Counter
print(len(FILAS), "preguntas")
for c, n in Counter(r["categoria"] for r in FILAS).items():
    print(f"  {c}: {n}")
print("Máx. respuesta:", max(len(r["respuesta"]) for r in FILAS), "caracteres")
