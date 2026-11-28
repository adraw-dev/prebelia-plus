# -*- coding: utf-8 -*-
# Preguntas y respuestas generadas a partir de
# Base_Conocimiento_Gestion_Humana_Prebel.md (versión 21-nov-2026).
# Cada fila es autocontenida: los contactos de la matriz 1.3 se escriben dentro de la respuesta.

STEFANNY = "Stefanny Pulgarín Correa, Analista de Bienestar y RSE (3104057760 · stefanny.pulgarin@prebel.com.co)"
MICHELL = "Michell Román (3147710112 · michell.roman@prebel.com.co)"
ANGELA = "Angela Quintero (3234830720 · angela.quintero@prebel.com.co)"
LUCIA = "Lucía Mejías (lucia.mejias@prebel.com.co · WhatsApp 3104589490)"
YASMIN = "Yasmín Yepes (yasmin.yepes@prebel.com.co)"
SHIRLEY = "Shirley Silgado (shirley.silgado@prebel.com.co)"
LINDA = "Linda Salamanca (3102150234 · linda.salamanca@prebel.com.co)"
PRACT_SIN = "Practicante: esta información todavía no está definida; consulta con Gestión Humana."

VALORES = "Valores según el documento de Gestión Humana de marzo de 2026."
DECIDE_CREDITO = "Prebel evalúa cada caso. Para revisar tu situación, consulta con Stefanny Pulgarín (3104057760)."

def nominas_eps():
    return (f"- Operativo: {ANGELA}\n"
            f"- Impulso y Mercadeo: {MICHELL}\n"
            f"- Administrativo: {MICHELL}\n"
            f"- {PRACT_SIN}")

CARTA = ("Carta dirigida a Gestión Humana que especifique el motivo y cuáles cesantías deseas retirar "
         "(las causadas en el fondo y/o las causadas en el presente año), firmada y con número de contacto.")
ENVIO_CES = ("Envía la documentación escaneada al correo lucia.mejias@prebel.com.co y entrégala también en físico a nómina. "
             "Dudas o inquietudes: WhatsApp 3104589490.")

FILAS = []
def f(cat, pregunta, respuesta, fuente, publico="todos"):
    FILAS.append({"categoria": cat, "pregunta": pregunta, "respuesta": respuesta.strip(), "fuente": fuente, "publico": publico})

# ───────────── CERTIFICADOS ─────────────
C = "Certificados"
f(C, "¿Cómo solicito un certificado laboral?", f"""
Depende de tu nómina:
- Administrativo: descárgalo en la Prebelnet, en la opción "Certificado laboral". Si no tienes habilitada la opción, comunícate con la mesa de servicios. Si necesitas un certificado laboral con funciones, solicítalo a {MICHELL}.
- Operativo: envía a {ANGELA} tu nombre completo, número de cédula de ciudadanía, correo electrónico, celular y la entidad o persona a la que va dirigido el certificado. El certificado laboral no puede ir dirigido "a quien pueda interesar".
- Impulso y Mercadeo: envía a {MICHELL} tu nombre completo, número de cédula de ciudadanía, correo electrónico y celular.
- {PRACT_SIN}
""", "V-01")
f(C, "¿Cómo pido un certificado laboral con funciones?", f"""
Si perteneces a la nómina administrativa, el certificado laboral con funciones lo debes solicitar a {MICHELL}.
El certificado laboral sin funciones lo puedes descargar tú mismo en la Prebelnet, en la opción "Certificado laboral".
""", "V-01", "administrativo")
f(C, "¿El certificado laboral puede ir dirigido a quien pueda interesar?", f"""
No. Para el personal operativo, el certificado laboral no puede ir dirigido "a quien pueda interesar": debes indicar la entidad o persona a la que va dirigido.
Para solicitarlo, envía a {ANGELA} tu nombre completo, número de cédula de ciudadanía, correo electrónico, celular y la entidad o persona destinataria.
""", "V-01", "operativo")
f(C, "No me aparece la opción de certificado laboral en la Prebelnet, ¿qué hago?", """
Si perteneces a la nómina administrativa y no tienes habilitada la opción de certificado laboral en la Prebelnet, comunícate con la mesa de servicios.
""", "V-01", "administrativo")

# ───────────── CESANTÍAS ─────────────
C = "Cesantías"
f(C, "¿Cómo retiro mis cesantías?", f"""
Puedes retirar cesantías por estos motivos: compra de vivienda, reforma de vivienda, pago de impuesto predial, pago de crédito hipotecario, gastos notariales (solo escrituras) y estudio.
Requisito común (todos los motivos que pasan por Prebel): {CARTA}
Cada motivo pide documentos adicionales; pregúntame por el tuyo.
{ENVIO_CES}
El retiro para estudio no pasa por Prebel: se hace directamente con el fondo de cesantías.
""", "V-02")
f(C, "¿Qué necesito para retirar cesantías para compra de vivienda?", f"""
1. {CARTA}
2. Promesa de compraventa firmada en notaría.
3. Certificado del inmueble o matrícula inmobiliaria (no debe superar el mes de vigencia).
{ENVIO_CES}
""", "V-02")
f(C, "¿Qué necesito para retirar cesantías para reforma de vivienda?", f"""
1. {CARTA}
2. Impuesto predial vigente a nombre del empleado. Si está a nombre del cónyuge, adiciona fotocopia del registro civil de matrimonio; si estás en unión libre, la declaración extra juicio actualizada.
3. Cotizaciones a nombre del empleado.
4. Foto del lugar a remodelar.
5. Si requieres un oficial de obra: debe presentar cotización y estar inscrito en la cámara de comercio (RUT). La cuenta de cobro que expida debe tener firma autenticada en notaría.
{ENVIO_CES}
""", "V-02")
f(C, "¿Qué necesito para retirar cesantías para pagar el impuesto predial?", f"""
1. {CARTA}
2. Factura del impuesto predial a nombre del empleado. Si está a nombre del cónyuge, fotocopia del registro civil de matrimonio; si estás en unión libre, declaración extra juicio actualizada.
{ENVIO_CES}
""", "V-02")
f(C, "¿Qué necesito para retirar cesantías para pagar un crédito hipotecario?", f"""
1. {CARTA}
2. Certificado donde se muestre la deuda con la entidad, a nombre del empleado. Si está a nombre del cónyuge, fotocopia del registro civil de matrimonio; si estás en unión libre, declaración extra juicio actualizada.
{ENVIO_CES}
""", "V-02")
f(C, "¿Puedo retirar cesantías para gastos notariales?", f"""
Sí, solo para escrituras. Necesitas:
1. {CARTA}
2. Liquidación notarial de los gastos.
{ENVIO_CES}
""", "V-02")
f(C, "¿Cómo retiro cesantías para estudio?", """
En este caso Prebel no es intermediario. Debes ir personalmente al fondo de cesantías; el fondo gira directamente a la entidad educativa y descuenta el anticipo de tu saldo. Lleva:
- Fotocopia legible del documento de identificación.
- Recibo de matrícula o certificación de la institución educativa.
- Si el pago es para tu cónyuge: fotocopia del registro civil de matrimonio, o declaración extra juicio actualizada si están en unión libre.
- Si el pago es para tus hijos: fotocopia del registro civil de nacimiento.
""", "V-02")

# ───────────── EPS Y CAJA ─────────────
C = "EPS y caja de compensación"
f(C, "¿A quién puedo incluir como beneficiario en la EPS?", """
Puedes tener como beneficiarios en la EPS:
- Tu cónyuge o compañero(a) permanente.
- Tus hijos o los hijos de tu cónyuge o compañero(a), menores de 18 años, o entre 18 y 25 años si son estudiantes y dependen económicamente de ti.
- Hijos con incapacidad permanente.
- Si no tienes cónyuge o compañero(a) ni hijos a cargo, puedes afiliar a tus padres como beneficiarios básicos si dependen económicamente de ti.
""", "V-03")
f(C, "¿Cómo incluyo un beneficiario en EPS Sura?", """
1. Ingresa a https://www.epssura.com/
2. Haz clic en "Iniciar sesión" y elige "Servicios en Línea Afiliados".
3. Crea una cuenta. Si ya la tienes, inicia sesión con tu usuario y clave.
4. Ya dentro, despliega el menú "Afiliaciones y Retiros" y elige "Formulario para ingreso de beneficiario".
5. Responde "Sí" a todas las preguntas de la encuesta.
6. Ingresa el correo electrónico del cotizante, haz clic en "Agregar beneficiarios" y diligencia el formulario con la información del beneficiario.
7. Guarda el formulario y continúa con la firma virtual.
8. Al finalizar la firma, al correo registrado llegan el formulario diligenciado y las indicaciones de los documentos que debes adjuntar; respóndelo por ese mismo correo.
9. A tu correo llegará la confirmación exitosa de la inclusión.
""", "V-03")
f(C, "¿Cómo incluyo un beneficiario si estoy en una EPS diferente a Sura?", f"""
Si estás afiliado a otra EPS, comunícate con la persona encargada según tu nómina:
{nominas_eps()}
""", "V-03")
f(C, "¿A quién puedo afiliar a la caja de compensación familiar?", """
Puedes afiliar como beneficiarios en la caja de compensación:
- Hijos menores de 18 años.
- Hijos estudiantes entre 18 y hasta los 23 años.
- Hijos mayores de 18 años en situación de discapacidad.
- Hijastros.
- Esposo(a) o compañero(a) permanente.
- Padre o madre, mientras dependan de ti económicamente y no tengan ingresos fijos como pensión o renta.
- Hermanos huérfanos de padres, mientras dependan de ti económicamente.
- Padres, hijos, hijastros y hermanos con discapacidad, mientras dependan de ti económicamente.
""", "V-04")
f(C, "¿Qué documentos necesito para afiliar a mi cónyuge o compañero(a) a Comfama?", """
Si trabajas en Antioquia (Comfama, solicitud digital como trabajador dependiente):
- Documento de identidad.
- Declaración juramentada (si estás en unión libre) o registro civil de matrimonio (si estás casado).
Formato de declaración juramentada: https://serviciosenlinea.comfama.com/Contenidos/Servicios/MarketingCloud/2024/MercadeoEmpresas/PDF/Declaracion-juramentada-Comfama.pdf
""", "V-04")
f(C, "¿Qué documentos necesito para afiliar a mis hijos a Comfama?", """
Si trabajas en Antioquia (Comfama, solicitud digital como trabajador dependiente):
- Registro civil de nacimiento.
- Tarjeta de identidad (desde los 7 años; igual se adjunta el registro civil).
- Cédula de ciudadanía (desde los 18 años).
- Certificado de discapacidad de la entidad competente, si aplica.
- Certificado de escolaridad para personas a cargo entre 12 y 18 años en establecimientos educativos aprobados, y hasta los 23 años en programas de Educación para el Trabajo y el Desarrollo Humano (Ley 789 de 2002 y Decreto 4904 de 2009).
""", "V-04")
f(C, "¿Qué documentos necesito para afiliar a mis hijastros a Comfama?", """
Si trabajas en Antioquia (Comfama, solicitud digital como trabajador dependiente):
- Registro civil de nacimiento.
- Tarjeta de identidad (desde los 7 años; igual se adjunta el registro civil).
- Cédula de ciudadanía (desde los 18 años).
- Declaración juramentada: https://serviciosenlinea.comfama.com/Contenidos/Servicios/MarketingCloud/2024/MercadeoEmpresas/PDF/Declaracion-juramentada-Comfama.pdf
- Certificado de discapacidad, si aplica.
- Certificado de escolaridad (mismas condiciones que para hijos: entre 12 y 18 años en establecimientos aprobados, y hasta los 23 en programas de Educación para el Trabajo y el Desarrollo Humano).
""", "V-04")
f(C, "¿Qué documentos necesito para afiliar a mis padres a Comfama?", """
Si trabajas en Antioquia (Comfama, solicitud digital como trabajador dependiente):
- Documento de identidad.
- Certificado de afiliación a EPS.
- Registro civil de nacimiento del trabajador.
- Declaración juramentada: https://serviciosenlinea.comfama.com/Contenidos/Servicios/MarketingCloud/2024/MercadeoEmpresas/PDF/Declaracion-juramentada-Comfama.pdf
- Certificado de discapacidad, si aplica.
Recuerda: puedes afiliarlos mientras dependan de ti económicamente y no tengan ingresos fijos como pensión o renta.
""", "V-04")
f(C, "¿Qué documentos necesito para afiliar a mis hermanos huérfanos a Comfama?", """
Si trabajas en Antioquia (Comfama, solicitud digital como trabajador dependiente):
- Registro civil de nacimiento.
- Tarjeta de identidad (desde los 7 años) o cédula (desde los 18).
- Registro civil de nacimiento del trabajador.
- Registro de defunción del padre y la madre.
- Declaración juramentada: https://serviciosenlinea.comfama.com/Contenidos/Servicios/MarketingCloud/2024/MercadeoEmpresas/PDF/Declaracion-juramentada-Comfama.pdf
- Certificado de discapacidad, si aplica.
- Certificado de escolaridad (mismas condiciones que para hijos).
""", "V-04")
f(C, "¿Con quién hago la inclusión de un beneficiario en la caja de compensación?", f"""
Comunícate con la persona encargada según tu nómina:
{nominas_eps()}
Si trabajas en otro departamento (fuera de Antioquia), comunícate con {MICHELL}.
""", "V-04")
f(C, "¿Cómo me traslado de EPS?", f"""
Ten en cuenta:
- Los traslados se hacen en los primeros 5 días hábiles de cada mes.
- Debes haber cotizado mínimo 1 año en tu EPS actual.
- Ni tú ni tus beneficiarios deben estar en tratamiento médico: si el traslado es aceptado, deben comenzar desde cero.
Envía la información a la persona encargada según tu nómina (por su canal oficial, no por este chat):
{nominas_eps()}
""", "V-05")
f(C, "¿Qué datos debo enviar para trasladarme de EPS?", f"""
Envía a la persona encargada de tu nómina (por su canal oficial, no por este chat): nombre completo, EPS actual, EPS a la que te trasladas, tipo y número de documento, fecha de expedición, fecha de nacimiento, correo electrónico, dirección de residencia, barrio, ciudad, departamento, teléfono, celular y RH.
Si tienes beneficiarios, de cada uno: nombre completo, tipo y número de documento, fecha de nacimiento y RH.
Encargados:
{nominas_eps()}
""", "V-05")

# ───────────── PENSIONES ─────────────
C = "Pensiones"
f(C, "¿Qué requisitos hay para trasladarme de un fondo de pensiones privado a Colpensiones?", """
1. Los traslados se realizan en los primeros 5 días hábiles del mes.
2. Debes llevar mínimo 5 años de afiliación en tu fondo de pensiones actual.
3. Debes recibir la doble asesoría, del régimen público (Colpensiones) y del privado (tu fondo). Es requisito para tramitar el traslado.
""", "V-06")
f(C, "¿Dónde recibo la doble asesoría para el traslado a Colpensiones?", """
Asesoría de tu fondo privado: acércate a una sucursal física o llama a la línea de tu fondo.
Asesoría de Colpensiones:
- Sucursal física.
- Líneas: Bogotá (57+601) 4890909; Medellín (57+604) 2836090; línea gratuita nacional 018000410909.
- Aplicación de Colpensiones.
- Cita en línea: https://sede.colpensiones.gov.co/loader.php?lServicio=Se&lTipo=Process&lFuncion=start&id=59&gov=1
""", "V-06")
f(C, "¿Cómo hago el traslado a Colpensiones después de la doble asesoría?", f"""
1. Ingresa a https://www.colpensiones.gov.co/ y haz clic en el banner principal.
2. Regístrate, obtén usuario y contraseña y responde las preguntas de validación.
3. Ingresa de nuevo, elige la opción de traslado y sigue el paso a paso.
4. Cuando hayas hecho el traslado, envía el soporte para archivarlo en tu hoja de vida y hacer los aportes correctos de seguridad social:
- Administrativo: michell.roman@prebel.com.co y shirley.silgado@prebel.com.co
- Operativo: yasmin.yepes@prebel.com.co y angela.quintero@prebel.com.co
- Impulso y Mercadeo: lucia.mejias@prebel.com.co
- {PRACT_SIN}
""", "V-06")

# ───────────── VACACIONES ─────────────
C = "Vacaciones"
f(C, "¿Cómo consulto cuántos días de vacaciones tengo?", f"""
Depende de tu nómina:
- Administrativo: ingresa a la Prebelnet y haz clic en "Solicitud de vacaciones"; al lado de tu nombre aparecen los días disponibles.
- Operativo: el área de nómina reporta cada quincena a los jefes, coordinadores y líderes el pasivo de vacaciones. Consulta tus días con ellos.
- Impulso y Mercadeo: consulta tus días disponibles con {LINDA}.
- {PRACT_SIN}
""", "V-07")

# ───────────── INCAPACIDADES ─────────────
C = "Incapacidades"
f(C, "¿Cómo envío o reporto una incapacidad?", """
Depende de tu nómina:
- Administrativo: en la Prebelnet, pantalla de inicio, botón "Reportes de incapacidades".
- Operativo: al correo incapacidades@prebel.com.co
- Impulso y Mercadeo: al correo lucia.mejias@prebel.com.co o al WhatsApp 310 4589490.
- Practicante: al correo lucia.mejias@prebel.com.co
""", "V-08")
f(C, "¿Cuál es el plazo para entregar una incapacidad?", """
Debes hacerla llegar a la compañía, por los medios dispuestos, en máximo 5 días hábiles después de ocurrido el evento que la originó.
Si además vas a solicitar el auxilio de incapacidad, el certificado debe presentarse dentro de los 3 días hábiles siguientes a su expedición por la EPS. Por eso, entrégala lo antes posible.
Si no la entregas dentro de los 30 días siguientes a su fecha de inicio, la empresa puede no reconocerla ni pagarla, y la ausencia se considera injustificada.
""", "V-08")
f(C, "¿Qué incapacidades acepta Prebel?", """
Prebel solo acepta las incapacidades expedidas por la ARL, EPS o IPS autorizadas, por medio de transcripción.
Pueden ser por enfermedad común, enfermedad profesional o accidente de trabajo.
""", "V-08")
f(C, "¿Qué pasa si entrego una incapacidad tarde?", """
Si la incapacidad no se entrega dentro de los 30 días siguientes a su fecha de inicio, la empresa se reserva el derecho de no reconocerla ni pagarla, y la ausencia se considerará injustificada.
Puedes solicitar una prórroga o justificación por el incumplimiento del plazo; la evalúa la Gerencia de Gestión Humana según las circunstancias del caso.
""", "V-08")

# ───────────── SEGURIDAD SOCIAL Y DATOS ─────────────
C = "Seguridad social y datos"
f(C, "¿Cómo obtengo el soporte o certificado de pago de seguridad social?", """
Cada mes, una vez se realiza el pago, llega a tu correo registrado (corporativo o personal) el comprobante de pago de seguridad social. El remitente es seguridadsocial@enlace.com.co, el operador por el que se hacen los aportes.
Para descargar el certificado: ingresa a https://www.suaporte.com.co/Web/faces/pages/comprobantes/consultadirecta/consultaDirectaLogin.xhtml, escribe tu número de cédula y elige el mes en "periodo de cotización".
""", "V-09")
f(C, "¿Cómo actualizo mis datos personales en Prebel?", """
Actualiza tus datos en este formulario, que aplica para todos los empleados: https://forms.office.com/pages/responsepage.aspx?id=p9cTIgLizUuidV5_Y-2AMjiCkwIQ9xpJqeG_WtnqK5VUQTNRTTdGQ01VRVk0WUVHRzFOUVFTSzE2Ui4u&origin=lprLink
Tiene máximo 51 preguntas y toma máximo 10 minutos. Eres parte importante de la compañía: queremos saber de ti y continuar embelleciendo tu vida.
""", "V-10")

# ───────────── CRÉDITOS ─────────────
C = "Créditos"
f(C, "¿Qué créditos ofrece Prebel a sus empleados?", f"""
Prebel ofrece estos créditos:
- Crédito para educación y/o compra de computadores para estudio (sin intereses, hasta 12 meses).
- Crédito de grave calamidad doméstica de mascotas (sin intereses, hasta 12 meses).
- Crédito para casos especiales de salud (sin intereses, hasta 12 meses).
- Crédito de vivienda: compra de vivienda o lote, reformas, calamidades habitacionales, legalización de inmuebles y pago de impuesto predial.
Todos se tramitan con {STEFANNY}. ¿Sobre cuál quieres saber más?
""", "C-00")
f(C, "¿Cuánta antigüedad necesito para acceder a los créditos de Prebel?", """
Mínimo 6 meses de antigüedad en la compañía.
Excepción: el crédito de vivienda por calamidad habitacional no requiere antigüedad ni tiene límite salarial.
""", "C-00")
f(C, "¿Con quién tramito una solicitud de crédito?", f"""
Todos los créditos se tramitan con {STEFANNY}.
""", "C-00")

# C-01 Educación
f(C, "¿Qué es el crédito para educación o compra de computador?", """
Es un crédito que apoya la formación de los empleados en áreas técnicas, tecnológicas o profesionales relacionadas con las competencias requeridas en la compañía, o la compra de un computador para adelantar esos estudios. Es un fondo de crédito sin intereses, con plazo de 12 meses.
""", "C-01")
f(C, "¿Quién puede pedir el crédito de educación o de computador?", """
Los empleados cuyos ingresos mensuales no superen 6 SMMLV y que deseen hacer estudios técnicos, tecnológicos o profesionales relacionados con las competencias requeridas en la compañía, o que necesiten un computador para esos estudios.
No aplica para familiares: solo para colaboradores directos.
""", "C-01")
f(C, "¿Cuáles son los requisitos del crédito de educación o de computador?", f"""
1. Formulario de crédito diligenciado y firmado, con visto bueno del jefe inmediato (lo suministra Stefanny Pulgarín).
2. Liquidación de la matrícula, si es para formación educativa.
3. Cotización o factura de compra, si es para computador.
4. Capacidad de endeudamiento inferior al 42% del ingreso nominal, incluyendo la cuota del préstamo.
5. Se tienen en cuenta la evaluación de desempeño y el concepto del jefe.
6. Si ya tuviste un crédito de educación y pides uno nuevo, debes cumplir los requisitos y los créditos sumados no pueden superar 2 SMMLV.
7. Prebel puede solicitar documentos adicionales.
{DECIDE_CREDITO}
""", "C-01")
f(C, "¿Cuáles son las condiciones del crédito de educación o de computador?", """
1. Cuantía según la necesidad del empleado, máximo 2 SMMLV.
2. Interés: 0%.
3. Plazo: hasta 12 meses.
4. Si haces abonos extraordinarios, no disminuye el valor de la cuota.
5. Firmas un pagaré en blanco con carta de instrucciones a favor de Prebel y una autorización de descuento periódico por nómina. Puedes pignorar primas y/o auxilios. Autorizas que, si te retiras antes de cancelar la deuda, el valor de tu liquidación definitiva (salarios, prestaciones, indemnización u otro pago derivado de la vinculación) se destine a pagarla o abonarla.
6. Debes legalizar los soportes (pago de facturas) dentro de los 30 días siguientes al desembolso. Incumplirlo es falta grave sometida a proceso disciplinario, y el dinero debe devolverse de inmediato.
""", "C-01")
f(C, "¿Cuánto tarda la aprobación y cómo es el desembolso del crédito de educación?", """
Aprobación: hasta dos semanas hábiles después de presentar todos los documentos.
Desembolso: una vez aprobada la solicitud, a la cuenta bancaria del empleado registrada en la compañía.
""", "C-01")
f(C, "¿El crédito de educación aplica para mis familiares?", """
No. El crédito para educación y/o compra de computadores para estudio solo aplica para los colaboradores directos de la compañía.
""", "C-01")

# C-02 Mascotas
f(C, "¿Qué es el crédito de grave calamidad doméstica de mascotas?", """
Es un crédito sin intereses que apoya a los empleados en situaciones de calamidad con sus animales de compañía (perros o gatos).
Se puede destinar a: cirugías, hospitalización, exámenes, medicamentos o gastos fúnebres.
Es solo para colaboradores vinculados directamente con Prebel; no se extiende a familiares.
""", "C-02")
f(C, "¿Cuáles son los requisitos del crédito de calamidad de mascotas?", f"""
1. Formulario de crédito diligenciado y firmado, con visto bueno del jefe inmediato.
2. Cotización o relación de gastos.
3. En hospitalización, citas o exámenes: deben ser cubiertos por entidades de veterinaria certificadas, de seguros u otras, mediante RUT o Cámara de Comercio.
4. Extra-juicio que indique la propiedad de la mascota y la situación de grave calamidad.
5. Deducciones inferiores al 50% del ingreso nominal, incluyendo la cuota del préstamo.
6. La mascota debe estar registrada en la base de datos de la compañía.
7. Se tienen en cuenta la evaluación de desempeño y el concepto del jefe.
8. Si ya tuviste un crédito de calamidad de mascotas y pides uno nuevo, los créditos sumados no pueden superar 2 SMMLV.
9. Prebel puede solicitar documentos adicionales.
{DECIDE_CREDITO}
""", "C-02")
f(C, "¿Cuáles son las condiciones del crédito de calamidad de mascotas?", """
1. Cuantía según la necesidad del empleado, máximo 2 SMMLV.
2. Interés: 0%.
3. Plazo: hasta 12 meses.
4. Los abonos extraordinarios no disminuyen el valor de la cuota.
5. Firmas un pagaré en blanco con carta de instrucciones y una autorización de descuento por nómina. Puedes pignorar primas y/o auxilios. Si te retiras antes de cancelar la deuda, tu liquidación definitiva (salarios, prestaciones legales o extralegales, indemnización u otro pago) se destina a pagarla.
6. Debes legalizar los soportes dentro de los 30 días siguientes al desembolso. Incumplirlo es falta grave sometida a proceso disciplinario.
""", "C-02")
f(C, "¿Cuánto tarda la aprobación del crédito de calamidad de mascotas?", """
Aprobación: hasta 1 semana hábil después de presentar todos los documentos.
Desembolso: una vez aprobada la solicitud, a la cuenta bancaria del empleado registrada en la compañía.
""", "C-02")

# C-03 Salud
f(C, "¿Qué es el crédito para casos especiales de salud?", """
Es un crédito sin intereses que apoya a los empleados y su grupo familiar para gastos de situaciones médicas complejas: exámenes de diagnóstico, medicamentos, equipos médicos, citas con especialistas, cirugías, compra de anteojos y lentes de contacto, entre otros.
Se soporta con cotizaciones, descripción del procedimiento y los demás documentos que la compañía solicite según el caso.
""", "C-03")
f(C, "¿Para quiénes aplica el crédito de salud?", """
Para el empleado y su grupo familiar:
- Cónyuge o compañero(a) permanente.
- Hijos del empleado y/o de su cónyuge o compañero(a), siempre que dependan económicamente del empleado y estén afiliados por este a su seguridad social.
- Padres del empleado.
""", "C-03")
f(C, "¿Cuáles son los requisitos del crédito de salud?", f"""
1. Formulario de crédito diligenciado y firmado, con visto bueno del jefe inmediato.
2. Para hijos: registro civil de nacimiento.
3. Para hijos del compañero(a) permanente: registro civil de nacimiento y declaración extra-juicio. Nómina valida en el sistema de seguridad social la calidad de beneficiario.
4. Para los padres del empleado: copia de la cédula y registro civil de nacimiento del empleado.
5. Copia de la fórmula, orden médica o autorización, debidamente acreditada por el profesional.
6. Cotización o relación de gastos.
7. Capacidad de deducciones de hasta el 42% del ingreso nominal, incluyendo la cuota del préstamo.
8. Se tienen en cuenta la evaluación de desempeño y el concepto del jefe.
9. Si ya tuviste un crédito de salud y pides uno nuevo, los créditos sumados no pueden superar 2 SMMLV.
10. No se otorga con fines estéticos.
11. Prebel puede solicitar documentos adicionales.
{DECIDE_CREDITO}
""", "C-03")
f(C, "¿Cuáles son las condiciones del crédito de salud?", """
1. Cuantía según la necesidad del empleado, máximo 2 SMMLV.
2. Interés: 0%.
3. Plazo: hasta 12 meses.
4. Los abonos extraordinarios no disminuyen el valor de la cuota.
5. Firmas un pagaré en blanco con carta de instrucciones y una autorización de descuento por nómina. Puedes pignorar primas y/o auxilios. Si te retiras antes de cancelar la deuda, tu liquidación definitiva se destina a pagarla.
6. Debes legalizar los soportes dentro de los 30 días siguientes al desembolso. Incumplirlo es falta grave sometida a proceso disciplinario, y el dinero debe devolverse de inmediato.
""", "C-03")
f(C, "¿Cuánto tarda la aprobación del crédito de salud?", """
Aprobación: hasta 2 semanas hábiles después de presentar todos los documentos.
Desembolso: una vez aprobada la solicitud, a la cuenta bancaria del empleado registrada en la compañía.
""", "C-03")

# C-04 Vivienda
f(C, "¿Qué es el crédito de vivienda y quién puede pedirlo?", """
Apoya a los empleados y sus familias a obtener una solución de vivienda, con tasas de interés privilegiadas.
Deben cumplirse todos estos requisitos:
1. Estar vinculado directamente con Prebel y tener ingresos mensuales que no superen 6 SMMLV (salvo calamidad habitacional, sin límite salarial).
2. Antigüedad superior a 6 meses (salvo calamidad habitacional, que no requiere antigüedad).
3. Habitar la vivienda (en caso de compra).
""", "C-04.1")
f(C, "¿Para qué puedo usar el crédito de vivienda?", """
1. Adquisición de vivienda o lote: vivienda nueva, usada o lote, para quienes no tengan casa propia, ni su cónyuge o compañero(a), ni ningún inmueble (salvo derecho en un solo inmueble diferente hasta en un 50%).
2. Reformas de vivienda: ampliación, reparación, reforzamiento estructural o rehabilitación, si la vivienda es de tu propiedad plena o en comunidad con tu cónyuge o compañero(a).
3. Calamidades habitacionales: reparaciones urgentes por casos fortuitos o fuerza mayor (inundaciones, terremotos, avalanchas, deslizamientos, destrucción parcial o total, desplazamiento de tejas, humedades o fallas estructurales), si la vivienda es tuya o de tu núcleo familiar.
4. Legalización de inmuebles: compra, liberación de gravamen hipotecario, cancelación de leasing habitacional o adjudicación por liquidación de sociedad conyugal.
5. Pago de impuesto predial de tu vivienda o la de tu cónyuge o compañero(a), siempre que no supere 3 años de vencido.
""", "C-04.1")
f(C, "¿Cuáles son los requisitos generales del crédito de vivienda?", f"""
1. Formulario de crédito diligenciado y firmado, con visto bueno del jefe inmediato.
2. Debes habitar la vivienda objeto del crédito.
3. Todas las solicitudes las estudia el Comité de Crédito del Fondo de crédito para vivienda, con la documentación exigida.
4. El inmueble debe ser habitable y con servicios públicos instalados.
5. Autorización de descuento periódico por nómina, con los compromisos según las garantías de cada tipo. Si te retiras antes de cancelar la deuda, tu liquidación definitiva se destina a pagarla. Cuando se requiere hipoteca, el desembolso se hace una vez registrada la escritura de hipoteca de primer grado a favor de Prebel y firmados los documentos.
6. Los créditos sin hipoteca se desembolsan cuando se revisan y aprueban los documentos.
7. La capacidad de deducción por nómina y los requisitos técnicos y legales se estudian en la preaprobación y en el desembolso; una calificación negativa en cualquiera de los dos puede llevar a negar el crédito.
8. El Comité puede solicitar documentos adicionales.
{DECIDE_CREDITO}
""", "C-04.1")
f(C, "¿Cuáles son las condiciones generales del crédito de vivienda?", """
- Plazo según cada caso, sin superar el tiempo que te falte para la edad de pensión.
- Tasas según el tipo de crédito, revisadas cada año para nuevos créditos. La cuota de amortización es quincenal e incluye capital e intereses desde el desembolso.
- Los abonos extraordinarios se aplican primero a capital y disminuyen el plazo.
- Prebel acompaña e interviene en el desembolso. Si el dinero se usa para otros fines, hay proceso disciplinario y debes reembolsar de inmediato el saldo.
- Garantía: hipoteca de primer grado a favor de Prebel. El crédito de la entidad financiera más el de Prebel no pueden superar el 70% del avalúo.
- No se prestan sobre inmuebles embargados o gravados que impidan hacer efectiva la garantía; primero hay que cancelar el embargo o gravamen.
- Según el tipo de crédito, se pide pignoración de cesantías y de primas (50% o más) y pólizas de incendio y terremoto y de vida, descontadas por nómina.
- Tienes 12 meses desde la aprobación para usar el préstamo; si no, se cancela (en compra sobre planos se amplía según la entrega).
- Los gastos de legalización (hipotecas, gastos notariales, registro, etc.) los cubre el empleado.
""", "C-04.1")
f(C, "¿Cuáles son los requisitos del crédito para comprar vivienda o lote?", """
1. Cuantía máxima: 50 SMMLV al momento de la preaprobación.
2. Plazo: 15 años.
3. Intereses: 6% efectivo anual.
4. Garantía: hipoteca en primer grado a favor de Prebel (máximo 70% del avalúo sumando el crédito de la entidad financiera).
5. Pagaré y pignoración de primas y cesantías.
6. Demostrar recursos propios para la compra (ahorro programado, cesantías, fondo de empleados y/o subsidio de caja de compensación), no inferiores a 5 SMMLV.
7. Cumplir las especificaciones técnicas y legales de la vivienda (peritaje).
8. Asumir el costo del avalúo, hecho por el perito que designe la compañía.
9. Endeudamiento inferior al 42% del ingreso nominal, incluyendo la cuota de vivienda.
10. Seguro de vida y de vivienda a favor de Prebel, incluido en la cuota. Si la aseguradora rechaza al empleado o al inmueble, no se aprueba.
11. Escritura de adquisición anterior del inmueble.
12. Certificado de tradición con menos de 15 días de expedición.
13. Promesa de compraventa con reconocimiento de firma y contenido ante notario (identificación de comprador y vendedor, del inmueble con dirección y matrícula, precio, forma de pago y fecha de firma de la escritura).
""", "C-04.2")
f(C, "¿Cuáles son los requisitos del crédito para reforma de vivienda?", """
1. Cuantía máxima: 5 SMMLV.
2. Plazo: 3 años.
3. Intereses: 6% efectivo anual.
4. Garantía: pagaré y pignoración de primas.
5. Cumplir las especificaciones técnicas y legales de la vivienda.
6. Endeudamiento inferior al 42% del ingreso nominal, incluyendo la cuota.
7. Demostrar que el inmueble pertenece al empleado y/o a su cónyuge o compañero(a).
8. Escritura de adquisición del inmueble.
9. Certificado de tradición con menos de 15 días de expedición.
10. Presupuesto de materiales (materiales, valores y forma de pago; cotización legalmente aprobada).
11. Presupuesto de obras (tipo de obra, valores y forma de pago; RUT y existencia del contratista o proveedor no menor a un año).
12. Los materiales deben comprarse a una entidad legalmente constituida con no menos de cinco años de existencia; incumplirlo genera proceso disciplinario.
13. No aplica sobre obras ya realizadas ni materiales ya comprados.
""", "C-04.3")
f(C, "¿Cuáles son los requisitos del crédito por calamidad habitacional?", """
1. Cuantía máxima: 5 SMMLV (el Comité puede ampliarla según el caso).
2. Plazo: 3 años (el Comité puede ampliarlo).
3. Intereses: 0%.
4. Garantía: pagaré y pignoración de primas.
5. Cumplir las especificaciones técnicas y legales de la vivienda.
6. Endeudamiento inferior al 50% del ingreso nominal, incluyendo la cuota.
7. Materiales de una entidad legalmente constituida con no menos de cinco años de existencia; incumplirlo genera proceso disciplinario.
8. Demostrar que el inmueble pertenece al empleado o a su núcleo familiar (cónyuge o compañero(a), hasta segundo grado de consanguinidad y primero de afinidad) y que allí habita el empleado.
9. Certificado de tradición con menos de 15 días de expedición.
10. Licencia de construcción vigente, si las mejoras la requieren.
11. Presupuesto de obras (tipo de obra, valores y forma de pago).
12. Factura de compra (tipo de obra, valores y forma de pago).
No requiere antigüedad ni tiene límite salarial.
""", "C-04.4")
f(C, "¿Cuáles son los requisitos del crédito para legalización de inmueble?", f"""
1. Cuantía máxima: 7 SMMLV.
2. Plazo: 3 años.
3. Intereses: 6% efectivo anual.
4. Garantía: pagaré y pignoración de primas.
5. Endeudamiento inferior al 42% del ingreso nominal, incluyendo la cuota.
6. Escritura de adquisición del inmueble.
7. Certificado de tradición con menos de 15 días de expedición.
8. Los demás documentos que exija el área Legal según el caso.
Para legalización por cancelación de leasing habitacional o por liquidación de sociedad conyugal, consulta los requisitos con {STEFANNY}.
""", "C-04.5")
f(C, "¿Cuáles son los requisitos del crédito para liberar una hipoteca?", f"""
1. Comprobar la deuda a favor de una entidad financiera acreditada por la Superintendencia Financiera de Colombia, con su valor.
2. Si el crédito no alcanza para cancelar toda la obligación, pagar la diferencia por tu cuenta.
3. Cumplir las especificaciones técnicas y legales del inmueble.
4. Asumir el costo del avalúo, hecho por el perito que designe la compañía.
5. Endeudamiento inferior al 42% del ingreso nominal, incluyendo la cuota.
6. Ceder la hipoteca en primer grado a favor de Prebel.
7. Seguro de vida y de vivienda a favor de Prebel, incluido en la cuota; si la aseguradora rechaza al empleado o al inmueble, no se aprueba.
Documentos: certificado de tradición con menos de 15 días de expedición y certificado original del acreedor hipotecario sobre la vigencia y cuantía del saldo.
La cuantía, el plazo y el interés de este crédito los informa {STEFANNY}.
""", "C-04.6")
f(C, "¿Cuáles son los requisitos del crédito para pagar el impuesto predial?", """
1. Cuantía máxima: 5 SMMLV.
2. Plazo: 3 años.
3. Intereses: 6% efectivo anual.
4. Garantía: pagaré y pignoración de primas.
5. Factura de la deuda del impuesto predial con vigencia no mayor a 3 años.
6. Certificado de tradición no mayor a 15 días de expedición.
7. Si la propiedad es de tu cónyuge o compañero(a) permanente: registro civil de matrimonio o extra-juicio.
8. Entregar al proceso de Bienestar, dentro de los 30 días siguientes al desembolso, los soportes del pago.
""", "C-04.7")
f(C, "¿Cuánto tarda la aprobación del crédito de vivienda?", f"""
Una vez presentados todos los documentos, el tiempo de aprobación varía según cada caso. Consulta con {STEFANNY}.
""", "C-04")

# ───────────── AUXILIOS ─────────────
C = "Auxilios"
f(C, "¿Qué es el auxilio educativo o bono de desarrollo y cuánto es?", f"""
Aplica para el empleado y sus hijos. Se paga 50% en febrero y 50% en julio, y debes tener vinculación directa con Prebel a la fecha del pago.
- Primaria y preescolar: $497.000 en el año.
- Secundaria: $568.000 en el año.
- Estudios técnicos: $215.000 semestral.
- Tecnología: $282.000 semestral.
- Universidad: $298.000 semestral.
- Hijos con educación especial (discapacidad): $553.000 en el año.
{VALORES}
""", "A-01")
f(C, "¿Qué requisitos tiene el auxilio educativo para primaria, preescolar y secundaria?", """
1. Certificado de estudios, calificaciones del año anterior y registro de nacimiento del menor. Para hijastros, anexa declaración extra juicio de dependencia económica no superior a 30 días.
2. Los documentos se presentan una sola vez al año, para pago en febrero y julio.
""", "A-01")
f(C, "¿Qué requisitos tiene el auxilio educativo para estudios técnicos?", """
1. Si lo solicita el empleado: certificación de estudio actual o liquidación de matrícula cancelada.
2. Para hijos: certificación de estudio actual o liquidación de matrícula cancelada y registro de nacimiento.
3. Para hijastros: lo anterior y declaración extra juicio de dependencia económica no superior a 30 días.
4. Hijos mayores de 18 y menores de 25 años: también declaración extra juicio de dependencia económica no superior a 30 días.
5. Los documentos se presentan cada semestre, para pago en febrero y julio.
6. La institución educativa debe estar avalada por el Ministerio de Educación.
""", "A-01")
f(C, "¿Qué requisitos tiene el auxilio educativo para tecnología o universidad?", """
1. Si lo solicita el empleado: certificación de estudio actual o liquidación de matrícula cancelada.
2. Para hijos: certificación de estudio actual o liquidación de matrícula cancelada y registro de nacimiento (para hijastros, además declaración extra juicio de dependencia económica no superior a 30 días).
3. Hijos mayores de 18 y menores de 25 años: también declaración extra-juicio de dependencia económica no superior a 30 días.
4. Los documentos se presentan cada semestre, para pago en febrero y julio.
""", "A-01")
f(C, "¿Qué requisitos tiene el auxilio educativo para hijos con educación especial?", """
1. Hijos: certificación de estudio actual, registro de nacimiento y calificación de discapacidad.
2. Hijastros: lo anterior y declaración extra juicio de dependencia económica no superior a 30 días.
3. Los documentos se presentan una sola vez al año, para pago en febrero y julio.
Valor: $553.000 en el año (según el documento de marzo de 2026).
""", "A-01")
f(C, "¿Qué es el auxilio de incapacidad?", f"""
Beneficia al colaborador durante una incapacidad médica. Equivale al valor del salario básico mensual que no cubre el subsidio económico de la EPS.
Requisito: presentar el certificado de incapacidad a la compañía dentro de los 3 días hábiles siguientes a su expedición por la EPS.
Sobre cuántas veces al año aplica y desde qué día de la incapacidad, consulta con {STEFANNY}.
""", "A-02")
f(C, "¿Qué es el auxilio visual u odontológico y cuánto es?", f"""
Beneficia a todos los colaboradores y su grupo familiar (cónyuge o compañero(a) permanente, padres e hijos) en la compra de anteojos, lentes de contacto, cirugías visuales, citas y/o tratamientos odontológicos.
Valor: $332.000. Se puede usar una sola vez por año calendario.
{VALORES}
""", "A-05")
f(C, "¿Qué requisitos tiene el auxilio visual?", """
1. Copia de la fórmula médica de la EPS y factura de venta cancelada de la EPS u óptica particular.
2. Si es por ópticas con convenio del Fondo de Empleados: copia de la fórmula médica y factura de venta, ambas de las ópticas con convenio vigente.
3. Cirugía visual: copia de la historia clínica y factura de venta cancelada.
4. Si es para tu grupo familiar: documento que valide el parentesco (registro civil de nacimiento, de matrimonio o declaración juramentada de convivencia no mayor a 30 días).
""", "A-05")
f(C, "¿Qué requisitos tiene el auxilio odontológico?", """
1. Factura de venta cancelada.
2. Descripción del procedimiento.
3. RUT de la entidad o especialista tratante, o de las entidades con convenio vigente en el Fondo de Empleados.
4. Si es para tu grupo familiar: documento que valide el parentesco (registro civil de nacimiento, de matrimonio o declaración juramentada de convivencia no mayor a 30 días).
""", "A-05")
f(C, "¿Cómo funciona el auxilio de alimentación en sede?", """
Es un servicio de alimentación para cada turno, para quienes trabajan en las sedes Productora, Comercial y Rionegro. Lo que pagas depende de tu rango salarial:
- Hasta 2 SMMLV: 10% del costo del servicio.
- 2 a 5 SMMLV: 15%.
- 5 a 7 SMMLV: 50%.
- 7 a 9 SMMLV: 70%.
- 9 SMMLV en adelante: 88%.
Si solicitas la alimentación y no la consumes, se cobra el 100% del costo del servicio.
Si tu salario está justo en un límite (2, 5, 7 o 9 SMMLV), confirma tu porcentaje con nómina.
""", "A-06")
f(C, "¿Cuánto es el auxilio de alimentación para Impulso y Mercadeo?", f"""
Es para las colaboradoras de Impulso y Mercadeo y es proporcional al tiempo trabajado:
- Mercaconsultoras y transferencistas: $56.000 mensual.
- Consultoras: $22.000 mensual.
{VALORES}
""", "A-07", "impulso_mercadeo")
f(C, "¿Qué es el auxilio de salud mental y cuánto es?", f"""
Cubre a los familiares del colaborador (padres, cónyuge o compañero(a) permanente e hijos) para atención o requerimientos de salud mental. Valor: $332.000, una sola vez por año calendario.
Requisitos:
1. Factura del servicio.
2. Copia de la tarjeta profesional del especialista o RUT (persona natural o jurídica).
3. Para hijos: copia del registro de nacimiento.
4. Para tus padres: copia de su cédula y registro civil de nacimiento del empleado.
5. Para cónyuge o compañero(a): copia de la cédula y certificado de matrimonio o extra juicio no mayor a 30 días.
{VALORES}
""", "A-09")
f(C, "¿Qué auxilio reciben los brigadistas y emisores de seguridad?", f"""
Reconoce el servicio de los brigadistas y emisores de seguridad, y es proporcional a la asistencia efectiva a los entrenamientos programados.
- Brigadistas: $87.000.
- Emisores de seguridad: $174.000.
{VALORES}
""", "A-10")
f(C, "¿Qué es el auxilio de nacimiento, adopción o aborto?", f"""
Beneficia al colaborador (padre o madre) por el nacimiento o la adopción legal de su hijo. Aplica hasta para 3 hijos durante el tiempo de labor en la compañía.
- Nacimiento o adopción: $418.000.
- Aborto: $206.000.
Requisitos (se entregan a Nómina):
1. Nacimiento: registro civil.
2. Adopción: sentencia de un juez de familia que decrete la adopción legal.
3. Aborto: acta de defunción fetal o constancia de la EPS.
{VALORES}
""", "A-11")
f(C, "¿Qué es el auxilio de matrimonio?", """
Si contraes matrimonio civil o religioso en Colombia, recibes 7 días calendario de permiso remunerado a partir del día del evento.
Requisitos:
1. Comunicar la fecha a tu jefe inmediato con no menos de 8 días de anticipación; tu jefe reporta la licencia al área de nómina.
2. Se reconoce una sola vez durante el vínculo laboral.
3. Presentar registro civil o eclesiástico de matrimonio.
""", "A-12")
f(C, "¿Qué es el auxilio por pensión de vejez o invalidez?", """
Al recibir la resolución de pensión, se paga junto con la liquidación de prestaciones sociales un auxilio equivalente a 30 días de salario básico. Para quienes tienen comisiones, son 30 días de salario promedio de los últimos 3 meses.
Requisitos:
1. Resolución de pensión de vejez o invalidez.
2. Carta de renuncia con fecha no inferior a 15 días.
""", "A-13")
f(C, "¿Qué auxilio hay por muerte o invalidez del colaborador?", f"""
- Muerte o invalidez total de un colaborador que gane menos de 3 SMMLV: se entregan a los familiares $4.063.000.
- Muerte o invalidez total de un colaborador que gane más de 3 SMMLV: se entregan a los familiares $2.823.000.
Se entrega a los beneficiarios por ley junto con la liquidación de prestaciones legales.
{VALORES}
""", "A-14")
f(C, "¿Qué auxilio hay por muerte de un familiar directo?", f"""
- Muerte del cónyuge, compañero(a) permanente o hijos: se entregan al colaborador $1.809.000.
- Muerte de padres o hermanos: se entregan al colaborador $1.132.000.
Requisito: entregar a Nómina el acta de defunción del familiar.
{VALORES}
""", "A-15")
f(C, "¿A quién le pregunto por los auxilios de la compañía?", f"""
Puedes consultar con {STEFANNY}, o con el proceso de nómina según tu público:
- Administrativo: Shirley Silgado (shirley.silgado@prebel.com.co)
- Operativo: Yasmín Yepes (yasmin.yepes@prebel.com.co)
- Impulso y Mercadeo: {LUCIA}
- Practicante: Lucía Mejías (lucia.mejias@prebel.com.co)
""", "A-16")

# ───────────── BENEFICIOS ─────────────
C = "Beneficios"
f(C, "¿Qué es el servicio de atención de emergencias EMI?", """
Es un servicio médico en caso de emergencias para los empleados de las sedes Productora, Comercial y Rionegro. Si lo requieres, contacta a un brigadista: él te apoyará con la gestión de la emergencia.
""", "A-03")
f(C, "¿Cómo funciona el seguro de vida o invalidez?", """
En caso de muerte o invalidez del empleado, sus beneficiarios reciben una suma equivalente a 6 veces su salario. Si la compañía de seguros no acepta al empleado dentro de la póliza, se toma al menos una que asegure muerte e incapacidad de origen accidental.
Requisito: vinculación laboral al momento del fallecimiento y/o de la expedición de la resolución de invalidez por parte del fondo de pensiones.
""", "A-04")
f(C, "¿Qué es el Desahogadero y cómo accedo?", """
Es un espacio gratuito de 45 minutos, presencial, donde un especialista te escucha (1 vez al mes).
Para acceder, escribe al proceso de Bienestar (+57 3104057760) manifestando tu interés y envía: nombre, cédula, área, sede y teléfono de contacto.
""", "A-08")
f(C, "¿Qué es la Red de Amor?", """
Es asesoría psicológica por línea telefónica (604 3607080, opción 3), atendida por especialistas. Se extiende a tu grupo familiar (padres, cónyuge o compañero(a) permanente e hijos). Puedes acceder hasta a 5 sesiones.
""", "A-08")
f(C, "¿Qué programas de salud mental ofrece Prebel?", """
- Desahogadero: espacio gratuito de 45 minutos, presencial, con un especialista que te escucha (1 vez al mes). Escribe al proceso de Bienestar (+57 3104057760) con tu nombre, cédula, área, sede y teléfono.
- Red de Amor: asesoría psicológica por la línea 604 3607080, opción 3, para ti y tu grupo familiar, hasta 5 sesiones.
- Auxilio de salud mental: $332.000 una vez al año para tus padres, cónyuge o compañero(a) e hijos.
""", "A-08")
f(C, "¿A quién le pregunto por los beneficios de la compañía?", f"""
Puedes solicitar información a {STEFANNY}.
""", "A-16")

# ───────────── LICENCIAS Y PERMISOS ─────────────
C = "Licencias y permisos"
f(C, "¿Quién me puede dar un permiso o licencia remunerada?", """
Una licencia remunerada es un permiso para ausentarte temporalmente manteniendo tu salario y beneficios. Tu jefe directo puede otorgarte hasta 1 día; si son más días, se necesita la autorización de la Business Partner de tu sede.
""", "Glosario")
f(C, "¿Cómo funciona la licencia no remunerada?", """
Es un permiso para ausentarte temporalmente sin pago de salario durante ese tiempo. Tu jefe directo puede otorgarte hasta 1 día; si son más días, se necesita la autorización de la Business Partner de tu sede.
""", "Glosario")
f(C, "¿Cuánto dura la licencia de maternidad?", """
Según el glosario de Gestión Humana, son 18 semanas remuneradas, que pueden iniciar una o dos semanas antes de la fecha probable del parto, según recomendación médica. El reconocimiento económico está a cargo de la EPS si se cumplen los requisitos de ley.
""", "Glosario")
f(C, "¿Cuánto dura la licencia de paternidad?", """
Según el glosario de Gestión Humana, actualmente son 2 semanas remuneradas, si cumples los requisitos de ley y la EPS autoriza el reconocimiento económico. Confirma con la Business Partner de tu sede, porque la norma puede cambiar.
""", "Glosario")
f(C, "¿Cuántos días me dan de licencia por luto?", """
Son 5 días hábiles remunerados a partir del día del fallecimiento, en caso de muerte de:
- Cónyuge o compañero(a) permanente.
- Familiares hasta el segundo grado de consanguinidad: padres, hijos, hermanos, abuelos y nietos.
- Primer grado de afinidad: suegros.
- Primer grado civil: padres e hijos.
""", "Glosario")
f(C, "¿Cuántos días de permiso me dan por matrimonio?", """
Si contraes matrimonio civil o religioso en Colombia, recibes 7 días calendario de permiso remunerado a partir del día del evento. Debes avisar a tu jefe con mínimo 8 días de anticipación y presentar el registro civil o eclesiástico de matrimonio. Se reconoce una sola vez durante el vínculo laboral.
""", "A-12")

# ───────────── GLOSARIO ─────────────
C = "Glosario"
f(C, "¿Qué es una Business Partner y quién es la mía?", """
La Business Partner de Gestión Humana es el aliado estratégico del negocio: traduce las necesidades de la organización en soluciones de talento, asesora a los líderes, impulsa el desarrollo del talento y gestiona el cambio.
En Prebel hay dos:
- Nathalia León: acompaña a todo el personal de Sede Productora y Sede Rionegro.
- Laura Jaramillo: acompaña a todo el personal de Sede Comercial y a quienes están fuera de sede.
""", "Glosario")
f(C, "¿Qué es un accidente de trabajo y qué hago si me pasa?", """
Es todo suceso repentino que ocurre por causa o con ocasión del trabajo y produce una lesión orgánica, una perturbación funcional o psicológica, una invalidez o la muerte. También lo es el que ocurre cumpliendo órdenes del empleador, aun fuera del lugar y horario de trabajo, y el que ocurre en actividades recreativas, deportivas o culturales en representación de la empresa.
Qué hacer: repórtalo de inmediato a la Business Partner de tu sede o al personal de SST y participa en la investigación.
""", "Glosario")
f(C, "¿Qué es un incidente de trabajo?", """
Es un evento relacionado con el trabajo que no causó lesiones ni daños a la salud, pero que pudo causarlos. Reportarlo ayuda a prevenir accidentes.
Qué hacer: repórtalo a la Business Partner de tu sede o al personal de SST.
""", "Glosario")
f(C, "¿Qué es el ausentismo?", """
Es la ausencia del trabajador de su puesto durante la jornada laboral. Incluye: licencias remuneradas y no remuneradas, licencias de maternidad, paternidad y luto, suspensiones de contrato e incapacidades.
""", "Glosario")
f(C, "¿Qué es una suspensión de contrato?", """
Es la interrupción temporal de las obligaciones principales de la relación laboral, sin terminar el contrato: el trabajador no presta sus servicios y el empleador no paga salario, salvo excepciones de ley. No la decide el jefe directo: primero se agota un proceso disciplinario liderado por la Business Partner.
""", "Glosario")
f(C, "¿Qué es un proceso disciplinario?", """
Es el procedimiento que analiza un posible incumplimiento de un colaborador, garantizando su derecho a la defensa y al debido proceso. Puede terminar sin sanción, con llamado de atención, suspensión o, cuando corresponda, terminación del contrato.
""", "Glosario")
f(C, "¿Qué es el onboarding?", """
Es el proceso de integración mediante el cual un nuevo colaborador adquiere los conocimientos, herramientas, relaciones y competencias para su cargo y se adapta a la cultura de la compañía. Va más allá de la inducción inicial.
""", "Glosario")
f(C, "¿Qué es el Pacto Colectivo?", """
Es un acuerdo entre Prebel y sus trabajadores que establece beneficios y condiciones extralegales en cuatro frentes: salud, educación, momentos especiales y créditos. Según su naturaleza, estos beneficios pueden tener carácter no salarial en los términos de la ley.
""", "Glosario")
f(C, "¿Qué es el GPS?", """
Es el proceso que valora las competencias corporativas y el cumplimiento de los objetivos individuales. Se hace en dos momentos:
1. Febrero a marzo: evaluación de competencias y objetivos del año anterior.
2. Julio a agosto: seguimiento al avance de los objetivos del año en curso.
""", "Glosario")

# ───────────── PARA LÍDERES ─────────────
C = "Para líderes"
f(C, "Si soy líder, ¿qué hago si alguien de mi equipo está en embarazo?", """
Esto aplica si eres líder de equipo: informa oportunamente a Gestión Humana cuando una persona de tu equipo esté en estado de gestación.
""", "Glosario", "lideres")
f(C, "Si soy líder, ¿qué hago si fallece un familiar de alguien de mi equipo?", """
Esto aplica si eres líder de equipo: informa de manera oportuna a la Business Partner para activar la novedad en nómina (licencia de luto de 5 días hábiles) y el acompañamiento de la compañía.
""", "Glosario", "lideres")
f(C, "Si soy líder, ¿qué hago ante un posible incumplimiento de un colaborador?", """
Esto aplica si eres líder de equipo: reporta oportunamente a la Business Partner cualquier posible incumplimiento y entrega las pruebas disponibles. Actúa bajo el principio de inmediatez y cumple los tiempos de ley, incluido el término mínimo de 5 días hábiles para que el colaborador conozca las pruebas y ejerza su derecho de defensa.
""", "Glosario", "lideres")
f(C, "¿Qué es un espacio de concertación?", """
Esto aplica si eres líder de equipo: es un espacio de retroalimentación con el colaborador en el que se diligencia un acta de compromiso. Puedes hacerlo de forma autónoma, pero siempre debes entregar a la Business Partner el acta diligenciada y firmada.
""", "Glosario", "lideres")
f(C, "¿Qué son los Grupos Primarios?", """
Son espacios donde los gerentes corporativos comparten con los colaboradores los retos, logros, metas y novedades de sus áreas, y se reconoce a personas y equipos que representan los valores corporativos.
Si eres líder: programa una reunión con tu equipo cada dos meses para ver los Grupos Primarios y desarrollar las actividades de la Caja de la Cultura.
""", "Glosario", "lideres")
f(C, "¿Qué es el Guion de líderes?", """
Es un documento PDF semanal con noticias, novedades, campañas y lineamientos para el personal operativo y de Impulso y Mercadeo.
Si eres líder: es tu responsabilidad socializarlo con tu equipo y asegurar que los mensajes se entiendan.
""", "Glosario", "lideres")
f(C, "Si soy líder, ¿hasta cuántos días de permiso puedo dar?", """
Esto aplica si eres líder de equipo: como jefe directo puedes otorgar hasta 1 día de licencia remunerada o no remunerada. Si son más días, se necesita la autorización de la Business Partner.
""", "Glosario", "lideres")

# ───────────── CONTACTOS ─────────────
C = "Contactos"
f(C, "¿Quiénes son las personas de Gestión Humana y cómo las contacto?", f"""
- {STEFANNY}: créditos, auxilios, beneficios y bienestar.
- {MICHELL}: certificados, EPS, caja de compensación y traslados (administrativo e Impulso y Mercadeo).
- {ANGELA}: certificados, EPS, caja de compensación y traslados (operativo).
- {LUCIA}: nómina de Impulso y Mercadeo y practicantes; cesantías.
- {YASMIN}: nómina operativa.
- {SHIRLEY}: nómina administrativa.
- {LINDA}: días de vacaciones de Impulso y Mercadeo.
- Business Partner: Nathalia León (Sede Productora y Rionegro) y Laura Jaramillo (Sede Comercial y personal fuera de sede).
""", "Directorio")

PENDIENTES = [
 (1, "Plazo para entregar incapacidades", "Vinculación: 5 días hábiles desde el evento (y 30 días como límite). Auxilios: 3 días hábiles desde la expedición.", "Plazo vigente"),
 (2, "Quién expide incapacidades aceptadas", "Vinculación: ARL, EPS o IPS. Glosario: solo EPS o ARL.", "Entidades aceptadas"),
 (3, "Canal de incapacidades Impulso y Mercadeo", "Vinculación: correo de Lucía o WhatsApp. Auxilios: solo WhatsApp.", "Canales válidos"),
 (4, "Contacto de cesantías", "Todos a Lucía Mejías y WhatsApp 3104589490, que son de Impulso y Mercadeo.", "Responsable por público"),
 (5, "Valor y año del SMMLV", "No consta. Muchos beneficios dependen de rangos.", "Valor, año y regla de bordes"),
 (6, "Rangos de alimentación", "2, 5, 7 y 9 SMMLV quedan en dos rangos.", "A qué rango pertenece cada límite"),
 (7, "Auxilio por muerte o invalidez", "Menos de 3 SMMLV: $4.063.000. Más de 3: $2.823.000. Nada sobre 3 exactos ni sobre suma con seguro de vida.", "Confirmar cifras y reglas"),
 (8, "Periodicidad cuota vivienda", "Cuota quincenal, pero seguros 'en la cuota mensual'.", "Confirmar"),
 (9, "Antigüedad para créditos", "'Mínimo 6 meses' vs. 'superior a 6 meses'; excepción de calamidad habitacional.", "Confirmar y unificar"),
 (10, "Nombre legal de la empresa", "Cuatro variantes.", "Nombre oficial"),
 (11, "Roles", "Faltan roles de Angela Quintero y Linda Salamanca; teléfonos de Yasmín y Shirley; contactos de las Business Partner.", "Completar directorio"),
 (12, "Practicantes", "Solo aparecen en Auxilios.", "Responsables y trámites"),
 (13, "Endeudamiento", "42% y 50%; 'inferior al' vs. 'hasta el'. Términos 'endeudamiento' y 'deducciones'.", "Definición y borde"),
 (14, "Tope de 2 SMMLV 'sumados'", "No se aclara si es por tipo de crédito o total.", "Aclarar"),
 (15, "Crédito de salud", "Habla de 'primer grado de consanguinidad' pero incluye cónyuge e hijos del compañero.", "Confirmar beneficiarios"),
 (16, "Tasas de vivienda", "'Determinadas en cada caso' y luego 6% o 0% por tipo.", "Confirmar tasas vigentes"),
 (17, "Abonos extraordinarios", "Vivienda: reducen plazo. Otros: no reducen cuota.", "Qué pasa en los demás"),
 (18, "Legalización de inmuebles", "Sin requisitos para leasing ni sociedad conyugal.", "Requisitos completos"),
 (19, "Liberación de gravámenes", "Sin cuantía, plazo ni interés.", "Completar"),
 (20, "Auxilio de incapacidad", "Frase ilegible sobre eventos y día 180.", "Redacción correcta"),
 (21, "Auxilios por persona o familia", "No se dice si los valores y 'una vez al año' son por hijo, por familia o por trabajador.", "Aclarar"),
 (22, "Vigencia de valores", "Sin año ni fecha de fin del Pacto Colectivo.", "Fecha de vigencia"),
 (23, "Fondo de crédito, Fondo de Empleados, Comité de Crédito", "No se explican ni se relacionan.", "Descripción y relación"),
 (24, "Licencia de paternidad", "Glosario: 2 semanas 'actualmente'.", "Validar con jurídico"),
 (25, "Traslado de pensión", "'5 primeros días hábiles'.", "Validar con jurídico"),
 (26, "Datos personales", "El trámite pide cédula, RH, datos de hijos, etc.", "Política de tratamiento de datos (Ley 1581 de 2012)"),
 (27, "Archivo original", "Nombre con carácter dañado.", "Renombrar al subir"),
]
