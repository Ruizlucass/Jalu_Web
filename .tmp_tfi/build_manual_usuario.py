from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path

ROOT=Path(r'C:\Users\tesei\Desktop\Jalu_Web')
OUT=ROOT/'Manual_Usuario_Jalu.docx'; LOGO=ROOT/'public'/'img'/'Logo-Jalu.png'
doc=Document(); sec=doc.sections[0]
sec.page_width,sec.page_height=Inches(8.27),Inches(11.69)
sec.top_margin,sec.bottom_margin=Inches(.68),Inches(.62); sec.left_margin,sec.right_margin=Inches(.78),Inches(.78)
sec.different_first_page_header_footer=True
RED='C51F2A'; DARK='222222'; MUTED='626262'; GOLD='B08016'
for nm in ['Normal','Title','Subtitle','Heading 1','Heading 2']:
 s=doc.styles[nm]; s.font.name='Arial'; s._element.rPr.rFonts.set(qn('w:eastAsia'),'Arial')
lang=OxmlElement('w:lang'); lang.set(qn('w:val'),'es-AR'); doc.styles['Normal']._element.rPr.append(lang)
doc.styles['Normal'].font.size=Pt(10); doc.styles['Normal'].font.color.rgb=RGBColor.from_string(DARK); doc.styles['Normal'].paragraph_format.space_after=Pt(4); doc.styles['Normal'].paragraph_format.line_spacing=1.05
doc.styles['Title'].font.size=Pt(28); doc.styles['Title'].font.bold=True; doc.styles['Title'].font.color.rgb=RGBColor.from_string(DARK)
doc.styles['Heading 1'].font.size=Pt(17); doc.styles['Heading 1'].font.bold=True; doc.styles['Heading 1'].font.color.rgb=RGBColor.from_string(RED); doc.styles['Heading 1'].paragraph_format.space_before=Pt(2); doc.styles['Heading 1'].paragraph_format.space_after=Pt(7); doc.styles['Heading 1'].paragraph_format.keep_with_next=True
doc.styles['Heading 2'].font.size=Pt(11.5); doc.styles['Heading 2'].font.bold=True; doc.styles['Heading 2'].font.color.rgb=RGBColor.from_string(DARK); doc.styles['Heading 2'].paragraph_format.space_before=Pt(6); doc.styles['Heading 2'].paragraph_format.space_after=Pt(3); doc.styles['Heading 2'].paragraph_format.keep_with_next=True

def shade(cell,fill):
 tcPr=cell._tc.get_or_add_tcPr(); x=OxmlElement('w:shd'); x.set(qn('w:fill'),fill); tcPr.append(x)
def pagefield(p):
 r=p.add_run(); x=OxmlElement('w:fldSimple'); x.set(qn('w:instr'),'PAGE'); r._r.addnext(x)
p=sec.footer.paragraphs[0]; p.paragraph_format.tab_stops.add_tab_stop(Inches(6.65),WD_TAB_ALIGNMENT.RIGHT)
r=p.add_run('JALU  |  Manual de usuario'); r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(MUTED)
r=p.add_run('\tPágina '); r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(MUTED); pagefield(p)
pPr=p._p.get_or_add_pPr(); borders=OxmlElement('w:pBdr'); top=OxmlElement('w:top'); top.set(qn('w:val'),'single'); top.set(qn('w:sz'),'6'); top.set(qn('w:space'),'5'); top.set(qn('w:color'),'DDDDDD'); borders.append(top); pPr.append(borders)

def para(text): return doc.add_paragraph(text)
def h(text,level=1): return doc.add_heading(text,level)
def step(label,text):
 p=doc.add_paragraph(); p.paragraph_format.left_indent=Inches(.18); p.paragraph_format.first_line_indent=Inches(-.18); p.paragraph_format.space_after=Pt(3); r=p.add_run(label+' '); r.bold=True; r.font.color.rgb=RGBColor.from_string(RED); p.add_run(text); return p
def cap(text):
 t=doc.add_table(rows=1,cols=1); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False; t.columns[0].width=Inches(6.6); c=t.cell(0,0); c.width=Inches(6.6); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER; shade(c,'F8F3F3')
 p=c.paragraphs[0]; p.paragraph_format.space_before=Pt(2); p.paragraph_format.space_after=Pt(2); r=p.add_run('CAPTURA A INCORPORAR  '); r.bold=True; r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(RED); r=p.add_run(text); r.font.size=Pt(8.5); r.font.color.rgb=RGBColor.from_string(MUTED)
 tcPr=c._tc.get_or_add_tcPr(); bs=OxmlElement('w:tcBorders'); left=OxmlElement('w:left'); left.set(qn('w:val'),'single'); left.set(qn('w:sz'),'20'); left.set(qn('w:color'),RED); bs.append(left); tcPr.append(bs)
 doc.add_paragraph().paragraph_format.space_after=Pt(0)
def newpage(): doc.add_page_break()

# Portada
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(78); p.paragraph_format.space_after=Pt(30); p.add_run().add_picture(str(LOGO),width=Inches(2.55))
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(12); r=p.add_run('MANUAL DE USUARIO'); r.bold=True; r.font.name='Arial'; r.font.size=Pt(26); r.font.color.rgb=RGBColor.from_string(DARK)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=p.add_run('Aplicación web Jalu'); r.font.name='Arial'; r.font.size=Pt(17); r.font.color.rgb=RGBColor.from_string(RED)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(18); r=p.add_run('Guía de uso para clientes, personal administrador\ny superadministrador'); r.font.size=Pt(11); r.font.color.rgb=RGBColor.from_string(MUTED)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(110); r=p.add_run('JALU  ·  Tucumán, Argentina'); r.bold=True; r.font.size=Pt(10); r.font.color.rgb=RGBColor.from_string(GOLD)

# Índice (página 2)
newpage(); h('Índice del Manual de Usuario',1)
items=[('1. Alcance y requisitos','3'),('2. Inicio y navegación','4'),('3. Registro e inicio de sesión','5'),('4. Menú y selección de productos','6'),('5. Realizar un pedido','7'),('6. Árabe Libre y reservas','8'),('7. Mis solicitudes y cancelaciones','9'),('8. Panel de administración y dashboard','10'),('9. Productos y ofertas','11'),('10. Gestión de pedidos y reservas','12'),('11. Reportes e historial','13'),('12. Usuarios, roles y cierre de sesión','14')]
for title,pg in items:
 p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(7); p.paragraph_format.tab_stops.add_tab_stop(Inches(6.55),WD_TAB_ALIGNMENT.RIGHT,WD_TAB_LEADER.DOTS); r=p.add_run(title); r.bold=True; r.font.size=Pt(10.5); p.add_run('\t'+pg).bold=True
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(20); r=p.add_run('Cómo completar las capturas'); r.bold=True; r.font.color.rgb=RGBColor.from_string(RED)
para('En los recuadros se describe la pantalla o el botón que conviene mostrar. Reemplazá cada indicación por una captura actual de la aplicación.')

# Página 3
newpage(); h('1. Alcance y requisitos',1)
para('Jalu reúne información del restaurante y herramientas para consultar el menú, iniciar sesión, realizar pedidos, reservar mesas y revisar solicitudes. El panel privado permite al personal gestionar productos, ofertas, pedidos y reservas; ciertas opciones se reservan al rol superadministrador.')
h('1.1 Requisitos de uso',2)
step('Dispositivo.','Computadora, tableta o celular con un navegador actualizado.')
step('Conexión.','Se necesita acceso a Internet para cargar datos y enviar solicitudes.')
step('Cuenta.','El menú y la información pública se pueden consultar sin ingresar. Para revisar “Mis solicitudes” hace falta iniciar sesión; el sistema también puede solicitar la cuenta al confirmar otras operaciones.')
h('1.2 Tipos de acceso',2)
para('El cliente usa el sitio público. El rol admin ingresa al panel para tareas operativas. El superadmin dispone además de las pantallas de usuarios y roles. Si una cuenta no tiene permisos para un panel, la aplicación muestra “Acceso denegado” y permite volver al inicio.')
cap('Mostrar el inicio público y, en otra captura, el mensaje de acceso denegado que aparece para una cuenta sin permisos.')

# Página 4
newpage(); h('2. Inicio y navegación',1)
para('En la página de inicio se presentan la marca Jalu, los accesos al menú y a las solicitudes, productos destacados, promociones, sucursales e información del restaurante. El botón flotante de WhatsApp abre el canal de contacto configurado.')
h('2.1 Botones y secciones del encabezado',2)
step('Logo / Inicio.','Vuelve a la página principal.')
step('Menú.','Abre la carta con categorías y productos disponibles.')
step('Árabe Libre.','Muestra la propuesta de esa experiencia y el acceso para reservar.')
step('Pedidos y Reservas.','Abren los formularios para iniciar cada solicitud.')
step('Sobre nosotros.','Muestra la presentación de Jalu y sus sucursales.')
step('Iniciar sesión / Registrarse.','Abren el formulario de acceso o de alta de una cuenta.')
step('Mis solicitudes / Panel / Cerrar sesión.','Con una sesión activa aparecen los accesos que corresponden a la cuenta y a su rol.')
h('2.2 Navegación desde el celular',2)
para('En una pantalla angosta, tocá el botón con tres líneas para desplegar las mismas secciones. El menú se cierra al elegir una opción; el botón cambia a una cruz mientras está abierto.')
cap('Capturar el encabezado completo de escritorio y el menú desplegado en celular. Incluir botones antes y después de iniciar sesión si es posible.')

# Página 5
newpage(); h('3. Registro e inicio de sesión',1)
h('3.1 Iniciar sesión',2)
para('Tocá “Iniciar sesión” en el encabezado y completá correo electrónico y contraseña. El botón “Ingresar” envía los datos; durante la espera se muestra “Ingresando…”. Si el acceso es correcto, se cierra la ventana y aparece la cuenta en la barra.')
para('Si los datos son incorrectos, el correo no es válido, falta confirmar el correo o no hay conexión, aparece un mensaje debajo del formulario. El botón “×” cierra la ventana; también se puede cerrar tocando el fondo oscuro o presionando Esc. El enlace “Registrarse” cambia al formulario de alta.')
para('El formulario muestra “¿Olvidaste tu contraseña?”, pero en la versión actual ese botón no ejecuta una recuperación. Para volver a la cuenta, se debe usar el alta solo si aún no hay usuario registrado o contactar al administrador del sitio.')
h('3.2 Crear una cuenta',2)
para('Tocá “Registrarse” y completá nombre, correo, contraseña y confirmación. Ambos campos de contraseña deben coincidir y la clave debe tener al menos seis caracteres. “Crear cuenta” envía el registro; mientras procesa aparece “Creando cuenta…”.')
para('Si el correo ya está registrado, no tiene un formato válido o la clave no cumple la longitud, la pantalla informa el error. El botón “¿Ya tenés una cuenta? Iniciá sesión” vuelve al acceso. Al completar el registro correctamente, la ventana se cierra y la sesión queda disponible.')
cap('Capturar por separado la ventana “Iniciar sesión” y la ventana “Crear cuenta”, incluyendo los botones para cambiar entre ambos formularios y los mensajes de validación.')

# Página 6
newpage(); h('4. Menú y selección de productos',1)
para('En “Menú” se muestra la carta que carga el restaurante. Cada tarjeta incluye nombre, descripción, imagen y precio. Las pestañas de categorías filtran los productos para facilitar la consulta.')
step('Elegir categoría.','Tocá una categoría para ver solo sus productos. Si no hay productos disponibles, la página informa que no hay platos en esa selección.')
step('Agregar al pedido.','En una tarjeta, tocá “Agregar al pedido”. La cantidad pasa a 1 y aparece el botón para agregar más.')
step('Ajustar cantidad.','Usá “−” para quitar una unidad o “Agregar otro” para sumar una. El resumen indica cantidad y selección acumulada.')
step('Continuar.','Tocá “Agregar selección al pedido” para abrir Pedidos con esos productos y cantidades.')
step('Reintentar.','Si falla la carga del menú actualizado, “Reintentar” vuelve a consultar los productos. Mientras tanto, la aplicación puede mostrar la carta anterior, cuyos precios podrían estar desactualizados.')
para('Las ofertas visibles pueden aparecer como banners. Los productos desactivados por falta de stock no se publican para pedidos.')
cap('Capturar el menú con pestañas de categorías, una tarjeta con cantidad seleccionada, los controles “−” y “Agregar otro”, y el resumen con el botón de continuar.')

# Página 7
newpage(); h('5. Realizar un pedido',1)
para('La pantalla “Pedidos” permite armar una solicitud, elegir dónde y cómo recibirla y enviarla para que el personal la gestione. Revisá el resumen antes de confirmar.')
h('5.1 Completar la solicitud',2)
step('Productos.','Agregá platos, modificá cantidades y revisá el subtotal. Los productos se cargan desde el menú vigente.')
step('Sucursal y oferta.','Elegí la sucursal. Si hay ofertas aplicables, seleccioná una o “Sin oferta”; el total se actualiza según la promoción elegida.')
step('Datos de contacto.','Completá nombre y teléfono. Si el formulario solicita inicio de sesión, ingresá o registrate antes de continuar.')
step('Entrega.','Elegí delivery o Take Away. Para delivery, completá la dirección; para retiro, se indica la sucursal elegida.')
step('Pago.','Elegí efectivo o transferencia. Esta selección se guarda con el pedido para que el personal pueda registrar el cobro al finalizarlo.')
step('Observaciones.','Podés seleccionar indicaciones rápidas y escribir un detalle adicional. La observación tiene un límite de 200 caracteres.')
h('5.2 Confirmar o corregir',2)
para('“Confirmar pedido” abre una ventana con un resumen de nombre, teléfono, sucursal, pago, entrega, dirección, productos, observaciones y total. Elegí “Sí, confirmar pedido” para enviarlo; “Volver” permite corregir. Al finalizar, aparece un mensaje con el acceso a “Mis solicitudes”.')
cap('Capturar el formulario lleno y la ventana de revisión previa, con “Volver” y “Sí, confirmar pedido”. Usar datos ficticios.')

# Página 8
newpage(); h('6. Árabe Libre y reservas',1)
h('6.1 Árabe Libre',2)
para('La página “Árabe Libre” presenta la experiencia, muestra qué incluye y tiene el botón “Reservar mesa”. Al tocarlo, se abre el formulario de Reservas para completar día, sucursal y datos de la visita.')
h('6.2 Solicitar una reserva',2)
step('Seleccionar sucursal.','Elegí la sede donde querés asistir; esa elección permite mostrar las opciones correspondientes.')
step('Elegir fecha y hora.','Usá el calendario para elegir un día disponible y seleccioná uno de los horarios habilitados. Los turnos se ofrecen en intervalos de 30 minutos y el calendario limita la anticipación a aproximadamente tres meses.')
step('Indicar personas y contacto.','Completá la cantidad de personas, nombre, teléfono y correo cuando se soliciten. Podés agregar comentarios para el restaurante.')
step('Revisar y confirmar.','Controlá los datos de la ventana de resumen y confirmá la solicitud. Si falta un dato o el turno ya no está disponible, corregilo y volvé a intentar.')
para('La sección puede informar que ya existe una reserva activa o que se alcanzó el límite permitido para ese día. En ese caso, revisá “Mis solicitudes” o elegí otra fecha.')
cap('Capturar la página de Árabe Libre con “Reservar mesa” y el formulario de reserva mostrando sucursal, calendario, turnos y resumen de confirmación.')

# Página 9
newpage(); h('7. Mis solicitudes y cancelaciones',1)
para('“Mis solicitudes” reúne los pedidos y las reservas de la cuenta. Si no hay sesión iniciada, aparece el botón “Iniciar sesión”; al tocarlo se abre la ventana de acceso.')
step('Actualizar solicitudes.','El botón “Actualizar solicitudes” vuelve a consultar el estado y los datos guardados. También se reflejan los cambios realizados por el personal.')
step('Consultar pedidos.','Cada pedido muestra su detalle y estado, como pendiente, confirmado, finalizado o cancelado.')
step('Consultar reservas.','Cada reserva muestra fecha, hora, sucursal, personas y su estado actual.')
step('Cancelar.','Si todavía está dentro del plazo, tocá “Cancelar” en la tarjeta. La aplicación muestra “Volver” para abandonar la acción o “Sí, cancelar” para confirmarla.')
para('El pedido puede cancelarse durante los primeros 5 minutos desde que se realizó. La reserva puede cancelarse durante la primera hora. Un contador indica cuánto tiempo queda; después del plazo, la opción deja de estar disponible.')
cap('Capturar “Mis solicitudes” con ejemplos de un pedido y una reserva, sus estados, el botón de actualización y el cuadro de confirmación de cancelación.')

# Página 10
newpage(); h('8. Panel de administración y dashboard',1)
h('8.1 Acceder al panel',2)
para('Iniciá sesión con una cuenta autorizada y tocá “Panel” en el encabezado. El rol admin puede gestionar las secciones operativas. El superadmin accede además a usuarios y roles. En el panel, la barra lateral contiene Dashboard, Menú / productos, Ofertas, Pedidos, Reservas y Reportes; “Volver a Jalu” regresa al sitio público.')
para('En celular, el botón de menú abre o cierra las opciones del panel. El encabezado muestra la cuenta activa. Si el permiso no corresponde, el sistema bloquea el acceso.')
h('8.2 Dashboard',2)
para('El dashboard concentra indicadores de pedidos y reservas, actividad reciente, distribución por estado y resumen de ventas. “Actualizar” vuelve a cargar los datos. Las tarjetas y gráficos cambian de acuerdo con los registros guardados.')
step('Período de ventas.','“Mes actual”, “Mes anterior” y “Elegir fechas” muestran los cobros del período seleccionado. Con fechas personalizadas, completá “Desde” y “Hasta”.')
step('Descargar informe.','“Descargar informe de este período” genera un PDF con el resumen de ventas filtrado. La descarga se habilita cuando los datos están disponibles.')
cap('Capturar el panel con la navegación lateral y el dashboard; incluir los filtros de ventas, el resumen de cobros y el botón de descarga PDF.')

# Página 11
newpage(); h('9. Productos y ofertas',1)
h('9.1 Menú / productos',2)
step('Crear plato.','Completá nombre, descripción, precio en ARS y categoría; podés adjuntar una foto y marcar “Producto disponible”. “Guardar” registra el plato; “Limpiar” reinicia el formulario.')
step('Editar plato.','“Editar plato” carga sus datos en el formulario. Guardá los cambios o usá “Cancelar edición” para salir del modo de edición.')
step('Buscar y filtrar.','El campo de búsqueda localiza por nombre. Los selectores filtran por categoría y por disponibilidad, incluidos disponibles y agotados o desactivados.')
step('Publicar o desactivar.','“Desactivar por falta de stock” oculta el plato del menú público sin borrar sus datos; “Volver a publicar” lo vuelve a mostrar.')
step('Eliminar definitivamente.','Borra el producto de forma permanente. Usá esta acción solo cuando el registro ya no deba conservarse.')
para('El listado también ofrece “Actualizar” para volver a cargar los productos. El formulario acepta imágenes de hasta 5 MB.')
h('9.2 Ofertas',2)
para('Para crear una oferta, cargá una imagen y completá las fechas “Desde” y “Hasta”. “Crear oferta” la guarda; la aplicación muestra si está programada, habilitada o vencida. “Actualizar” vuelve a cargar el listado. “Editar oferta” abre sus fechas y permite reemplazar la imagen; “Guardar cambios” confirma la edición y “Cancelar” la abandona. “Eliminar oferta” quita el banner.')
cap('Capturar el formulario de producto con sus campos y acciones, los filtros del listado y el formulario/listado de ofertas con fechas, estados, editar y eliminar.')

# Página 12
newpage(); h('10. Gestión de pedidos y reservas',1)
h('10.1 Pedidos del día',2)
para('La sección Pedidos muestra las solicitudes activas con cliente, fecha de registro, contacto, sucursal, modalidad de entrega, pago elegido, dirección, detalle, observaciones y total. “Actualizar” consulta nuevamente los pedidos.')
step('Confirmar pedido.','En un pedido pendiente, “Confirmar pedido” cambia su estado a confirmado. Aparece una confirmación antes de aplicar el cambio.')
step('Marcar finalizado.','En un pedido confirmado, “Marcar finalizado” lo mueve al historial. El sistema registra el cobro según el medio de pago que seleccionó el cliente.')
step('Cancelar pedido.','“Cancelar pedido” abre una confirmación. Al confirmarlo, el pedido sale de la lista activa y queda en Cancelados.')
h('10.2 Reservas del día',2)
para('La sección de reservas muestra fecha y hora de la visita, personas, sucursal, contacto y comentarios. El selector de fecha permite consultar otro día y “Actualizar” vuelve a cargarlo.')
step('Confirmar reserva.','Cambia el estado de pendiente a confirmado, luego de aceptar el aviso de confirmación.')
step('Marcar finalizada.','Cierra la reserva atendida y la envía al historial de Reportes.')
step('Cancelar reserva.','La reserva se retira de la lista activa y queda registrada como cancelada. La ventana pide confirmar la acción.')
cap('Capturar las tarjetas de pedido y reserva con sus botones de confirmar, finalizar y cancelar; incluir uno de los cuadros de confirmación.')

# Página 13
newpage(); h('11. Reportes e historial',1)
para('“Reportes” reúne pedidos finalizados, reservas finalizadas y registros cancelados. Los controles de fecha permiten revisar un día, una semana o un período personalizado. “Actualizar” vuelve a cargar la información.')
step('Filtrar por plato.','En los pedidos y cancelados, el buscador permite escribir el nombre de un plato. En la pestaña de reservas ese filtro se desactiva.')
step('Elegir pestaña.','“Pedidos finalizados”, “Reservas finalizadas” y “Cancelados” cambian el listado y los totales que se muestran.')
step('Revisar totales.','El resumen presenta cantidades y montos según el tipo de registro y el período aplicado.')
step('Navegar páginas.','Si hay más de diez registros, usá “Anterior” y “Siguiente”. La pantalla indica el número de página actual.')
para('Cada tarjeta muestra los datos del registro y la fecha de finalización o cancelación. Las reservas permiten consultar la cantidad de personas; los pedidos muestran productos e importes.')
h('11.1 Registros cancelados',2)
para('La pestaña “Cancelados” permite revisar pedidos y reservas cancelados. El área “Cancelados” del panel, cuando está disponible, también permite actualizar la lista y eliminar definitivamente un registro cancelado tras una segunda confirmación. Esa eliminación no se puede revertir desde la aplicación.')
cap('Capturar los filtros de fecha, las tres pestañas, totales, buscador y paginación. Agregar otra imagen si se documenta la eliminación definitiva en Cancelados.')

# Página 14
newpage(); h('12. Usuarios, roles y cierre de sesión',1)
h('12.1 Usuarios y roles',2)
para('Estas opciones se encuentran en el panel superadmin. En “Usuarios”, el selector Estado filtra cuentas activas e inactivas. El listado muestra nombre, correo y actividad reciente de pedidos o reservas; “Actualizar” consulta otra vez la información.')
para('En “Roles”, elegí un rol en “Seleccionar rol” para listar sus usuarios y, si hace falta, buscá por nombre. El selector de cada persona cambia su permiso automáticamente. No se puede cambiar el rol de la cuenta que está usando el panel. “Actualizar” vuelve a consultar los datos.')
para('El rol cliente utiliza el sitio público. El rol admin administra las operaciones del restaurante. El superadmin posee las opciones operativas y la gestión de usuarios y roles. Asigná permisos solo a personas que deban tenerlos.')
h('12.2 Salir del panel',2)
para('Tocá “Cerrar sesión” desde el menú de usuario del encabezado. También podés tocar “Volver a Jalu” para regresar al sitio público y conservar la sesión abierta. Cerrá la sesión al terminar de usar una computadora compartida.')
h('12.3 Ayuda para completar el manual',2)
para('Reemplazá cada indicación de captura por una imagen de la aplicación con datos ficticios o protegidos. Procurá que se vean el título de la pantalla y los botones descritos. Si el diseño cambia, actualizá el texto para que coincida con la versión utilizada.')
cap('Capturar el listado de usuarios, el filtro de estado, la pantalla de roles y el menú de cuenta con “Panel”, “Mis solicitudes” y “Cerrar sesión”.')

props=doc.core_properties; props.title='Manual de Usuario Jalu'; props.subject='Guía de uso del sitio y del panel de administración de Jalu'; props.author='Jalu'
doc.save(OUT)
print(OUT)
