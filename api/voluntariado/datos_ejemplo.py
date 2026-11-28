"""Voluntariados de ejemplo: programas reales de organizaciones que trabajan en Colombia,
con el enlace a su página oficial de voluntariado.

Se insertan solo la primera vez (si la tabla está vacía). Las descripciones y requisitos son
resúmenes propios de lo que publica cada organización (revisado el 28 de noviembre de 2026);
las convocatorias abren y cierran, así que conviene revisarlas antes de la sustentación.
Para cargarlos en una base que ya tiene voluntariados: en MySQL Workbench ejecuten
DROP TABLE voluntariados;  y reinicien el servidor (python main.py).
"""

VOLUNTARIADOS = [
    {
        "actividad": "Voluntariado en distribución de ayudas",
        "organizacion": "Banco de Alimentos de Bogotá",
        "descripcion": (
            "Apoya la operación diaria del Banco de Alimentos: arma mercados, recibe, verifica, selecciona y "
            "empaca los productos que luego se entregan a organizaciones que atienden a población vulnerable."
        ),
        "requisitos": (
            "Pueden postularse personas naturales, empleados, estudiantes y pensionados (programa «Manos a la "
            "Obra»), además de empresas e instituciones. La postulación se hace en la página del Banco."
        ),
        "modalidad": "presencial",
        "ubicacion": "Bogotá",
        "enlace": "https://www.bancodealimentos.org.co/ayudanos-a-ayudar/voluntariado-corporativo/",
        "imagen": "img/voluntariado/caja-alimentos.png",
        "imagen_alt": "Caja con frutas y alimentos para entregar como ayuda",
    },
    {
        "actividad": "Voluntariado en centros de acopio",
        "organizacion": "Cruz Roja Colombiana Seccional Cundinamarca y Bogotá",
        "descripcion": (
            "En los puntos de acopio de la Cruz Roja, recibe, revisa, clasifica y empaca alimentos, "
            "medicamentos y suministros donados, y ayuda a cargarlos en los vehículos que los llevan a las "
            "zonas afectadas por el terremoto del 10 de agosto."
        ),
        "requisitos": (
            "Inscribirse en el formulario de voluntariado ciudadano de la Cruz Roja Bogotá y aceptar las "
            "condiciones de seguridad de la actividad. Punto principal: sede de la Cruz Roja, carrera 24 # 73-38."
        ),
        "modalidad": "presencial",
        "ubicacion": "Bogotá",
        "enlace": "https://bogota.gov.co/mi-ciudad/ambiente/como-ser-voluntario-en-puntos-de-donacion-y-ayudas-en-bogota-2026",
        "imagen": "img/voluntariado/voluntarios-centro-acopio.png",
        "imagen_alt": "Voluntarios con camisetas rojas y credenciales en un centro de acopio",
    },
    {
        "actividad": "Voluntariado en reconstrucción",
        "organizacion": "TECHO Colombia",
        "descripcion": (
            "Trabaja cada semana junto con las familias de asentamientos informales en proyectos de vivienda, "
            "acceso a servicios básicos e infraestructura comunitaria. TECHO es una organización fundada y "
            "sostenida por su voluntariado."
        ),
        "modalidad": "presencial",
        "ubicacion": "Varias ciudades de Colombia",
        "enlace": "https://colombia.techo.org/involucrate/",
        "imagen": "img/voluntariado/retiro-escombros.png",
        "imagen_alt": "Personas retirando escombros en una jornada de reconstrucción",
    },
    {
        "actividad": "Voluntariado de acompañamiento",
        "organizacion": "Cruz Roja Colombiana Seccional Cundinamarca y Bogotá",
        "descripcion": (
            "Acompaña a las comunidades más vulnerables como integrante de una agrupación de voluntariado de "
            "la Cruz Roja: Socorrismo, Juventud o Damas Grises. La formación incluye primeros auxilios, "
            "gestión del riesgo de desastres, derecho humanitario y trabajo comunitario."
        ),
        "requisitos": (
            "Diligenciar el formulario de ingreso, presentar una entrevista y realizar el curso de formación "
            "(tiene un costo de inscripción). Las inscripciones se abren por ciclos durante el año."
        ),
        "modalidad": "presencial",
        "ubicacion": "Bogotá y Cundinamarca",
        "enlace": "https://www.cruzrojabogota.org.co/voluntariado",
        "imagen": "img/voluntariado/acompanamiento-damnificado.png",
        "imagen_alt": "Voluntario acompañando y saludando a una persona damnificada",
    },
    {
        "actividad": "Voluntariado en primera respuesta",
        "organizacion": "Defensa Civil Colombiana",
        "descripcion": (
            "La Defensa Civil trabaja en gestión del riesgo de desastres, acción social y gestión ambiental, "
            "y sus voluntarios hacen parte de la primera respuesta ante emergencias en el país."
        ),
        "requisitos": (
            "En este momento la Defensa Civil no tiene convocatorias de incorporación abiertas; las fechas y "
            "requisitos se anuncian en sus canales oficiales."
        ),
        "modalidad": "presencial",
        "ubicacion": "Todo el país",
        "enlace": "https://www.defensacivil.gov.co/nuestra-institucion-1/voluntariado/vinculate-1",
        "imagen": "img/voluntariado/carga-suministros.png",
        "imagen_alt": "Voluntarios cargando suministros en una camioneta",
        "estado": "cerrado",  # sin convocatoria abierta: solo se ve en el panel de administración
    },
    {
        "actividad": "Voluntariado digital",
        "organizacion": "Programa Voluntarios ONU (VNU)",
        "descripcion": (
            "Apoya a distancia y a tiempo parcial proyectos de agencias de la ONU, organizaciones de la "
            "sociedad civil e instituciones públicas, con tareas específicas según tus conocimientos."
        ),
        "requisitos": (
            "Crear un perfil en la Plataforma Unificada de Voluntariado de la ONU y postularse a las "
            "oportunidades de voluntariado en línea que se publican allí."
        ),
        "modalidad": "virtual",
        "enlace": "https://app.unv.org/",
        "imagen": "img/voluntariado/voluntarios-donaciones.png",
        "imagen_alt": "Voluntarios trabajando con un portátil junto a cajas de donaciones",
    },
]
