"""Noticias de ejemplo, tomadas de fuentes oficiales (.gov.co), con el enlace a la publicación original.

Se insertan solo la primera vez (si la tabla está vacía). Los textos son resúmenes propios de
cada publicación; las cifras y fechas son las que publicó cada entidad (revisadas el
28 de noviembre de 2026). Para cargarlas en una base que ya tiene noticias: en MySQL Workbench
ejecuten  DROP TABLE noticias;  y reinicien el servidor (python main.py).
"""

from datetime import date

NOTICIAS = [
    {
        "titulo": "Gobierno nacional inicia la segunda fase de reconstrucción del Chocó tras el sismo",
        "contenido": (
            "Catorce días después del sismo de magnitud 7,4 con epicentro en San José del Palmar (Chocó), "
            "el Gobierno nacional pasó de la atención de la emergencia a la reconstrucción de viviendas y "
            "comunidades. Desde Quibdó se anunció un apoyo económico de $875.452 mensuales durante tres "
            "meses para las familias afectadas, que empezaría a entregarse el 26 de agosto.\n\n"
            "La reconstrucción arranca con un diagnóstico técnico casa por casa, acompañado por expertos y "
            "por Camacol. En esta primera intervención se entregaron 480 toneladas de materiales de "
            "construcción para las viviendas con daños leves, y el Banco Mundial comprometió US$200 millones "
            "en créditos y cooperación."
        ),
        "fuente": "Ministerio de Vivienda, Ciudad y Territorio",
        "enlace": "https://minvivienda.gov.co/sala-de-prensa/gobierno-nacional-inicia-segunda-fase-de-reconstruccion-del-choco-tras-el-sismo",
        "imagen": "img/noticias/terremoto-choco.png",
        "imagen_alt": "Edificios destruidos tras el terremoto en Chocó",
        "verificacion": "oficial",
        "destacada": True,
        "fecha_publicacion": date(2026, 8, 24),
    },
    {
        "titulo": "Cerca de 2 millones de personas participaron en el Simulacro Distrital de Bogotá 2026",
        "contenido": (
            "El miércoles 21 de octubre Bogotá realizó su simulacro anual de emergencias. Según el balance "
            "preliminar del alcalde Carlos Fernando Galán, con corte a las 12:30 p. m. participaron "
            "1.941.255 personas, entre ellas 97.063 personas con discapacidad y unos 480.000 estudiantes.\n\n"
            "El ejercicio hizo parte de la estrategia «Bogotá Multiamenaza», que contempla sismos, "
            "inundaciones, incendios estructurales y movimientos en masa. Hogares, empresas, colegios y "
            "organizaciones pusieron a prueba sus planes de emergencia, rutas de evacuación y puntos de "
            "encuentro."
        ),
        "fuente": "Alcaldía Mayor de Bogotá",
        "enlace": "https://bogota.gov.co/mi-ciudad/ambiente/2026-10/19-millones-de-personas-participaron-simulacro-distrital-bogota-2026",
        "imagen": "img/noticias/simulacro-plaza-bolivar.png",
        "imagen_alt": "Multitud participando en el simulacro en la Plaza de Bolívar",
        "verificacion": "oficial",
        "fecha_publicacion": date(2026, 10, 21),
    },
    {
        "titulo": "Con el Plan de Reconstrucción, Caldas avanza en la recuperación tras el terremoto",
        "contenido": (
            "El vicepresidente y el ministro de Vivienda recorrieron Viterbo, Belalcázar y San José, en el "
            "occidente de Caldas, para acelerar la entrega de subsidios a las familias damnificadas por el "
            "sismo del 10 de agosto. Según la Gobernación de Caldas, en Viterbo hay 525 familias damnificadas "
            "y 142 viviendas con pérdida total; en Belalcázar, 502 familias y 74 viviendas.\n\n"
            "Se anunciaron subsidios temporales para quienes perdieron su casa, un banco de materiales "
            "creado por la Gobernación y la UNGRD para reparar viviendas, y un plan de vivienda nueva para "
            "quienes lo perdieron todo."
        ),
        "fuente": "Ministerio de Vivienda, Ciudad y Territorio",
        "enlace": "https://minvivienda.gov.co/sala-de-prensa/con-el-plan-de-reconstruccion-caldas-avanza-en-la-recuperacion-de-las-zonas-afectadas-por-el-terremoto",
        "imagen": "img/noticias/ayudas-caldas.png",
        "imagen_alt": "Familias damnificadas recibiendo ayudas en Caldas",
        "verificacion": "oficial",
        "fecha_publicacion": date(2026, 8, 26),
    },
    {
        "titulo": "Quiénes pueden acceder al apoyo económico para vivienda temporal tras el terremoto",
        "contenido": (
            "La Alcaldía de Cali explicó los criterios del apoyo económico que entrega el Gobierno nacional "
            "a los hogares cuya vivienda quedó destruida o inhabitable por el sismo del 10 de agosto. En Cali "
            "el valor es de $1.050.543 mensuales durante tres meses, un solo apoyo por hogar y solo para una "
            "solución temporal de vivienda.\n\n"
            "Para recibirlo, el hogar debe estar en el Registro Único de Damnificados (RUD) y su vivienda debe "
            "figurar como destruida o no habitable. Estar en el RUD no garantiza el pago: la UNGRD verifica "
            "cada caso antes de definir la lista de beneficiarios."
        ),
        "fuente": "Alcaldía de Santiago de Cali",
        "enlace": "https://www.cali.gov.co/publicaciones/194102/alcaldia-de-cali-explica-quienes-pueden-acceder-al-apoyo-economico-para-vivienda-temporal-tras-el-terremoto/",
        "imagen": "img/noticias/vivienda-averiada.png",
        "imagen_alt": "Personas conversando frente a una vivienda averiada por el sismo",
        "verificacion": "oficial",
        "fecha_publicacion": date(2026, 9, 2),
    },
    {
        "titulo": "Cundinamarca atiende 16 emergencias por lluvias en medio del fenómeno de El Niño",
        "contenido": (
            "Entre el 1 y el 13 de octubre, la Unidad de Gestión del Riesgo de Cundinamarca registró 16 "
            "emergencias asociadas a las lluvias: nueve inundaciones, tres vendavales, dos deslizamientos, "
            "una creciente súbita y una avenida torrencial.\n\n"
            "El Ideam confirmó el fenómeno de El Niño el 8 de octubre, pero advirtió que coincide con la "
            "segunda temporada de lluvias del año, por lo que pueden seguir presentándose lluvias fuertes, "
            "inundaciones y movimientos en masa."
        ),
        "fuente": "Gobernación de Cundinamarca (Gestión del Riesgo)",
        "enlace": "https://www.cundinamarca.gov.co/noticias/cundinamarca-atiende-16-emergencias-por-lluvias-en-medio-del-fenomeno-de-el-nino",
        "imagen": "img/noticias/deslizamiento-cundinamarca.png",
        "imagen_alt": "Maquinaria despejando un deslizamiento en una vía de Cundinamarca",
        "verificacion": "en_verificacion",
        "fecha_publicacion": date(2026, 10, 14),
    },
]
