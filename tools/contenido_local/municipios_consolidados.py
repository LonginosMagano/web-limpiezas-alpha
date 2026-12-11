"""Textos propios (120-180 palabras) de los municipios pequeños que, con
`CONSOLIDAR_MUNICIPIOS_PEQUENOS = True` en data.py, dejan de tener landing
propia y pasan a una sección "Municipios de {provincia}" en la landing de su
provincia. Clave: nombre del municipio tal y como aparece en data.MUNICIPIOS."""

TEXTOS = {
    "Ocaña": (
        "Ocaña está a cuarenta minutos de Madrid por la A-4 y a media hora de Toledo, y la "
        "atendemos desde las dos bases. Es un pueblo de casco histórico con casas de dos "
        "plantas, patios y forjados de madera alrededor de la Plaza Mayor, y de naves y "
        "almacenes agrícolas en los polígonos de la carretera de Andalucía. Los incendios "
        "que vemos son de cocina en vivienda antigua y de maquinaria o almacén en el campo. "
        "La madera y el ladrillo se trabajan en seco; lo agrícola se documenta aparte porque "
        "suele ir con otro seguro. Si nos llama antes de las seis de la tarde, la primera "
        "visita suele ser el mismo día. Los pueblos de la Mesa de Ocaña (Noblejas, Dosbarrios, "
        "Yepes, Villarrubia de Santiago) los cubrimos igual."
    ),
    "Illescas": (
        "Illescas ha crecido mucho en veinte años: a las casas del centro, en torno a la "
        "Puerta de Ugena y el Hospital de la Caridad, se han sumado urbanizaciones de "
        "adosados y bloques nuevos con pladur y garaje, y la Plataforma Central Iberum, uno "
        "de los mayores polígonos logísticos de la zona. Está a media hora de Madrid por la "
        "A-42 y la atendemos desde la base de Retiro. En vivienda nueva, lo que manda es el "
        "pladur y los conductos de ventilación; en las naves, el trabajo en altura y por "
        "turnos para no parar la actividad. Documentamos el estado inicial el mismo día y "
        "presupuestamos aparte garaje y zonas comunes. Yuncos, Seseña, Esquivias, Numancia "
        "de la Sagra y el resto de la Sagra toledana entran en la misma zona de servicio."
    ),
    "Lebrija": (
        "Lebrija, en el Bajo Guadalquivir, es un pueblo de casas de patio y azotea en el "
        "casco antiguo, bloques de los 70 en los barrios nuevos y naves agrícolas y "
        "cooperativas en las afueras. Está a una hora de Sevilla por la A-4 y la AP-4 y la "
        "atendemos el mismo día con nuestros equipos de Andalucía. Las casas de patio "
        "reparten el humo por toda la vivienda y por la del vecino a través de la medianera; "
        "la cal y el azulejo se limpian en seco, y la madera de los forjados se trata viga a "
        "viga. En las naves, maquinaria y cuadros eléctricos antes de reconectar nada. Con "
        "el calor del verano insistimos en ventilar en cruz y no encender el aire "
        "acondicionado. El Cuervo, Las Cabezas de San Juan y Trebujena quedan en la misma "
        "ruta."
    ),
    "Coria del Río": (
        "Coria del Río, a orillas del Guadalquivir y a veinte minutos de Sevilla por la "
        "A-8058, mezcla casas bajas de patio en el centro, bloques de los 70 y 80 y "
        "urbanizaciones recientes hacia la Puebla. Hay además muchos locales de hostelería "
        "en la ribera y naves en el polígono. El humo en las casas bajas llega a todas las "
        "habitaciones y a la azotea; el azulejo y la cal se recuperan bien en seco, y las "
        "vigas de madera se tratan una a una. Para los bares, trabajamos de noche y por zonas "
        "para que la sala abra mientras seguimos en la cocina. Presupuestamos aparte lo que "
        "es comunidad. La Puebla del Río, Gelves, Palomares, Almensilla y el resto del "
        "Aljarafe sur están en la misma zona de servicio."
    ),
    "Montilla": (
        "Montilla, en la Campiña Sur de Córdoba, vive del vino y del aceite, y eso se nota en "
        "lo que arde: bodegas, lagares, almacenes y naves con maquinaria, además de las "
        "casas señoriales de patio del centro y los bloques de los 70 de los barrios. Está a "
        "cuarenta minutos de Córdoba por la A-45 y la atendemos el mismo día. En las bodegas "
        "el hollín se posa en la madera de las botas y en los muros encalados, y hay que "
        "trabajar en seco y sin productos que dejen olor; en las casas de patio, cal, "
        "azulejo y forjados de madera. Lo agrícola e industrial se documenta aparte de la "
        "vivienda porque suele ir con otro seguro. Aguilar de la Frontera, Fernán Núñez, "
        "Montemayor y La Rambla quedan en la misma ruta."
    ),
    "Puente Genil": (
        "Puente Genil, a una hora de Córdoba y de Málaga por la A-45, tiene un casco de casas "
        "de patio y de dos plantas, barrios de bloques de los 60 y 70 y un tejido industrial "
        "de alimentación, membrillo y aceite con naves en los polígonos de la carretera. Lo "
        "atendemos el mismo día con los equipos de Andalucía. En las viviendas antiguas, el "
        "humo se reparte por el patio y la escalera; en los bloques, por los conductos "
        "compartidos; en las naves, hollín en cerchas y maquinaria. Trabajamos en seco por "
        "capas, limpiamos cuadros eléctricos antes de reconectar y documentamos aparte lo "
        "industrial. Herrera, Estepa, Aguilar y Lucena, que tiene su propia página, están en "
        "la misma zona. Si nos llama antes de las seis de la tarde, la primera visita suele ser el mismo día."
    ),
    "Baza": (
        "Baza, en el altiplano granadino, tiene inviernos fríos con mucha estufa y brasero, y "
        "una mezcla de casas de patio en el casco, casas cueva en los barrios de la Rabilla "
        "y el Santo Ángel, bloques de los 70 y naves en el polígono. Está a hora y media de "
        "Granada por la A-92 y la atendemos el mismo día o el siguiente según la hora. Las "
        "casas cueva son un caso aparte: el humo se queda en la roca y el yeso de las "
        "bóvedas y hay que tratar en seco y ozonizar con la cueva cerrada. En las viviendas "
        "con brasero o estufa, los fuegos son eléctricos y pedimos no dar la luz hasta "
        "limpiar mecanismos y cuadro. Caniles, Zújar, Cúllar, Benamaurel y el resto de la "
        "comarca entran en la misma zona de servicio."
    ),
    "Almuñécar": (
        "Almuñécar y La Herradura, en la Costa Tropical, tienen un casco antiguo de calles "
        "estrechas bajo el castillo y miles de apartamentos de temporada en torres y "
        "urbanizaciones frente al mar. Está a una hora de Granada por la A-44 y a una de "
        "Málaga por la A-7, y la atendemos el mismo día. En los apartamentos de vacaciones "
        "el problema es que el fuego se detecta tarde: el piso está vacío y el hollín lleva "
        "días fijándose cuando el propietario llega. Inventariamos mobiliario y textiles "
        "pieza a pieza, devolvemos primero las estancias que permiten alojar y "
        "presupuestamos aparte el garaje y las zonas comunes de la urbanización. En el casco, "
        "escombros a mano por tramos. Salobreña, Motril, que tiene su propia página, y Nerja "
        "están en la misma ruta."
    ),
    "Utebo": (
        "Utebo está pegado a Zaragoza por la A-68 y la autopista, a quince minutos de nuestra "
        "base de la zona oeste. Es un municipio de bloques de los 80 y 90, urbanizaciones de "
        "adosados y mucha nave: los polígonos de Utebo y la zona de Casetas concentran "
        "logística e industria. En vivienda, los fuegos de cocina y los eléctricos de "
        "siempre; en las naves, hollín en cerchas, estanterías y maquinaria, y trabajo en "
        "altura y por turnos para que la actividad no se pare. Limpiamos cuadros eléctricos "
        "antes de reconectar y entregamos el certificado de descontaminación para la mutua o "
        "el seguro de la empresa. Casetas, Monzalbarba, Garrapinillos y Alagón entran en la "
        "misma zona de servicio, con la primera visita el mismo día si nos llama antes de las seis."
    ),
    "Calatayud": (
        "Calatayud, a una hora de Zaragoza por la A-2, tiene un casco histórico de casas "
        "mudéjares de ladrillo y madera con patios y escaleras estrechas, barrios de bloques "
        "de los 60 y 70 y naves en los polígonos de la carretera. La atendemos el mismo día o "
        "el siguiente según la hora. En las casas antiguas, el ladrillo y la madera se "
        "trabajan en seco y los escombros se bajan a mano por tramos; en los bloques, "
        "conductos compartidos y cuadros eléctricos antiguos, sobre todo en invierno con las "
        "estufas. Documentamos el estado inicial en la primera visita y presupuestamos aparte "
        "escalera y patio para el seguro de la comunidad. Ateca, Terrer, Maluenda y el resto "
        "de la comarca de Calatayud quedan en la misma ruta."
    ),
    "Ejea de los Caballeros": (
        "Ejea, capital de las Cinco Villas, está a una hora de Zaragoza por la A-127. Es una "
        "ciudad de casas de dos plantas y patio en el casco, bloques de los 70 y una "
        "industria agroalimentaria y de maquinaria agrícola con naves grandes en los "
        "polígonos de Valdeferrín y de la carretera de Tudela. La atendemos el mismo día o el "
        "siguiente según la hora. En las naves y los almacenes agrícolas, el hollín se queda "
        "en cerchas, cubiertas y maquinaria, y lo primero es limpiar cuadros y motores antes "
        "de reconectar; en vivienda, los fuegos de cocina y de estufa de siempre. Lo agrícola "
        "se documenta aparte de la casa porque suele ir con otro seguro. Tauste, Sádaba, "
        "Luna y el resto de las Cinco Villas entran en la misma zona de servicio."
    ),
    "Xirivella": (
        "Xirivella está pegada a Valencia, al otro lado de la V-30, a diez minutos de nuestra "
        "base de La Saïdia. Es un municipio compacto de bloques de los 60 y 70, con pisos de "
        "70 a 90 metros, cocinas con galería, mucha instalación de gas y conductos de "
        "ventilación compartidos, más algunas fincas nuevas hacia la avenida. El incendio "
        "típico es el de aceite en la sartén con la campana saturada, y el olor sube por el "
        "conducto hasta dos plantas más arriba: desengrasamos por capas, desmontamos la "
        "campana y revisamos el tramo compartido con los vecinos. La escalera y el patio van "
        "en presupuesto aparte, para el administrador de fincas. Alaquàs, Aldaia, Quart de "
        "Poblet y Mislata, que tiene su propia página, quedan en la misma ruta."
    ),
}
