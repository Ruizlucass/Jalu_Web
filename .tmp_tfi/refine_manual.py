from copy import deepcopy
from pathlib import Path
import shutil

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt


PATH = Path(r"C:\Users\tesei\Desktop\Jalu_Web\Manual_Usuario_Jalu_revisado.docx")
SOURCE = Path(r"C:\Users\tesei\Desktop\proyecto-final\Manual_Usuario_Jalu.docx")
shutil.copy2(SOURCE, PATH)
doc = Document(PATH)
paras = doc.paragraphs


def replace_para_text(paragraph, text):
    """Replace paragraph text while preserving the first run's character format."""
    first_run = paragraph.runs[0] if paragraph.runs else None
    saved_rpr = deepcopy(first_run._r.rPr) if first_run is not None and first_run._r.rPr is not None else None
    for run in list(paragraph.runs):
        paragraph._p.remove(run._r)
    run = paragraph.add_run(text)
    if saved_rpr is not None:
        run._r.insert(0, saved_rpr)
    rpr = run._r.get_or_add_rPr()
    lang = rpr.find(qn("w:lang"))
    if lang is None:
        lang = OxmlElement("w:lang")
        rpr.append(lang)
    lang.set(qn("w:val"), "es-AR")


def remove_numpr(paragraph):
    ppr = paragraph._p.get_or_add_pPr()
    numpr = ppr.find(qn("w:numPr"))
    if numpr is not None:
        ppr.remove(numpr)


# Keep the original red heading appearance while excluding the index title from its own TOC.
try:
    title_style = doc.styles["Manual Index Title"]
except KeyError:
    title_style = doc.styles.add_style("Manual Index Title", WD_STYLE_TYPE.PARAGRAPH)
title_style.base_style = doc.styles["Normal"]
title_style.paragraph_format.keep_with_next = True
paras[0].style = title_style
paras[0].paragraph_format.page_break_before = True
replace_para_text(paras[0], "Índice del Manual de Usuario")

# Replace the old manually typed list with a real Word table of contents.
toc_paragraph = paras[1]
for child in list(toc_paragraph._p):
    if child.tag != qn("w:pPr"):
        toc_paragraph._p.remove(child)
ppr = toc_paragraph._p.get_or_add_pPr()
for tag in ("numPr", "tabs", "ind", "spacing"):
    element = ppr.find(qn("w:" + tag))
    if element is not None:
        ppr.remove(element)
toc_paragraph.style = doc.styles["Normal"]

begin = OxmlElement("w:fldChar")
begin.set(qn("w:fldCharType"), "begin")
instr = OxmlElement("w:instrText")
instr.set(qn("xml:space"), "preserve")
instr.text = ' TOC \\o "1-2" \\h \\z '
separate = OxmlElement("w:fldChar")
separate.set(qn("w:fldCharType"), "separate")
end = OxmlElement("w:fldChar")
end.set(qn("w:fldCharType"), "end")
toc_paragraph.add_run()._r.append(begin)
toc_paragraph.add_run()._r.append(instr)
toc_paragraph.add_run()._r.append(separate)
toc_paragraph.add_run("Actualizar el índice en Word para mostrar las páginas.")
toc_paragraph.add_run()._r.append(end)

# Remove only the obsolete index entries and empty spacing before the body.
for paragraph in list(doc.paragraphs[2:37]):
    paragraph._element.getparent().remove(paragraph._element)

# The body now starts on a fresh page after the cover and one-page index.
body_intro = next(p for p in doc.paragraphs if p.text.strip() in ("Introducción", "1. Introducción") and p.style.name == "Heading 1")
body_intro.paragraph_format.page_break_before = True

# Correct and standardize the heading hierarchy so the index follows the real sections.
heading_updates = {
    "Introducción": "1. Introducción",
    "Proposito del manual": "1.1 Propósito del manual",
    "2. Requisitos para acceder al sistema": "2. Requisitos para acceder al sistema",
    "1.1 Requisitos de uso": "2.1 Requisitos de uso",
    "1.2 Tipos de acceso": "2.2 Tipos de acceso",
    "2. Inicio y navegación": "3. Inicio y navegación",
    "2.1 Botones y secciones del encabezado": "3.1 Botones y secciones del encabezado",
    "2.2 Navegación desde el celular": "3.2 Navegación desde el celular",
    "3. Registro e inicio de sesión": "4. Registro e inicio de sesión",
    "3.1 Iniciar sesión": "4.1 Iniciar sesión",
    "3.2 Crear una cuenta": "4.2 Crear una cuenta",
    "4. Menú y selección de productos": "5. Menú y selección de productos",
    "5. Realizar un pedido": "6. Realizar un pedido",
    "5.1 Completar la solicitud": "6.1 Completar la solicitud",
    "5.2 Confirmar o corregir": "6.2 Confirmar o corregir el pedido",
    "6. Árabe Libre y reservas": "7. Árabe Libre y reservas",
    "6.1 Árabe Libre": "7.1 Árabe Libre",
    "6.2 Solicitar una reserva": "7.2 Solicitar una reserva",
    "7. Mis solicitudes y cancelaciones": "8. Mis solicitudes y cancelaciones",
    "8. Panel de administración y dashboard": "9. Panel de administración y dashboard",
    "8.1 Acceder al panel": "9.1 Acceder al panel",
    "8.2 Dashboard": "9.2 Dashboard",
    "9. Productos y ofertas": "10. Productos y ofertas",
    "9.1 Menú / productos": "10.1 Menú y productos",
    "9.2 Ofertas": "10.2 Ofertas",
    "10. Gestión de pedidos y reservas": "11. Gestión de pedidos y reservas",
    "10.1 Pedidos del día": "11.1 Pedidos del día",
    "10.2 Reservas del día": "11.2 Reservas del día",
    "11. Reportes e historial": "12. Reportes e historial",
    "11.1 Registros cancelados": "12.1 Registros cancelados",
    "12. Usuarios, roles y cierre de sesión": "13. Usuarios, roles y cierre de sesión",
    "12.1 Usuarios y roles": "13.1 Usuarios y roles",
    "12.2 Salir del panel": "13.2 Cerrar sesión",
    "12.3 Ayuda para completar el manual": "13.3 Capturas pendientes de completar",
}
for paragraph in doc.paragraphs:
    old = paragraph.text.strip()
    if old in heading_updates:
        replace_para_text(paragraph, heading_updates[old])
        if old in ("Introducción", "Proposito del manual"):
            remove_numpr(paragraph)

# Make "A quién está dirigido" a real subsection of the introduction.
audience = next(p for p in doc.paragraphs if p.text.strip() in ("A quien esta dirigido", "1.2 A quién está dirigido"))
audience.style = doc.styles["Heading 2"]
replace_para_text(audience, "1.2 A quién está dirigido")
remove_numpr(audience)

# Natural, clear wording and spelling fixes in the introduction and access section.
text_updates = {
    "Este manual describe cómo utilizar Jalu, desde la creación de una cuenta y el inicio de sesión hasta la consulta del menú, la realización de pedidos y reservas. También explica las principales opciones del panel de administración para gestionar productos, ofertas, pedidos, reservas y usuarios. Las indicaciones acompañan las pantallas de la aplicación para facilitar el uso de cada función.":
        "En este manual vas a encontrar los pasos para usar Jalu: crear una cuenta, iniciar sesión, consultar el menú, hacer pedidos y reservar mesas. También se explica cómo usar el panel de administración para gestionar productos, ofertas, pedidos, reservas y usuarios. Las opciones disponibles dependen del tipo de cuenta.",
    "Explicar como utilizar las principales pantallas y opciones de Jalu":
        "Explicar cómo moverse por las pantallas y usar las principales opciones de Jalu.",
    "Guiar paso a paso, el registro, el inicio de sesión, los pedidos y las reservas":
        "Guiar, paso a paso, el registro, el inicio de sesión, los pedidos y las reservas.",
    "Describir las herramientas del panel de administración para gestionar productos, ofertas, pedidos, reservas y usuarios":
        "Describir las herramientas del panel de administración para gestionar productos, ofertas, pedidos, reservas y usuarios.",
    "Servir como material de consulta para resolver dudas durante el uso de la aplicación":
        "Servir como material de consulta cuando surjan dudas durante el uso de la aplicación.",
    "Jalu reúne información del restaurante y herramientas para consultar el menú, iniciar sesión, realizar pedidos, reservar mesas y revisar solicitudes. El panel privado permite al personal gestionar productos, ofertas, pedidos y reservas; ciertas opciones se reservan al rol superadministrador.":
        "Jalu permite consultar la información del restaurante, revisar el menú, hacer pedidos, reservar mesas y consultar solicitudes. El panel de administración reúne las herramientas de gestión; las opciones para administrar usuarios y roles están disponibles solo para el superadministrador.",
    "Dispositivo. Computadora, tableta o celular con un navegador actualizado.":
        "Dispositivo. Computadora, tableta o celular con un navegador actualizado.",
    "Conexión. Se necesita acceso a Internet para cargar datos y enviar solicitudes.":
        "Conexión. Necesitás acceso a Internet para cargar la información y enviar pedidos o reservas.",
    "Cuenta. El menú y la información pública se pueden consultar sin ingresar. Para revisar “Mis solicitudes” hace falta iniciar sesión; el sistema también puede solicitar la cuenta al confirmar otras operaciones.":
        "Cuenta. El menú y la información pública se pueden consultar sin iniciar sesión. Para revisar “Mis solicitudes” necesitás ingresar con tu cuenta; algunas operaciones también pueden pedirte que inicies sesión antes de confirmarlas.",
    "El cliente usa el sitio público. El rol admin ingresa al panel para tareas operativas. El superadmin dispone además de las pantallas de usuarios y roles. Si una cuenta no tiene permisos para un panel, la aplicación muestra “Acceso denegado” y permite volver al inicio.":
        "Los clientes usan el sitio público. El rol Administrador permite gestionar las tareas operativas; el Superadministrador también puede administrar usuarios y roles. Si la cuenta no tiene permiso para abrir una sección, Jalu muestra “Acceso denegado” y permite volver al inicio.",
    "Tocá “Iniciar sesión” en el encabezado y completá correo electrónico y contraseña. El botón “Ingresar” envía los datos; durante la espera se muestra “Ingresando…”. Si el acceso es correcto, se cierra la ventana y aparece la cuenta en la barra.":
        "Tocá “Iniciar sesión” en el encabezado e ingresá tu correo electrónico y contraseña. Al seleccionar “Ingresar”, el sistema valida los datos y muestra “Ingresando…” mientras procesa el acceso. Si todo está correcto, se cierra la ventana y aparece tu cuenta en la barra de navegación.",
    "Si los datos son incorrectos, el correo no es válido, falta confirmar el correo o no hay conexión, aparece un mensaje debajo del formulario. El botón “ה cierra la ventana; también se puede cerrar tocando el fondo oscuro o presionando Esc. El enlace “Registrarse” cambia al formulario de alta.":
        "Si los datos son incorrectos, el correo no tiene un formato válido, falta confirmar la cuenta o no hay conexión, el formulario muestra un aviso. El botón × cierra la ventana; también podés cerrarla tocando el fondo oscuro o presionando Esc. El enlace “Registrarse” abre el formulario para crear una cuenta.",
    "El formulario muestra “¿Olvidaste tu contraseña?”, pero en la versión actual ese botón no ejecuta una recuperación. Para volver a la cuenta, se debe usar el alta solo si aún no hay usuario registrado o contactar al administrador del sitio.":
        "La opción “¿Olvidaste tu contraseña?” aparece en el formulario, pero la recuperación automática todavía no está disponible. Si ya tenés una cuenta y no podés ingresar, consultá con la administración de Jalu.",
    "Si el correo ya está registrado, no tiene un formato válido o la clave no cumple la longitud, la pantalla informa el error. El botón “¿Ya tenés una cuenta? Iniciá sesión” vuelve al acceso. Al completar el registro correctamente, la ventana se cierra y la sesión queda disponible.":
        "Si el correo ya está registrado, tiene un formato incorrecto o la contraseña no cumple con la longitud requerida, la pantalla muestra un aviso para corregir los datos. La opción “¿Ya tenés una cuenta? Iniciá sesión” vuelve al formulario de acceso. Cuando el registro se completa correctamente, se inicia la sesión.",
    "Ajustar cantidad. Usá “−” para quitar una unidad o “Agregar otro” para sumar una. El resumen indica cantidad y selección acumulada.":
        "Ajustar la cantidad. Usá “−” para quitar una unidad o “Agregar otro” para sumar una. El resumen muestra las cantidades seleccionadas.",
}
for paragraph in doc.paragraphs:
    if paragraph.text.strip() in text_updates:
        replace_para_text(paragraph, text_updates[paragraph.text.strip()])

# Correct the role table labels and prose without changing its layout.
role_table = doc.tables[0]
role_text = [
    ["Usuario", "Qué puede hacer"],
    ["Cliente", "Crear una cuenta, iniciar sesión, consultar el menú, hacer pedidos y reservas, y revisar sus solicitudes."],
    ["Administrador", "Gestionar productos y ofertas, revisar pedidos y reservas, y consultar reportes."],
    ["Superadministrador", "Usar las funciones del administrador y, además, gestionar usuarios y roles."],
]
for row_idx, row in enumerate(role_text):
    for col_idx, text in enumerate(row):
        replace_para_text(role_table.cell(row_idx, col_idx).paragraphs[0], text)

# Compact, readable TOC styles that fit the entries on one page.
for name in ("TOC 1", "TOC 2"):
    try:
        style = doc.styles[name]
    except KeyError:
        style = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    style.font.name = "Arial"
    style.font.size = Pt(9)
    style.paragraph_format.space_before = Pt(0)
    style.paragraph_format.space_after = Pt(0)
    style.paragraph_format.line_spacing = 1.0
    style.paragraph_format.keep_with_next = False
    style.paragraph_format.left_indent = Inches(0 if name == "TOC 1" else 0.22)

# Ask Word to refresh the live TOC and page-number fields when opened.
settings = doc.settings.element
update_fields = settings.find(qn("w:updateFields"))
if update_fields is None:
    update_fields = OxmlElement("w:updateFields")
    settings.append(update_fields)
update_fields.set(qn("w:val"), "true")

doc.save(PATH)
print(PATH)
