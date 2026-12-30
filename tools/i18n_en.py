# Textos en inglés de la web. Clave = texto exacto en español; valor = traducción.
# Para añadir un idioma: copiar este archivo como i18n_<código>.py y traducir los valores.

LANG = 'en'
LOCALE = 'en_GB'
DIR = 'en'                      # carpeta donde se publica
SECTORS_DIR = 'sectors'         # carpeta de las páginas de sector dentro de DIR
PRIVACY = 'privacy.html'
RTL = False                     # True solo para idiomas de derecha a izquierda (árabe)
JSONLD = {'country': 'Spain', 'knows': ['Resource Automation', 'Process automation', 'Applied artificial intelligence', 'Tool integration']}

# Contacto mientras Fini no esté disponible en este idioma
CONTACT_TALK = "mailto:info@skurx.es?subject=Let%27s%20talk%20-%20SKURX%20SYSTEMS"
CONTACT_AUDIT = "mailto:info@skurx.es?subject=Initial%20Operational%20Audit%20-%20SKURX%20SYSTEMS"

# ---------------------------------------------------------------- Comunes
COMMON = {
    'Siguiente sección': 'Next section',
    'Volver a la página principal': 'Back to home page',
    'Volver arriba': 'Back to top',
    'Saltar al contenido': 'Skip to content',
    'CAPACIDAD LIBERADA': 'CAPACITY RELEASED',
    'Quiénes somos': 'Who we are',
    'Qué hacemos': 'What we do',
    'Cómo lo hacemos': 'How we work',
    'Sectores': 'Sectors',
    'Hablemos': "Let's talk",
    'SKURX SYSTEMS - AUTOMATIZACIÓN DE RECURSOS': 'SKURX SYSTEMS - RESOURCE AUTOMATION',
    'Privacidad': 'Privacy',
    'El trabajo bien hecho': 'Good work',
    'no hace ruido.': 'makes no noise.',
    'Todo sigue en marcha, aunque ya no quede nadie en la oficina.': "Everything keeps running, even when there's no one left in the office.",
    'SKURX SYSTEMS, inicio': 'SKURX SYSTEMS, home',
    'Navegación principal': 'Main navigation',
    'Idioma': 'Language',
}

# ---------------------------------------------------------------- Portada
HOME = {
    'SKURX SYSTEMS | Automatización de Recursos': 'SKURX SYSTEMS | Resource Automation',
    'SKURX SYSTEMS libera la capacidad que las empresas pierden en trabajo manual con automatización, conexión de herramientas e IA aplicada. Para empresas de toda España.':
        'SKURX SYSTEMS frees up the capacity companies lose to manual work, with automation, tool integration and applied AI. For companies across Spain.',
    'SKURX SYSTEMS — Comprender antes de proponer.': 'SKURX SYSTEMS — Understand before proposing.',
    'AUTOMATIZACIÓN DE RECURSOS': 'RESOURCE AUTOMATION',
    'Comprender antes de proponer.': 'Understand before proposing.',
    'La mayoría de las empresas no necesitan más herramientas. Necesitan saber dónde se les escapa el tiempo, la información y la atención.':
        "Most companies don't need more tools. They need to know where their time, information and attention are slipping away.",
    'SKURX SYSTEMS identifica dónde se pierde capacidad y la convierte en sistemas de trabajo más claros, conectados y eficientes.':
        'SKURX SYSTEMS finds where capacity is being lost and turns it into clearer, connected and more efficient ways of working.',
    'Tareas manuales': 'Manual tasks',
    'Información dispersa': 'Scattered information',
    'Herramientas aisladas': 'Disconnected tools',
    'Seguimiento pendiente': 'Follow-ups left hanging',
    'Datos copiados a mano': 'Data copied by hand',
    'Dependencia de personas': 'Reliance on individuals',
    'QUÉ HACEMOS': 'WHAT WE DO',
    'De la fricción': 'From friction',
    'a la': 'to',
    'capacidad.': 'capacity.',
    'Detectamos dónde pierde capacidad tu empresa y la liberamos con automatización, herramientas conectadas e inteligencia artificial aplicada donde tiene sentido.':
        'We find where your company is losing capacity and free it up with automation, connected tools and applied artificial intelligence where it makes sense.',
    'Flujos de trabajo dispersos que convergen en capacidad real.': 'Scattered workflows converging into real capacity.',
    'NUESTROS SERVICIOS': 'OUR SERVICES',
    'La herramienta viene después.': 'The tool comes later.',
    'Automatización': 'Automation',
    'Convertimos las tareas repetitivas en procesos automáticos, con las reglas que definimos contigo.':
        'We turn repetitive tasks into automatic processes, following rules we define with you.',
    'IA aplicada': 'Applied AI',
    'Para lo que una regla no resuelve: la IA potencia a tu equipo, no lo sustituye.':
        "For what a rule can't solve: AI strengthens your team, it doesn't replace it.",
    'Conexión de herramientas': 'Tool integration',
    'Conectamos tus herramientas para que la información pase de una a otra sin que nadie intervenga.':
        'We connect your tools so information flows from one to the next without anyone having to step in.',
    'CÓMO LO HACEMOS': 'HOW WE WORK',
    'Primero comprender.': 'First, understand.',
    'Después': 'Then,',
    'intervenir.': 'act.',
    'No partimos de una tecnología, sino de una pregunta: ¿dónde está perdiendo capacidad tu empresa y por qué?':
        "We don't start from a technology but from a question: where is your company losing capacity, and why?",
    'Entender': 'Understand',
    'Conocemos tu empresa desde dentro, observando cómo trabaja tu equipo cada día.':
        'We get to know your company from the inside, watching how your team works every day.',
    'Analizar': 'Analyze',
    'Localizamos dónde se pierde tiempo, información o clientes potenciales, y por qué.':
        'We pinpoint where time, information or potential clients are being lost, and why.',
    'Proponer': 'Propose',
    'Te decimos qué cambiaríamos y qué no merece la pena tocar.': "We tell you what we would change and what isn't worth touching.",
    'Implantar': 'Implement',
    'Lo ponemos en marcha, lo probamos contigo y lo ajustamos hasta que funcione como tu equipo necesita.':
        'We put it in place, test it with you and fine-tune it until it works the way your team needs.',
    'EL PRIMER PASO': 'THE FIRST STEP',
    'Auditoría Operativa Inicial': 'Initial Operational Audit',
    'En una semana analizamos cómo trabaja tu empresa y te entregamos un mapa claro: qué consume capacidad, qué se puede automatizar y en qué orden. El informe es tuyo, decidas lo que decidas.':
        'In one week we analyze how your company works and give you a clear map: what consumes capacity, what can be automated and in what order. The report is yours, whatever you decide.',
    'Solicitar auditoría': 'Request an audit',
    'Documentado': 'Documented',
    'Cada flujo explicado en lenguaje claro.': 'Every workflow explained in plain language.',
    'A nombre de tu empresa': "In your company's name",
    'Cuentas, herramientas y datos son tuyos.': 'Accounts, tools and data are yours.',
    'Auditable': 'Auditable',
    'Puedes ver qué ha hecho cada automatización y cuándo.': 'You can see what each automation has done and when.',
    'Sin dependencia': 'No lock-in',
    'Si dejamos de trabajar juntos, todo sigue siendo tuyo.': 'If we stop working together, everything is still yours.',
    'EJEMPLOS POR SECTOR': 'EXAMPLES BY SECTOR',
    'Cómo se ve en la práctica.': 'What it looks like in practice.',
    'Escenarios ilustrativos basados en situaciones habituales. Trabajamos con empresas de cualquier sector, en toda España.':
        'Illustrative scenarios based on everyday situations. We work with companies in any sector, all across Spain.',
    'INMOBILIARIAS': 'REAL ESTATE',
    'Cada consulta sin respuesta es una visita que no ocurre.': 'Every unanswered inquiry is a viewing that never happens.',
    'Entra una consulta desde un portal.': 'An inquiry comes in from a property portal.',
    'Recibe respuesta con la información del inmueble.': 'It gets a reply with the property details.',
    'Queda registrada y asignada a un agente.': 'It is logged and assigned to an agent.',
    'El agente empieza el día con el seguimiento preparado.': 'The agent starts the day with the follow-up ready.',
    'GESTORÍAS': 'ACCOUNTING FIRMS',
    'Menos tiempo persiguiendo papeles. Más tiempo asesorando.': 'Less time chasing paperwork. More time advising.',
    'Día 1': 'Day 1',
    'Se pide al cliente la documentación que falta.': 'The client is asked for the missing documents.',
    'Día 3': 'Day 3',
    'Si no ha llegado, sale un recordatorio.': "If they haven't arrived, a reminder goes out.",
    'Al llegar': 'On arrival',
    'Se clasifica y se archiva en su expediente.': "They are sorted and filed in the client's record.",
    'Listo': 'Done',
    'El gestor recibe el aviso: expediente completo.': 'The advisor gets the alert: file complete.',
    'AUTOMOCIÓN': 'AUTOMOTIVE',
    'Un interesado que espera es un coche que se vende en otro sitio.': 'A buyer left waiting is a car sold somewhere else.',
    'Consulta sobre un vehículo desde un portal.': 'An inquiry about a vehicle comes in from a portal.',
    'Respuesta con ficha, precio y opción de cita.': 'A reply with specs, price and an option to book.',
    'Se registra y se asigna a un comercial.': 'It is logged and assigned to a salesperson.',
    'Día antes': 'Day before',
    'Recordatorio automático de la prueba o la visita.': 'Automatic reminder of the test drive or visit.',
    'MÁS SECTORES': 'MORE SECTORS',
    # Portada (PR #74–#76): titular, botones y Revisión exprés
    'COMPRENDER ANTES DE PROPONER': 'UNDERSTAND BEFORE PROPOSING',
    'Automatizamos lo que le roba tiempo a tu empresa.': 'We automate what’s eating up your company’s time.',
    'Cuéntanos tu caso': 'Tell us about your case',
    'Cómo trabajamos': 'How we work',
    'PARA EMPEZAR': 'TO START',
    'Revisión exprés gratuita · 20 minutos': 'Free express review · 20 minutes',
    'Nos cuentas cómo trabajáis y te señalamos una o dos fugas concretas de tiempo o de clientes. Sin coste y sin compromiso. Si vemos que merece la pena ir a fondo, te proponemos la auditoría.': 'You tell us how you work and we point out one or two specific places where you’re losing time or clients. Free of charge and with no commitment. If we see it’s worth going deeper, we’ll suggest the audit.',
    'Pedir revisión exprés gratuita': 'Request a free express review',
    'PARA IR A FONDO': 'TO GO DEEPER',
}

# ---------------------------------------------------------------- Privacidad
PRIVACY_TEXT = {
    'Política de privacidad | SKURX SYSTEMS': 'Privacy policy | SKURX SYSTEMS',
    'Cómo trata SKURX SYSTEMS los datos que compartes a través de skurx.es y de su asistente Fini.':
        'How SKURX SYSTEMS handles the data you share through skurx.es.',
    'Volver': 'Back',
    'INFORMACIÓN LEGAL': 'LEGAL INFORMATION',
    'Política de privacidad': 'Privacy policy',
    'Última actualización: 26 de septiembre de 2026': 'Last updated: 27 September 2026',
    'Quién es el responsable': 'Who is responsible',
    'El responsable del tratamiento de tus datos es ': 'The controller of your data is ',
    ', que desarrolla su actividad bajo el nombre comercial ': ', who trades under the name ',
    '. Para cualquier cuestión sobre tus datos puedes escribir a ': '. For any question about your data, write to ',
    'Qué datos tratamos': 'What data we process',
    'Solo los que tú decides compartir con nosotros:': 'Only what you choose to share with us:',
    'A través de Fini': 'Through Fini',
    ', el asistente de la web: tu nombre, la forma de contacto que elijas (correo o teléfono), tu horario preferido y lo que nos cuentes sobre tu empresa y tu situación, junto con la conversación completa.':
        ", the site's assistant (currently in Spanish only): your name, the contact method you choose (email or phone), your preferred time and what you tell us about your company and your situation, together with the full conversation.",
    'Por correo electrónico': 'By email',
    ': los datos que incluyas en tu mensaje.': ': the details you include in your message.',
    'No te pedimos datos especialmente sensibles. Te rogamos que no los incluyas en la conversación.':
        'We do not ask for special categories of data. Please do not include them in your messages.',
    'Para qué los usamos': 'What we use it for',
    'Para atender tu consulta, ponernos en contacto contigo y, si lo solicitas, preparar una propuesta. No los usamos para enviarte publicidad ni los vendemos o cedemos a terceros con fines comerciales.':
        'To answer your inquiry, get in touch with you and, if you ask us to, prepare a proposal. We do not use it to send you advertising, and we do not sell it or pass it on to third parties for commercial purposes.',
    'Base legal': 'Legal basis',
    'Tratamos tus datos porque tú nos los envías voluntariamente para que te contactemos (tu consentimiento) y, cuando corresponde, para aplicar a petición tuya medidas previas a un posible contrato.':
        'We process your data because you send it to us voluntarily so that we can contact you (your consent) and, where applicable, to take steps at your request prior to a possible contract.',
    'Cuánto tiempo los conservamos': 'How long we keep it',
    'El tiempo necesario para atender tu consulta. Si no llegamos a trabajar juntos, los eliminamos como máximo doce meses después del último contacto. Si iniciamos una relación profesional, los conservaremos mientras dure y durante los plazos que exija la ley.':
        "As long as needed to answer your inquiry. If we don't end up working together, we delete it no later than twelve months after our last contact. If we start a professional relationship, we keep it for as long as it lasts and for the periods required by law.",
    'Quién más interviene': 'Who else is involved',
    'Para que la web y el asistente funcionen nos apoyamos en proveedores que solo tratan los datos para prestarnos su servicio:':
        'To run the website and the assistant we rely on providers that only process data to deliver their service to us:',
    ': envía a nuestro correo la conversación que confirmas en Fini.': ': sends the conversation you confirm in Fini to our inbox.',
    ': aloja el correo info@skurx.es.': ': hosts the info@skurx.es mailbox.',
    ': cuenta las visitas de forma anónima y sin cookies, para saber cuántas personas entran en la web y qué páginas ven.':
        ': counts visits anonymously and without cookies, so we know how many people come to the website and which pages they view.',
    ': aloja la web y puede registrar datos técnicos de conexión, como la dirección IP, por motivos de seguridad.':
        ': hosts the website and may log technical connection data, such as your IP address, for security reasons.',
    'Algunos de estos proveedores pueden tratar datos fuera del Espacio Económico Europeo. En ese caso, la transferencia debe ampararse en las garantías que prevé el Reglamento General de Protección de Datos.':
        'Some of these providers may process data outside the European Economic Area. In that case, the transfer must be covered by the safeguards set out in the General Data Protection Regulation.',
    'Lo que se guarda en tu navegador': 'What is stored in your browser',
    'Fini guarda la conversación en tu propio navegador durante un máximo de treinta días, para que puedas retomarla si vuelves. Esa información no nos llega hasta que confirmas el envío, y puedes borrarla en cualquier momento eliminando los datos del sitio en tu navegador. La web no utiliza cookies de publicidad ni de analítica.':
        'Fini stores the conversation in your own browser for up to thirty days, so you can pick it up again if you come back. We do not receive that information until you confirm sending it, and you can delete it at any time by clearing the site data in your browser. The website does not use advertising or analytics cookies.',
    'Tus derechos': 'Your rights',
    'Puedes pedirnos acceder a tus datos, corregirlos, eliminarlos, oponerte a su tratamiento, limitarlo, recibirlos en un formato portable o retirar tu consentimiento en cualquier momento. Solo tienes que escribir a ':
        'You can ask us to access, correct or delete your data, object to or restrict its processing, receive it in a portable format, or withdraw your consent at any time. Just write to ',
    'Si consideras que no hemos tratado bien tus datos, puedes presentar una reclamación ante la Agencia Española de Protección de Datos (':
        'If you believe we have not handled your data properly, you can lodge a complaint with the Spanish Data Protection Agency (',
    'Cambios en esta política': 'Changes to this policy',
    'Si cambiamos algo relevante, lo actualizaremos en esta página indicando la fecha de la última revisión.':
        'If we change anything significant, we will update this page and show the date of the latest revision.',
}

# ---------------------------------------------------------------- Páginas de sector (plantilla)
SECTOR_UI = {
    'title': 'Automation for {plural} | SKURX SYSTEMS',
    'desc': 'Automation and AI for {plural}. {desc}',
    'crumb': 'SECTORS',
    'pains_eyebrow': 'WHERE CAPACITY IS LOST',
    'fix': 'WHAT WE DO',
    'flow_eyebrow': 'IN PRACTICE',
    'flow_h2': 'An ordinary day,<br>with the system running.',
    'flow_note': 'Illustrative scenario based on everyday situations.',
    'control_eyebrow': 'NO BLACK BOXES',
    'audit_h3': 'Initial Operational Audit for {plural}',
    'audit_tail': 'We give you a clear map of what to automate and in what order. The report is yours, whatever you decide.',
    'audit_btn': 'Request an audit',
    'ba_before_alt': 'Before: living room and kitchen of an old apartment, separated by a partition wall, with dark furniture, dated tiles and little light.',
    'ba_after_alt': 'After: the same apartment renovated, with an open-plan kitchen and living room, an island, wooden floors and warm light.',
    'ba_before': 'BEFORE', 'ba_after': 'AFTER',
    'ba_aria': 'Compare before and after',
    'ba_caption': 'Slide to compare. Computer-generated example image.',
    'blocks_eyebrow': 'AUTOMATION BLOCKS',
    'blocks_h2': 'Three common problems.<br>One block for each.',
    'blocks_intro': 'Each block solves a single problem, in 2 or 3 weeks, with the tools you already use. Before we start, we tailor it to your business and give you a fixed price in writing.',
    'block': 'BLOCK',
    'incl': 'INCLUDES',
    'excl': 'DOES NOT INCLUDE',
    'weeks': '2-3 weeks',
    'training': 'Training included',
    'fit_b': 'We tailor it to your business in the free express review.',
    'fit_p': 'In 20 minutes we see whether one of these blocks fits you or what would need to change.',
}

# ---------------------------------------------------------------- Ilustración de la portada
SVG = {
    'Tareas manuales': 'Manual tasks',
    'Información dispersa': 'Scattered information',
    'Herramientas aisladas': 'Disconnected tools',
    'Seguimiento pendiente': 'Follow-ups left hanging',
    'Datos copiados a mano': 'Data copied by hand',
    'Dependencia de personas': 'Reliance on individuals',
    'CAPACIDAD': 'REAL',
    'REAL': 'CAPACITY',
}
