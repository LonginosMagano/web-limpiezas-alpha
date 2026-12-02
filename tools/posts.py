"""Artículos del blog.

Cada post tiene:
- slug, title (titular = pregunta directa cuando aplica)
- meta (meta description única)
- category: "general" | "seguros" | "ciudad"
- quick_answer: 40-60 palabras (lo que Google extrae como fragmento destacado)
- sections: lista de {h2, paragraphs, list_items?, table?}
- howto_steps: lista de {name, text} si aplica → añade schema HowTo
- faq: lista de (pregunta, respuesta)
- related: slugs relacionados
- city: nombre de ciudad si aplica (para posts locales)
"""

POSTS = [
    # ---------------- GENERALES ----------------
    {
        "slug": "que-hacer-despues-de-un-incendio",
        "title": "Qué hacer después de un incendio en casa: guía paso a paso",
        "meta": "Qué hacer después de un incendio en casa: pasos en las primeras 72 horas, contacto con el seguro, limpieza del hollín y eliminación del olor a humo.",
        "category": "general",
        "quick_answer": "Después de un incendio en casa: no entres sin permiso de bomberos, llama al seguro y haz fotos antes de tocar nada. Ventila con cuidado, no limpies hollín en seco con bayetas, retira textiles dañados y llama cuanto antes a una empresa especializada porque las primeras 72 horas son críticas.",
        "sections": [
            {"h2": "¿Por qué importan las primeras 72 horas?",
             "paragraphs": [
                "El hollín es ácido y empieza a fijarse en superficies porosas en cuestión de horas. Si pasas más de 72 horas sin tratarlo, las paredes, los techos, los plásticos y los textiles absorben el olor a humo de forma permanente y los metales se empiezan a corroer.",
                "Por eso lo primero no es limpiar: es proteger, documentar y llamar a quien sepa intervenir sin fijar más daño del que ya hay.",
             ]},
            {"h2": "Qué NO hacer",
             "paragraphs": [
                "Estos errores son los más caros tras un incendio en una vivienda:",
             ],
             "list_items": [
                "<strong>No limpies el hollín con un trapo húmedo.</strong> Lo fijas en la pared y deja una mancha que ya no sale.",
                "<strong>No conectes electrodomésticos</strong> hasta que el SAT confirme que es seguro.",
                "<strong>No pintes encima del hollín.</strong> El olor traspasa la pintura en días.",
                "<strong>No tires nada a la basura</strong> sin haberlo fotografiado para el seguro.",
                "<strong>No uses ambientadores</strong>: enmascaran pero no eliminan, y luego es peor.",
             ]},
        ],
        "howto_steps": [
            {"name": "Confirma con bomberos que se puede entrar", "text": "Solo cuando los bomberos certifican que la estructura es segura puedes acceder a la vivienda."},
            {"name": "Avisa al seguro en menos de 24 horas", "text": "Llama a tu compañía de seguros y abre el parte. Te asignarán perito."},
            {"name": "Haz fotos generales y de detalle antes de mover nada", "text": "Una serie por estancia, otra por daño concreto. Sirven para el perito y para la empresa de limpieza."},
            {"name": "Ventila con cuidado, sin corrientes fuertes", "text": "Las corrientes fuertes esparcen el hollín a habitaciones sin daño. Mejor ventanas semiabiertas."},
            {"name": "Llama a una empresa especializada en limpieza tras incendio", "text": "Cuanto antes intervengan, menos pierdes. Pide presupuesto cerrado y memoria para el seguro."},
            {"name": "No vuelvas a dormir en la vivienda hasta haber neutralizado el olor", "text": "El olor a humo concentrado es tóxico. Espera a la entrega final con ozonización completada."},
        ],
        "faq": [
            ("¿Cuánto tarda la limpieza tras un incendio doméstico?",
             "Entre 2 y 10 días según el tamaño: una cocina pequeña suele estar lista en 2-3 días, un piso completo entre 5 y 10."),
            ("¿La cubre el seguro?",
             "En la mayoría de pólizas de hogar, sí. Te entregamos la memoria que pide el perito."),
            ("¿Y si solo se ha quemado una habitación?",
             "Trabajamos por estancias: aislamos la zona afectada, descontaminamos y limpiamos el hollín que se haya extendido al resto."),
        ],
        "related": ["como-eliminar-olor-humo", "limpieza-hollin-paredes", "seguro-cubre-limpieza-incendio"],
    },
    {
        "slug": "como-eliminar-olor-humo",
        "title": "Cómo eliminar el olor a humo después de un incendio",
        "meta": "Cómo eliminar el olor a humo tras un incendio: por qué los ambientadores no funcionan, qué es la ozonización y cuándo llamar a profesionales.",
        "category": "general",
        "quick_answer": "Para eliminar el olor a humo después de un incendio, primero hay que retirar todo el hollín de paredes, techos, conductos y textiles, y después aplicar ozonización o tratamiento con hidroxilo en cada estancia. Los ambientadores y la pintura no eliminan el olor: lo enmascaran y vuelve a los pocos días.",
        "sections": [
            {"h2": "Por qué vuelve el olor a humo aunque hayas limpiado",
             "paragraphs": [
                "El olor a humo no está solo en las superficies visibles. Se mete dentro de la pared (yeso poroso), en los huecos de armarios, en los conductos del aire acondicionado, en el interior de los muebles y, sobre todo, en los textiles. Si limpias solo lo que ves, en 3-5 días el olor regresa.",
                "Por eso una limpieza tras incendio bien hecha trata la estancia completa, no la mancha.",
             ]},
            {"h2": "Qué es la ozonización (y por qué funciona)",
             "paragraphs": [
                "El ozono (O₃) oxida las moléculas de humo a nivel químico. No las tapa: las destruye. Se aplica con un generador en una estancia cerrada, sin personas ni mascotas dentro, durante varias horas. Tras el tratamiento se ventila y el olor neutro vuelve.",
                "El hidroxilo es una alternativa más lenta pero compatible con presencia humana. Lo usamos en locales que no pueden cerrarse del todo.",
             ]},
            {"h2": "Qué hacer con la ropa y los textiles",
             "list_items": [
                "Sofás, alfombras y colchones: tratamiento con extracción húmeda + ozonización.",
                "Ropa: lavado especializado a temperatura controlada (no en seco normal).",
                "Cortinas: si son de fibra natural, casi siempre recuperables; si son sintéticas, valorar.",
                "Peluches y textiles de niños: tratamiento individual o sustitución según contaminación.",
             ]},
        ],
        "faq": [
            ("¿Cuánto dura la ozonización de un piso?",
             "Entre 6 y 24 horas por estancia, según la concentración de olor."),
            ("¿Es peligroso el ozono?",
             "Sí si hay personas o animales dentro durante el tratamiento. Por eso solo lo aplican profesionales."),
            ("¿Y si solo huele un poco?",
             "Aun así trátalo. El olor leve se vuelve a fijar con la humedad y reaparece más fuerte."),
        ],
        "related": ["limpieza-hollin-paredes", "como-limpiar-ropa-humo", "que-hacer-despues-de-un-incendio"],
    },
    {
        "slug": "limpieza-hollin-paredes",
        "title": "Cómo limpiar el hollín de paredes y techos sin fijar la mancha",
        "meta": "Cómo limpiar el hollín de paredes y techos tras un incendio: técnica seca, productos específicos y errores que dejan la mancha para siempre.",
        "category": "general",
        "quick_answer": "El hollín de paredes y techos se limpia primero en seco con esponjas químicas tipo chemsponge, después con productos desengrasantes específicos en capas finas, y nunca con bayeta húmeda en primer pase. Si se moja antes de retirar la capa seca, el hollín se fija al yeso y solo se va con pintura nueva sobre imprimación selladora.",
        "sections": [
            {"h2": "Por qué la bayeta húmeda es el peor enemigo",
             "paragraphs": [
                "El hollín está formado por partículas finísimas de carbono con grasa quemada. Si pasas un trapo mojado, lo conviertes en barro y lo empujas dentro de los poros del yeso. A partir de ahí, ya no hay producto que lo saque sin levantar la pintura.",
                "El primer pase siempre tiene que ser en seco: esponja química o microfibra seca, retirando capas hasta dejar la superficie limpia de polvo de hollín.",
             ]},
            {"h2": "Proceso correcto",
             "paragraphs": ["Esto es lo que hacemos en cada vivienda:"],
             "list_items": [
                "Protección de suelos y muebles que no van a tocarse.",
                "Aspirado HEPA del polvo de hollín suelto.",
                "Limpieza en seco con esponja química (chemsponge) en techos y paredes.",
                "Lavado con desengrasante específico solo cuando la capa seca está retirada.",
                "Imprimación selladora si el hollín fue muy intenso o si quedan zonas con olor.",
             ]},
            {"h2": "Cuándo hace falta repintar y cuándo no",
             "paragraphs": [
                "Si el hollín no penetró (incendio breve, paredes pintadas con plástico): basta con limpieza seca + lavado y queda como nueva.",
                "Si el hollín se fijó (incendio intenso, paredes en gotelé o yeso poroso): se limpia, se aplica imprimación selladora antihollín y luego se repinta.",
                "Si la pared está calcinada: hay que picar y reponer. Eso ya no es limpieza, es obra.",
             ]},
        ],
        "faq": [
            ("¿Vale el quitamanchas normal del supermercado?",
             "No. Necesitas un desengrasante específico para hollín, normalmente con base alcalina."),
            ("¿Y el ozono limpia las paredes?",
             "No. El ozono neutraliza el olor pero no retira la mancha. Primero limpieza, después ozono."),
        ],
        "related": ["como-eliminar-olor-humo", "que-hacer-despues-de-un-incendio"],
    },
    {
        "slug": "cuanto-cuesta-limpieza-tras-incendio",
        "title": "Cuánto cuesta una limpieza tras incendio en una vivienda",
        "meta": "Cuánto cuesta una limpieza tras incendio: rangos de precio por tipo (cocina, piso, local), qué incluye un presupuesto serio y cómo lo cubre el seguro.",
        "category": "general",
        "quick_answer": "Una limpieza tras incendio cuesta entre 800 y 3.000 euros para una cocina, entre 2.500 y 8.000 para un piso completo y entre 5.000 y 30.000 para un local o nave, según superficie y tipo de hollín. En la mayoría de pólizas de hogar el coste lo cubre el seguro con la memoria que entrega la empresa.",
        "sections": [
            {"h2": "Qué hace variar el precio",
             "list_items": [
                "Superficie afectada y nivel de hollín.",
                "Tipo de combustión: cocina (grasa) vs eléctrica (carbón seco) vs sintéticos (pegajoso).",
                "Necesidad o no de retirar textiles y mobiliario para tratamiento aparte.",
                "Número de estancias que necesitan ozonización.",
                "Si hace falta limpieza de fachada o trasteros además de la vivienda.",
             ]},
            {"h2": "Rangos orientativos (vivienda)",
             "table": [
                ("Tipo", "Rango habitual", "Plazo"),
                ("Cocina pequeña con hollín local", "800 – 1.500 €", "1-2 días"),
                ("Cocina con propagación a salón", "1.500 – 3.000 €", "2-3 días"),
                ("Piso completo con hollín y olor", "2.500 – 8.000 €", "5-10 días"),
                ("Vivienda grande / chalet", "6.000 – 15.000 €", "1-3 semanas"),
                ("Local comercial pequeño", "3.000 – 8.000 €", "3-7 días"),
                ("Nave industrial", "Desde 8.000 €", "Según superficie"),
             ]},
            {"h2": "Qué debe incluir un presupuesto serio",
             "list_items": [
                "Visita técnica gratuita previa.",
                "Desglose por estancias y por concepto.",
                "Memoria con fotos antes/después para el seguro incluida.",
                "Tratamiento de olor (ozono/hidroxilo) incluido.",
                "Garantía: si pasadas 48h hay olor residual, vuelta sin coste.",
                "Plazo cerrado de ejecución.",
             ]},
        ],
        "faq": [
            ("¿Hay que pagar la visita técnica?",
             "No. La visita y el presupuesto son gratis y sin compromiso."),
            ("¿Quién paga si lo cubre el seguro?",
             "Tú adelantas o pagamos contra la aseguradora, según la póliza. Lo dejamos claro antes."),
        ],
        "related": ["seguro-cubre-limpieza-incendio", "documentacion-perito-seguros", "limpieza-despues-incendio-suelo-porcelanico-mostoles"],
    },
    {
        "slug": "limpiar-vivienda-quemada-por-donde-empezar",
        "title": "Necesito limpiar una vivienda quemada: por dónde empezar",
        "meta": "Necesito limpiar una vivienda quemada: por dónde empezar paso a paso, qué priorizar y cuándo llamar a una empresa de limpieza tras incendio.",
        "category": "general",
        "quick_answer": "Si necesitas limpiar una vivienda quemada, no empieces por lo más visible. El orden correcto es: confirmar acceso seguro, hacer fotos completas, separar lo recuperable de lo perdido, ventilar sin corrientes y llamar a una empresa de limpieza tras incendio antes de tocar el hollín. Improvisar fija la mancha y multiplica el coste.",
        "sections": [
            {"h2": "Prioridades por estancia",
             "list_items": [
                "<strong>Cocina:</strong> casi siempre el foco. Desengrase de campana, muebles altos, azulejos y techos.",
                "<strong>Salón y dormitorios:</strong> lo afectado suele ser el olor y el hollín fino. Estancia por estancia.",
                "<strong>Baños:</strong> normalmente menos daño, pero los conductos pueden traer olor desde la cocina.",
                "<strong>Trasteros y armarios cerrados:</strong> a veces es donde más se concentra el olor por falta de ventilación.",
             ]},
            {"h2": "Qué se recupera y qué no",
             "paragraphs": [
                "Recuperable casi siempre: paredes, techos, suelos, mobiliario de melamina, azulejos, electrodomésticos exteriores tras revisión SAT.",
                "Recuperable con tratamiento: ropa, sofás, alfombras, cortinas, colchones (en muchos casos sí).",
                "Habitualmente no recuperable: alimentos abiertos, plásticos blandos derretidos, productos cosméticos y medicamentos expuestos al humo, mobiliario calcinado, electrónica con humo en el interior.",
             ]},
        ],
        "howto_steps": [
            {"name": "Confirma que es seguro entrar", "text": "Solo si bomberos lo autorizan. Si no, espera."},
            {"name": "Inventario fotográfico", "text": "Foto general por estancia + foto detalle de cada daño antes de mover nada."},
            {"name": "Separa lo evidentemente perdido", "text": "Saca a un punto de la vivienda (no a la basura) lo claramente irrecuperable, anotándolo."},
            {"name": "Llama a la empresa de limpieza", "text": "Pide visita técnica y presupuesto cerrado antes de tocar el hollín."},
            {"name": "Mientras llegamos, ventila con suavidad", "text": "Ventanas semiabiertas, sin corrientes que esparzan el hollín a otras estancias."},
        ],
        "faq": [
            ("¿Puedo dormir en la vivienda mientras se limpia?",
             "Mejor no. El hollín suelto y los productos de limpieza no son compatibles con permanencia continua."),
            ("¿Necesito que esté el dueño durante el trabajo?",
             "Solo al principio (visita técnica y presupuesto) y al final (entrega). El resto del tiempo trabajamos con llaves."),
        ],
        "related": ["que-hacer-despues-de-un-incendio", "cuanto-cuesta-limpieza-tras-incendio"],
    },
    {
        "slug": "como-limpiar-ropa-humo",
        "title": "Cómo limpiar la ropa con olor a humo después de un incendio",
        "meta": "Cómo limpiar la ropa con olor a humo tras un incendio: por qué la tintorería normal fija el olor y qué tratamientos sí funcionan.",
        "category": "general",
        "quick_answer": "La ropa con olor a humo después de un incendio no se limpia con tintorería normal: el perclo fija el olor para siempre. Lo correcto es lavarla a temperatura controlada con desodorizantes específicos y, en piezas delicadas, hacer ozonización antes del lavado. Las prendas con quemaduras visibles se descartan y se inventarían para el seguro.",
        "sections": [
            {"h2": "Por qué la tintorería habitual no sirve",
             "paragraphs": [
                "La limpieza en seco convencional utiliza percloroetileno, que reacciona con las partículas de humo y las deja fijadas en la fibra. Es el error más caro: cuando lo ves no tiene marcha atrás. La ropa parece limpia, pero el olor dura años.",
             ]},
            {"h2": "Proceso recomendado",
             "list_items": [
                "Inventario y separación por tipo de fibra y nivel de contaminación.",
                "Pre-tratamiento con ozono en cámara para neutralizar el humo.",
                "Lavado especializado a temperatura controlada con desodorizantes específicos.",
                "Secado y control: si tras dos lavados el olor persiste, se descarta.",
             ]},
        ],
        "faq": [
            ("¿Y los abrigos y prendas que solo van a tinte?",
             "Pásalos por tratamiento especializado antes de cualquier limpieza en seco. Nunca al revés."),
            ("¿Se cubre por el seguro?",
             "Sí, normalmente como continente o como contenido según la póliza."),
        ],
        "related": ["como-eliminar-olor-humo", "que-hacer-despues-de-un-incendio"],
    },
    # ---------------- CLÚSTER SEGUROS ----------------
    {
        "slug": "seguro-cubre-limpieza-incendio",
        "title": "¿La limpieza tras incendio la cubre el seguro?",
        "meta": "¿La limpieza tras incendio la cubre el seguro? Qué dicen las pólizas de hogar y comunidad y cómo presentar la documentación para que paguen sin trabas.",
        "category": "seguros",
        "quick_answer": "En la mayoría de pólizas de hogar y comunidad, la limpieza tras incendio está cubierta como parte de la garantía de daños por incendio, siempre que se presente memoria con fotos antes/después y desglose por estancias. La empresa de limpieza entrega esa documentación lista para el perito, lo que acelera el pago del seguro.",
        "sections": [
            {"h2": "Qué cubre la garantía de incendio",
             "list_items": [
                "Daños directos del fuego.",
                "Daños del humo y el hollín.",
                "Daños por el agua o productos de extinción.",
                "Limpieza, desescombro y descontaminación post-incendio.",
                "En algunas pólizas, alojamiento alternativo si la vivienda no es habitable.",
             ]},
            {"h2": "Qué pide el perito normalmente",
             "list_items": [
                "Parte abierto en menos de 7 días desde el siniestro (mejor 24h).",
                "Fotos generales y de detalle de los daños.",
                "Presupuesto desglosado de la limpieza.",
                "Memoria final con fotos antes/después por estancia.",
                "Inventario de bienes muebles afectados.",
             ]},
        ],
        "faq": [
            ("¿Y si el seguro pone problemas?",
             "Lo más habitual es que pidan más documentación. Por eso entregamos memoria lista y fotos por estancia desde el inicio."),
            ("¿Hay franquicia?",
             "Depende de la póliza. Lo revisas con tu mediador antes de aceptar el presupuesto."),
        ],
        "related": ["documentacion-perito-seguros", "como-reclamar-seguro-incendio", "plazos-seguro-incendio"],
    },
    {
        "slug": "documentacion-perito-seguros",
        "title": "Qué documentación pide el perito de seguros tras un incendio",
        "meta": "Qué documentación pide el perito de seguros tras un incendio: lista exacta de papeles, fotos y memorias que aceleran el pago.",
        "category": "seguros",
        "quick_answer": "El perito de seguros tras un incendio pide: parte abierto en compañía, copia de la póliza, fotos generales y de detalle de los daños, presupuesto desglosado de la limpieza y reparaciones, inventario de bienes afectados y, si hubo bomberos, copia del atestado. Una empresa de limpieza profesional entrega la mayor parte de esa documentación lista.",
        "sections": [
            {"h2": "Documentos del asegurado",
             "list_items": [
                "Parte abierto en la compañía.",
                "Copia de la póliza vigente.",
                "DNI y datos bancarios para el cobro.",
                "Si hay alquiler: contrato vigente.",
                "Si hay terceros afectados (vecinos, comunidad): datos de contacto.",
             ]},
            {"h2": "Documentos que entrega la empresa de limpieza",
             "list_items": [
                "Presupuesto desglosado por estancias y por concepto.",
                "Memoria técnica con fotos antes/después.",
                "Inventario de bienes retirados o tratados.",
                "Factura con concepto detallado al cierre.",
                "Certificado de descontaminación si se solicita.",
             ]},
        ],
        "faq": [
            ("¿En qué formato entregáis la memoria?",
             "PDF con índice por estancias, foto antes y foto después de cada zona y resumen ejecutivo de una página para el perito."),
            ("¿Cuándo se entrega?",
             "Al finalizar la limpieza, junto con la factura."),
        ],
        "related": ["seguro-cubre-limpieza-incendio", "como-reclamar-seguro-incendio"],
    },
    {
        "slug": "como-reclamar-seguro-incendio",
        "title": "Cómo reclamar al seguro después de un incendio",
        "meta": "Cómo reclamar al seguro después de un incendio paso a paso: plazos, documentación y cómo presentar la memoria para que paguen rápido.",
        "category": "seguros",
        "quick_answer": "Para reclamar al seguro después de un incendio: abre parte en menos de 7 días (mejor 24h), guarda todas las fotos antes de mover nada, encarga la limpieza a una empresa que entregue memoria por estancias, presenta esa memoria con el presupuesto al perito y, si la compañía retrasa el pago, presenta queja formal y acude al Servicio de Reclamaciones del Banco de España.",
        "sections": [
            {"h2": "Pasos para una reclamación rápida",
             "paragraphs": ["Cuanto más limpio llega el expediente al perito, antes paga la compañía."],
            },
        ],
        "howto_steps": [
            {"name": "Abre el parte cuanto antes", "text": "Llama a tu compañía en las primeras 24 horas. Da fecha, hora aproximada y descripción breve del siniestro."},
            {"name": "Documenta antes de tocar nada", "text": "Fotos generales y de detalle por estancia. Si bomberos intervinieron, pide copia del atestado."},
            {"name": "Encarga la limpieza con memoria incluida", "text": "Trabaja con una empresa que entregue memoria por estancias y fotos antes/después."},
            {"name": "Presenta el expediente al perito", "text": "Memoria + presupuesto + inventario + fotos = expediente listo."},
            {"name": "Si tarda en pagar, presenta queja formal", "text": "Por escrito al Servicio de Atención al Cliente de la aseguradora; si no responden en 2 meses, al Banco de España."},
        ],
        "faq": [
            ("¿Qué plazo tiene el seguro para pagar?",
             "40 días desde la presentación completa del expediente, según la Ley de Contrato de Seguro."),
            ("¿Y si no estoy conforme con el peritaje?",
             "Puedes pedir un segundo perito a tu cargo o un tercero por desacuerdo."),
        ],
        "related": ["seguro-cubre-limpieza-incendio", "documentacion-perito-seguros", "plazos-seguro-incendio"],
    },
    {
        "slug": "seguro-hogar-vs-comunidad-incendio",
        "title": "Diferencias entre seguro de hogar y seguro de comunidad ante un incendio",
        "meta": "Diferencias entre seguro de hogar y seguro de comunidad ante un incendio: quién paga qué, cómo se reparten los daños y qué hacer si afecta a varios vecinos.",
        "category": "seguros",
        "quick_answer": "Ante un incendio, el seguro de comunidad cubre los elementos comunes del edificio (estructura, fachadas, zaguán) y el seguro de hogar cubre el interior de la vivienda y los bienes muebles. Si hay daños cruzados a vecinos, intervienen ambas pólizas a la vez y el perito reparte responsabilidades.",
        "sections": [
            {"h2": "Qué cubre cada uno",
             "list_items": [
                "<strong>Seguro de comunidad:</strong> elementos comunes (fachada, escalera, ascensor, cubierta), responsabilidad civil de la comunidad.",
                "<strong>Seguro de hogar (continente):</strong> elementos fijos de la vivienda (paredes, suelos, instalaciones, baños y cocina fijos).",
                "<strong>Seguro de hogar (contenido):</strong> muebles, ropa, electrodomésticos, objetos personales.",
                "<strong>Responsabilidad civil del hogar:</strong> daños causados a vecinos si el incendio se originó en tu vivienda.",
             ]},
            {"h2": "Qué hacer si afecta a más de un vecino",
             "paragraphs": [
                "Cada afectado abre su propio parte en su compañía. La administración de la comunidad coordina al perito de la comunidad y, en daños cruzados, las aseguradoras llegan a acuerdos entre ellas mediante el convenio CIDE/ASCIDE de responsabilidad civil.",
                "Lo importante: no esperes a saber quién paga. Empieza la limpieza con la empresa especializada y deja que las aseguradoras se entiendan después.",
             ]},
        ],
        "faq": [
            ("¿Y si el incendio empezó en una zona común?",
             "Lo cubre el seguro de comunidad. Cada vecino afectado abre paralelamente su parte por daños propios."),
            ("¿Quién paga el alojamiento mientras se limpia?",
             "Si tu póliza de hogar incluye esa garantía, ella. Si no, depende del origen del siniestro."),
        ],
        "related": ["seguro-cubre-limpieza-incendio", "como-reclamar-seguro-incendio"],
    },
    {
        "slug": "seguro-no-cubre-limpieza-incendio",
        "title": "Qué hacer si el seguro no cubre la limpieza tras incendio",
        "meta": "Qué hacer si el seguro no cubre la limpieza tras incendio: revisa las cláusulas, pide informe pericial alternativo y financia el trabajo por fases si es necesario.",
        "category": "seguros",
        "quick_answer": "Si el seguro no cubre la limpieza tras incendio, primero revisa las cláusulas exactas que aplican y pide reclamación por escrito al Servicio de Atención al Cliente. En paralelo, prioriza la intervención: empieza por lo crítico (cocina y baño) y deja lo estético para una segunda fase. Una empresa profesional siempre puede planificar en etapas.",
        "sections": [
            {"h2": "Causas habituales de denegación",
             "list_items": [
                "Negligencia probada (por ejemplo, dejar olla en fuego desatendida).",
                "Causa excluida en póliza (incendio intencional, sobrecargas de instalación no homologada).",
                "Falta de mantenimiento de instalaciones eléctricas o de gas.",
                "Retraso en avisar a la compañía.",
             ]},
            {"h2": "Qué puedes hacer",
             "list_items": [
                "Pedir el motivo exacto de denegación por escrito.",
                "Presentar reclamación formal al SAC de la aseguradora.",
                "Acudir al Defensor del Asegurado y, después, al Banco de España.",
                "Encargar peritaje independiente que contradiga el de la aseguradora.",
                "Planificar la limpieza en fases si el coste pesa.",
             ]},
        ],
        "faq": [
            ("¿Vale la pena pelearlo?",
             "Casi siempre sí. Una buena memoria técnica revierte muchas denegaciones iniciales."),
            ("¿Cuánto tarda una reclamación?",
             "El SAC tiene 2 meses; el Banco de España resuelve en 6-12 meses."),
        ],
        "related": ["seguro-cubre-limpieza-incendio", "como-reclamar-seguro-incendio"],
    },
    {
        "slug": "plazos-seguro-incendio",
        "title": "Plazos del seguro tras un incendio: cuándo recibirás el pago",
        "meta": "Plazos del seguro tras un incendio: cuánto tardan en venir el perito, en pagar y en cerrar el siniestro. Cómo acortar los tiempos.",
        "category": "seguros",
        "quick_answer": "Tras un incendio, el seguro envía al perito en 3-7 días, emite informe en 2-4 semanas y paga en hasta 40 días desde el expediente completo, según la Ley de Contrato de Seguro. El plazo se acorta si presentas memoria con fotos antes/después y presupuesto desglosado desde el inicio.",
        "sections": [
            {"h2": "Tabla de plazos típicos",
             "table": [
                ("Hito", "Plazo legal", "Plazo real"),
                ("Aviso a compañía", "7 días desde el siniestro", "Mejor en 24h"),
                ("Visita del perito", "—", "3-7 días"),
                ("Informe pericial", "—", "2-4 semanas"),
                ("Anticipo del 50%", "40 días desde aviso", "Si hay urgencia, pídelo"),
                ("Pago final", "40 días desde expediente completo", "Llega en 30-60 días"),
             ]},
            {"h2": "Cómo acortar los plazos",
             "list_items": [
                "Abrir parte en menos de 24h.",
                "Memoria + presupuesto + fotos antes/después en el primer envío.",
                "Empresa de limpieza que se comunique directamente con el perito.",
                "Pedir anticipo del 50% como permite la Ley de Contrato de Seguro.",
             ]},
        ],
        "faq": [
            ("¿Y si no pagan en 40 días?",
             "La compañía debe intereses del artículo 20 de la LCS, que son moratorios al 20% anual."),
        ],
        "related": ["como-reclamar-seguro-incendio", "documentacion-perito-seguros"],
    },
    # ---------------- CIUDAD ----------------
    {
        "slug": "como-limpiar-hollin-madrid",
        "title": "Cómo limpiar el hollín en Madrid: claves para pisos del Ensanche y bloques de los 70",
        "meta": "Cómo limpiar el hollín en Madrid: técnicas específicas según el tipo de vivienda madrileña, cuándo llamar a profesionales y plazos en cocinas pequeñas.",
        "category": "ciudad",
        "city": "Madrid",
        "quick_answer": "Para limpiar el hollín en Madrid, la clave está en la antigüedad del edificio: en pisos del Ensanche o de los años 60-70 con yeso poroso y patios interiores estrechos, el hollín se propaga rápido entre vecinos. Lo correcto es aislar la estancia, limpiar en seco con esponja química y aplicar ozonización en cada habitación afectada.",
        "sections": [
            {"h2": "Por qué Madrid tiene casuística propia",
             "paragraphs": [
                "Madrid mezcla fincas clásicas del Ensanche con muchos bloques de los 60-70 y vivienda nueva en barrios como Valdebebas. Cada arquitectura plantea retos distintos: en los edificios antiguos, los patios de luces y las cajas de escalera estrechas hacen que el humo afecte a vecinos sin tocar su vivienda directamente.",
                "Por eso en Madrid trabajamos mucho con comunidades de propietarios y administradores de fincas, no solo con propietarios particulares.",
             ]},
            {"h2": "Recomendación por barrios",
             "list_items": [
                "<strong>Centro y Salamanca:</strong> mucho yeso poroso, ozonización imprescindible.",
                "<strong>Tetuán, Carabanchel, Vallecas:</strong> bloques con conductos de gas comunes, atención al riesgo de propagación.",
                "<strong>Chamartín y Chamberí:</strong> fincas señoriales, textiles de calidad que conviene tratar y no descartar.",
                "<strong>Periferia (Vicálvaro, Villaverde):</strong> casas más nuevas, limpieza más rápida.",
             ]},
        ],
        "faq": [
            ("¿En cuánto tiempo podéis estar en Madrid?",
             "Si nos avisas antes de las 18h, normalmente el mismo día."),
            ("¿Trabajáis con administradores de fincas?",
             "Sí, es buena parte de los siniestros que atendemos en Madrid."),
        ],
        "related": ["limpieza-hollin-paredes", "que-hacer-despues-de-un-incendio"],
    },
    {
        "slug": "limpieza-incendio-barcelona-eixample",
        "title": "Limpieza tras incendio en Barcelona: claves del Eixample y los patios de luces",
        "meta": "Limpieza tras incendio en Barcelona: cómo trabajamos en fincas del Eixample, locales de Gràcia y bloques industriales reconvertidos.",
        "category": "ciudad",
        "city": "Barcelona",
        "quick_answer": "En Barcelona, la limpieza tras incendio en el Eixample tiene dos retos: los patios de luces estrechos propagan el hollín entre vecinos y los techos altos con molduras dificultan la limpieza en seco. Se trabaja por estancias, con andamios ligeros para techos y ozonización completa de la caja de escalera si fue afectada.",
        "sections": [
            {"h2": "Particularidades de Barcelona",
             "paragraphs": [
                "Las fincas modernistas del Eixample y de Gràcia conservan techos altos, molduras y suelos hidráulicos. Un incendio en una cocina puede afectar a estos elementos delicados, que no se limpian igual que un techo de placa lisa.",
                "Además, los patios de luces y los huecos de escalera estrechos hacen que el humo suba a viviendas que no se vieron directamente afectadas por el fuego.",
             ]},
        ],
        "faq": [
            ("¿Limpiáis suelos hidráulicos?",
             "Sí, con productos compatibles que no dañan la pátina."),
            ("¿Atendéis L'Hospitalet, Badalona y Sant Cugat?",
             "Sí, tenemos landings específicas para esos municipios."),
        ],
        "related": ["limpieza-hollin-paredes", "que-hacer-despues-de-un-incendio"],
    },
    {
        "slug": "incendio-vivienda-turistica-malaga",
        "title": "Qué hacer tras un incendio en una vivienda turística en Málaga",
        "meta": "Qué hacer tras un incendio en una vivienda turística en Málaga: pasos para volver a alquilar rápido, gestión del seguro y limpieza profunda.",
        "category": "ciudad",
        "city": "Málaga",
        "quick_answer": "Tras un incendio en una vivienda turística en Málaga, la prioridad es doble: gestionar el siniestro con el seguro y volver a alquilar cuanto antes para no perder reservas de temporada. Se hace limpieza acelerada por estancias, ozonización rápida y entrega de memoria al seguro en paralelo al trabajo de limpieza.",
        "sections": [
            {"h2": "Particularidades de la vivienda turística",
             "paragraphs": [
                "En Málaga, gran parte de la vivienda turística está concentrada en zonas como Centro Histórico, Pedregalejo o la Costa del Sol. Un incendio en una de estas viviendas implica cancelaciones inmediatas y pérdida de ingresos por noche.",
                "Por eso planificamos el trabajo en turnos ampliados, priorizando estancias críticas (cocina, dormitorios, baño principal) para que el dueño pueda relistar el alojamiento en plataformas en cuanto la primera fase esté lista.",
             ]},
            {"h2": "Coordinación con plataformas y huéspedes",
             "list_items": [
                "Entrega de informe técnico que sirve para justificar cancelaciones en Airbnb/Booking.",
                "Plan por fases para reabrir habitaciones progresivamente si es posible.",
                "Memoria final para reclamar lucro cesante al seguro si la póliza lo cubre.",
             ]},
        ],
        "faq": [
            ("¿En cuánto tiempo está lista una vivienda turística estándar?",
             "Un apartamento de 60-80 m² suele estar listo en 3-5 días con turnos extendidos."),
            ("¿Cubrís Marbella, Mijas, Fuengirola?",
             "Sí, todos los municipios principales de la provincia."),
        ],
        "related": ["que-hacer-despues-de-un-incendio", "como-eliminar-olor-humo"],
    },
    # ---------------- PATRONES BÚSQUEDA IA / LONG TAIL ----------------
    {
        "slug": "que-hago-con-la-ropa-con-olor-a-humo",
        "title": "Qué hago con la ropa con olor a humo después de un incendio",
        "meta": "Qué hago con la ropa con olor a humo: cómo separarla, qué prendas se recuperan, qué tratamientos funcionan y cuál es el error que las arruina para siempre.",
        "category": "general",
        "quick_answer": "Si te preguntas qué hago con la ropa con olor a humo tras un incendio: no la metas en la tintorería normal, no la laves a alta temperatura todavía. Sepárala por tipo de fibra, métela en bolsas de plástico cerradas y llama a un servicio especializado. La limpieza en seco convencional fija el olor para siempre.",
        "sections": [
            {"h2": "Por qué la tintorería habitual la arruina",
             "paragraphs": [
                "El percloroetileno que usan las tintorerías reacciona con las partículas de humo y fija el olor en la fibra de manera permanente. Es el error número uno que vemos al llegar a una vivienda: el cliente intentó salvar la ropa por su cuenta y ya no hay forma de quitar el olor.",
             ]},
            {"h2": "Qué se recupera y qué no",
             "list_items": [
                "<strong>Algodón, lino, fibras naturales:</strong> casi siempre recuperables con tratamiento profesional.",
                "<strong>Lana, seda:</strong> recuperables pero con cuidado especial.",
                "<strong>Sintéticos (poliéster, nylon):</strong> dependen del nivel de contaminación.",
                "<strong>Cuero:</strong> habitualmente NO recuperable si tuvo contacto directo con humo denso.",
                "<strong>Plumas y rellenos:</strong> rara vez recuperables.",
             ]},
        ],
        "howto_steps": [
            {"name": "Separa por tipo de fibra y nivel de contaminación", "text": "Tres montones: alta contaminación (olor fuerte), media y baja. No mezcles."},
            {"name": "Mete cada montón en bolsas de plástico cerradas", "text": "Evita que el humo del piso ahumado contamine prendas que estaban más lejos."},
            {"name": "NO laves a alta temperatura inmediatamente", "text": "El calor fija el olor. Necesitas ozonización previa o lavado especializado."},
            {"name": "Llama a una empresa especializada en limpieza tras incendio", "text": "Recogemos la ropa, la tratamos con ozono o hidroxilo y devolvemos lo recuperable."},
            {"name": "Lo que no se recupera, inventaríalo para el seguro", "text": "Foto de cada prenda perdida + tipo + valor aproximado. Va a la indemnización."},
        ],
        "faq": [
            ("¿Cuánto tarda el tratamiento?",
             "Entre 3 y 7 días desde la recogida. Te avisamos antes de devolver."),
            ("¿Lo cubre el seguro?",
             "Sí. Como continente o como contenido, según tu póliza."),
        ],
        "related": ["como-limpiar-ropa-humo", "como-eliminar-olor-humo"],
    },
    {
        "slug": "como-puedo-eliminar-olor-humo-casa-rapido",
        "title": "Cómo puedo eliminar el olor a humo de mi casa rápidamente",
        "meta": "Cómo puedo eliminar el olor a humo de mi casa rápidamente: pasos inmediatos y por qué los ambientadores empeoran el problema en lugar de solucionarlo.",
        "category": "general",
        "quick_answer": "Para eliminar el olor a humo de tu casa rápidamente tras un incendio: ventila con corrientes suaves, retira textiles afectados, evita ambientadores (enmascaran y fijan el olor) y aplica ozonización por estancias en cuanto puedas. El olor real no se va con limpieza superficial: necesita destruir las moléculas de humo en paredes, conductos y muebles.",
        "sections": [
            {"h2": "El error de los ambientadores",
             "paragraphs": [
                "Los aerosoles y ambientadores no eliminan el olor a humo: lo enmascaran durante horas y al disiparse, el olor vuelve incluso más concentrado porque las moléculas siguen ahí, ahora con perfume encima. Lo correcto es destruirlas químicamente con ozono o hidroxilo.",
             ]},
            {"h2": "Lo que SÍ funciona, por orden de eficacia",
             "list_items": [
                "Ozonización profesional por estancia (la única solución completa).",
                "Tratamiento con generador de hidroxilo si hay personas o mascotas en la vivienda.",
                "Limpieza profunda de superficies, conductos del aire y textiles.",
                "Recambio del aire del extractor de cocina (suele estar saturado).",
             ]},
        ],
        "howto_steps": [
            {"name": "Ventila con corrientes suaves, no fuertes", "text": "Una corriente brusca esparce el hollín a habitaciones limpias. Mejor ventanas semiabiertas durante varias horas."},
            {"name": "Saca a otra estancia los textiles afectados", "text": "Sofás, cortinas, mantas, colchones siguen liberando olor mientras estén allí."},
            {"name": "No uses ambientadores ni encender velas perfumadas", "text": "Empeoran el problema y disimulan el avance del olor."},
            {"name": "Llama para ozonización profesional", "text": "Lo único que ataca el problema en serio. Salimos el mismo día en muchas ciudades."},
        ],
        "faq": [
            ("¿Cuánto tarda la ozonización en eliminar el olor?",
             "Entre 6 y 24 horas por estancia, dependiendo de la intensidad."),
            ("¿Puedo estar en casa mientras se hace?",
             "No con ozono. Sí con hidroxilo (es más lento pero compatible con personas)."),
        ],
        "related": ["como-eliminar-olor-humo", "limpieza-hollin-paredes"],
    },
    {
        "slug": "como-se-hace-memoria-incendio-seguro",
        "title": "Cómo se hace una memoria de incendio para el seguro",
        "meta": "Cómo se hace una memoria de incendio para el seguro: qué contiene, qué fotos hacen falta y por qué una memoria bien hecha acelera el pago de la aseguradora.",
        "category": "seguros",
        "quick_answer": "Una memoria de incendio para el seguro se hace con: portada con datos del siniestro, descripción del daño por estancias, fotos antes y después de cada zona, inventario de bienes afectados, presupuesto desglosado y resumen ejecutivo de una página. Una memoria bien estructurada reduce el plazo de pago de la aseguradora de 40 a 20 días en muchos casos.",
        "sections": [
            {"h2": "Estructura de una memoria que el perito acepta sin pegas",
             "list_items": [
                "Portada: titular, dirección, fecha del siniestro, número de póliza.",
                "Resumen ejecutivo (1 página): qué pasó, qué afectó y qué se ha hecho.",
                "Descripción por estancias: cocina, salón, dormitorios… cada una con foto antes/después.",
                "Inventario detallado: muebles, electrodomésticos, ropa, objetos personales perdidos.",
                "Presupuesto desglosado por concepto y por estancia.",
                "Certificado de descontaminación final (si aplica).",
                "Datos de la empresa de limpieza con NIF y seguro de RC.",
             ]},
            {"h2": "Por qué una memoria mal hecha retrasa el pago",
             "paragraphs": [
                "Si el perito recibe fotos sueltas sin estructura, presupuestos vagos o sin desglose, abrirá expediente de aclaración. Cada aclaración suma 15-30 días al plazo de pago. Por eso entregamos memoria en formato PDF ordenado con índice y mismo formato que pide cada aseguradora.",
             ]},
        ],
        "faq": [
            ("¿La memoria la hace la empresa de limpieza o yo?",
             "Nosotros. Tú no tienes por qué saber qué formato pide el perito."),
            ("¿Cuándo se entrega?",
             "Al finalizar la limpieza, junto con la factura y el certificado final."),
        ],
        "related": ["documentacion-perito-seguros", "como-reclamar-seguro-incendio"],
    },
    {
        "slug": "cuanto-tarda-limpiarse-casa-tras-incendio",
        "title": "Cuánto tarda en limpiarse una casa tras un incendio",
        "meta": "Cuánto tarda en limpiarse una casa tras un incendio: plazos realistas por tipo de siniestro, qué factores aceleran o ralentizan el proceso y cuándo se puede volver a vivir.",
        "category": "general",
        "quick_answer": "Una casa tras un incendio tarda en limpiarse entre 2 y 15 días según el tamaño y la intensidad del fuego. Una cocina aislada: 2-3 días. Un piso con propagación al salón: 5-8 días. Un chalet completo con humo en todas las estancias: 10-15 días. La ozonización final añade 1-2 días por estancia.",
        "sections": [
            {"h2": "Tabla de plazos realistas",
             "table": [
                ("Tipo de siniestro", "Limpieza", "Ozonización", "Total"),
                ("Cocina pequeña", "1-2 días", "1 día", "2-3 días"),
                ("Cocina + salón", "3-4 días", "1-2 días", "4-6 días"),
                ("Piso completo (3 hab.)", "5-7 días", "2-3 días", "7-10 días"),
                ("Chalet o piso grande", "8-12 días", "3 días", "11-15 días"),
                ("Local comercial", "3-5 días", "1-2 días", "4-7 días"),
                ("Nave industrial", "1-3 semanas", "1 semana", "2-4 semanas"),
             ]},
            {"h2": "Qué acelera el plazo",
             "list_items": [
                "Llamar dentro de las primeras 72 horas (el hollín no se ha fijado todavía).",
                "Tener al perito asignado desde día 1 para coordinar.",
                "Permitir trabajar con llaves (sin tener que estar presente cada día).",
                "Sacar voluntariamente lo claramente perdido antes de empezar.",
             ]},
            {"h2": "Qué lo ralentiza",
             "list_items": [
                "Esperar varias semanas antes de actuar (el hollín se mete en paredes y conductos).",
                "Intentar limpiar antes con bayetas húmedas (fija las manchas).",
                "Pisos compartidos con otros vecinos sin coordinación.",
                "Daños estructurales que obligan a paralizar hasta que el albañil reponga.",
             ]},
        ],
        "faq": [
            ("¿Puedo dormir en casa mientras se limpia?",
             "Mejor no hasta la ozonización final. El hollín suelto y los productos no son compatibles con permanencia."),
            ("¿Y si tengo que volver a alquilar el piso?",
             "Te damos plazo cerrado tras la primera visita. Si es vivienda turística, trabajamos en turnos extendidos."),
        ],
        "related": ["cuanto-cuesta-limpieza-tras-incendio", "que-hacer-despues-de-un-incendio"],
    },
    {
        "slug": "necesito-vaciar-piso-tras-incendio",
        "title": "Necesito vaciar mi piso después del incendio: qué hago con todo",
        "meta": "Necesito vaciar mi piso después del incendio: cómo decidir qué tirar, qué tratar y qué guardar, y por qué no debes hacerlo sin foto inventario previo.",
        "category": "general",
        "quick_answer": "Si necesitas vaciar tu piso tras un incendio: no tires nada sin haberlo fotografiado para el seguro, separa por estado (perdido / recuperable con tratamiento / sin daño), no mezcles textiles ahumados con ropa limpia y deja la decisión final a la empresa de limpieza. Tirar antes de inventariar te cuesta dinero del seguro.",
        "sections": [
            {"h2": "Tres montones, no dos",
             "list_items": [
                "<strong>Claramente perdido:</strong> calcinado, derretido, con olor irrecuperable. Foto + nota + a contenedor.",
                "<strong>Recuperable con tratamiento:</strong> textiles, muebles de melamina, electrodomésticos exteriores. Lo retiramos para tratar.",
                "<strong>Sin daño aparente:</strong> normalmente lo que estaba en armarios cerrados. Lo dejamos donde está hasta que el resto esté limpio.",
             ]},
            {"h2": "Errores que cuestan dinero del seguro",
             "list_items": [
                "Tirar sin fotografiar: el perito no puede valorar lo que no ve.",
                "Llevar al punto limpio antes del inventario: ya no se puede reclamar.",
                "Limpiar electrodomésticos por dentro sin esperar al SAT: pierdes la garantía.",
                "Mezclar lo ahumado con lo limpio: contaminas lo que estaba salvado.",
             ]},
        ],
        "howto_steps": [
            {"name": "Antes de mover nada, foto general de cada estancia", "text": "Vista amplia que muestre el estado real del piso."},
            {"name": "Foto detalle de cada bien dañado", "text": "Muebles, electrodomésticos, ropa. Con etiqueta o nota del valor aproximado si te acuerdas."},
            {"name": "Separa físicamente lo perdido en un punto del piso", "text": "Apártalo pero no lo saques aún. El perito puede querer verlo."},
            {"name": "Espera al perito y a la valoración", "text": "Ese tiempo lo aprovechamos limpiando lo que sí se queda."},
            {"name": "Cuando el perito autorice, retiramos lo perdido", "text": "Bajo inventario firmado para que conste en la indemnización."},
        ],
        "faq": [
            ("¿Quién paga la retirada de lo perdido?",
             "Normalmente el seguro lo cubre como gestión de residuos del siniestro."),
            ("¿Tengo que estar yo presente durante la retirada?",
             "No. Trabajamos con llaves y te enviamos el inventario firmado al cierre."),
        ],
        "related": ["limpiar-vivienda-quemada-por-donde-empezar", "que-hacer-despues-de-un-incendio", "limpieza-despues-incendio-suelo-porcelanico-mostoles"],
    },
    {
        "slug": "como-evitar-que-hollin-se-fije",
        "title": "Cómo evitar que el hollín se fije en paredes y muebles tras un incendio",
        "meta": "Cómo evitar que el hollín se fije en paredes y muebles tras un incendio: las 5 acciones de las primeras 24 horas que marcan la diferencia entre limpiar y tener que repintar.",
        "category": "general",
        "quick_answer": "Para evitar que el hollín se fije tras un incendio actúa en las primeras 24-48 horas: no toques las paredes con trapos húmedos, no enciendas calefacción, ventila con suavidad, cubre el mobiliario con plástico y llama a una empresa de limpieza cuanto antes. Cada hora que pasa, el hollín ácido penetra más en los poros del yeso y la madera.",
        "sections": [
            {"h2": "Por qué se fija el hollín",
             "paragraphs": [
                "El hollín es una mezcla de carbono fino + grasa quemada. Cuando se humedece o se calienta, esa grasa se vuelve líquida y penetra en cualquier superficie porosa: yeso, madera, textil, tela. Al enfriarse o secarse, queda dentro. Por eso bayetas húmedas y calefacción son los dos enemigos número uno.",
             ]},
            {"h2": "Las 5 reglas de oro de las primeras 24h",
             "list_items": [
                "<strong>No limpies con agua o trapo húmedo.</strong> La mancha se queda dentro de la pared.",
                "<strong>No enciendas calefacción ni aire acondicionado.</strong> Calienta el hollín y lo fija más rápido.",
                "<strong>Ventila con corrientes suaves, no fuertes.</strong> Las fuertes esparcen el hollín a estancias limpias.",
                "<strong>Cubre muebles con plástico antes de salir del piso.</strong> Evita que se contaminen más.",
                "<strong>Llama a profesionales antes de 72 horas.</strong> El primer pase tiene que ser en seco, con esponja química.",
             ]},
        ],
        "faq": [
            ("¿Y si ya he pasado un trapo húmedo?",
             "Probablemente esa zona necesite imprimación selladora antes de repintar. Aún así no es irreversible."),
            ("¿Hay que dejar la luz encendida o apagada?",
             "Apagada. El calor de las bombillas tradicionales también fija."),
        ],
        "related": ["limpieza-hollin-paredes", "que-hacer-despues-de-un-incendio"],
    },
    {'slug': 'limpieza-despues-incendio-suelo-porcelanico-mostoles',
     'title': 'Limpieza después de incendio: el hollín del suelo que empeora mientras esperas',
     'meta': 'Suelo porcelánico con hollín tras incendio eléctrico en Móstoles: cómo Alpha lo recuperó '
             'con monodisco. Recibe orientación paso a paso.',
     'category': 'ciudad',
     'city': 'Móstoles',
     'quick_answer': 'En una limpieza después de incendio, protege el pavimento desde el primer '
                     'momento: el hollín queda en la superficie, entra en las juntas y cada pisada '
                     'puede extenderlo. En esta vivienda de Móstoles, el porcelánico necesitó '
                     'monodisco para retirar la contaminación sin empujarla más.',
     'sections': [{'h2': 'El reloj empieza cuando el hollín toca las juntas',
                   'paragraphs': ['<img '
                                  'src="/assets/limpieza-despues-incendio-suelo-porcelanico-mostoles.webp" '
                                  'width="960" height="1280" alt="Monodisco limpiando hollín en suelo '
                                  'porcelánico de una vivienda en Móstoles tras incendio eléctrico" '
                                  'loading="lazy">',
                                  'Tras un incendio de cuadro eléctrico, mucha gente mira primero la '
                                  'pared quemada, el cuadro afectado o el olor que queda en la '
                                  'vivienda. Pero en un suelo porcelánico, la parte más delicada puede '
                                  'estar justo debajo de los pies: las juntas que han recibido hollín, '
                                  'agua de arrastre y suciedad fina.',
                                  'En esta vivienda de Móstoles, el pavimento era porcelánico de gran '
                                  'formato. La superficie admitía recuperación, pero el problema no '
                                  'era solo “limpiar lo negro”. El hollín había quedado sobre el suelo '
                                  'y en las líneas de junta, donde se fija de otra manera y donde un '
                                  'fregado doméstico suele mover la suciedad sin retirarla de verdad.',
                                  'Por eso conviene actuar con orden. Si se pisa, se friega o se '
                                  'arrastra el hollín, la suciedad puede pasar de una zona concreta a '
                                  'juntas, bordes y recorridos de paso. La <a '
                                  'href="/servicios/limpieza-tras-incendio/">limpieza tras '
                                  'incendio</a> empieza por entender esa diferencia.']},
                  {'h2': '¿Qué se pierde mientras se espera en un suelo porcelánico?',
                   'paragraphs': ['Se pierde control. El hollín no se queda educadamente en la zona '
                                  'donde cayó; viaja con el calzado, con el agua, con los trapos y con '
                                  'cada intento de “hacer algo” antes de saber por dónde empezar. En '
                                  'una vivienda, ese impulso es humano: abrir ventanas, pasar una '
                                  'fregona, apartar restos, recuperar paso.',
                                  'El problema es que el porcelánico engaña. Como parece resistente, '
                                  'parece que todo admite fuerza. Pero el acabado puede quedar velado '
                                  'si se trabaja mal, y la junta puede oscurecerse más cuanto más se '
                                  'empuja la suciedad hacia ella. Lo que parecía una mancha '
                                  'superficial termina pareciendo parte del suelo.',
                                  'En este caso, la señal estaba en el contraste: piezas recuperables, '
                                  'juntas cargadas y un rastro de hollín que pedía una intervención '
                                  'mecánica, no una limpieza improvisada. La espera, si la zona se '
                                  'sigue usando, facilita que el hollín se reparta por más '
                                  'superficie.']},
                  {'h2': 'La monodisco no se usa para dar brillo: se usa para retirar hollín de forma '
                         'uniforme',
                   'paragraphs': ['La máquina rotativa no se usa para aparentar más intervención, sino '
                                  'para trabajar el suelo de forma constante y controlada. Se usa '
                                  'porque el suelo necesitaba una acción uniforme, controlada y '
                                  'repetible sobre una superficie contaminada por hollín. En un '
                                  'incendio pequeño de origen eléctrico, la suciedad puede parecer '
                                  'limitada, pero su comportamiento sobre el pavimento es muy distinto '
                                  'al polvo corriente.',
                                  'La limpieza mecánica con monodisco ayuda a levantar la carga '
                                  'adherida sin depender de pasadas irregulares a mano. En un suelo '
                                  'porcelánico de vivienda, eso marca la diferencia entre aclarar una '
                                  'zona y recuperar el conjunto. El objetivo es que no queden cercos, '
                                  'sombras ni líneas oscuras que hagan parecer sucio el suelo.',
                                  'Para quien vive allí, el cambio práctico es claro: el suelo vuelve '
                                  'a poder usarse sin arrastrar hollín por la vivienda. No hablamos de '
                                  'una reforma ni de sustituir piezas; hablamos de limpiar con método '
                                  'lo que todavía podía recuperarse.']},
                  {'h2': '¿Por qué las juntas cuentan más que la baldosa?',
                   'paragraphs': ['La baldosa porcelánica suele resistir mejor la agresión '
                                  'superficial. La junta, en cambio, tiene otra textura y otra forma '
                                  'de retener residuos. Ahí se nota si una limpieza después de '
                                  'incendio está pensada para el resultado o solo para que “parezca '
                                  'menos negro” durante un rato.',
                                  'En Móstoles, el objetivo no era dejar una zona aceptable desde '
                                  'lejos. Era recuperar el suelo al 100%, incluyendo esas líneas donde '
                                  'el hollín delata cualquier atajo. Cuando la junta queda grisácea o '
                                  'irregular, el ojo lo lee como suciedad aunque la baldosa ya esté '
                                  'mucho más clara.',
                                  'Por eso conviene mirar el suelo en conjunto: piezas, juntas, bordes '
                                  'y zonas de paso. Un porcelánico recuperado no debe obligarte a '
                                  'explicar dónde estuvo el incendio cada vez que entra alguien. Debe '
                                  'volver a formar parte de la vivienda sin reclamar atención.',
                                  'Hay preocupación, olor, llamadas pendientes y ganas de recuperar '
                                  'normalidad. El error no es sentir prisa ni miedo. El error es '
                                  'convertir esa prisa en pruebas sobre el suelo: frotar una junta, '
                                  'mezclar productos al azar o arrastrar hollín hacia habitaciones '
                                  'limpias.',
                                  'Si estás en una situación parecida, lo más sensato es acotar el '
                                  'paso, evitar pisar la zona afectada y pedir orientación antes de '
                                  'intervenir. En Alpha lo planteamos así porque una decisión pequeña '
                                  'puede ahorrar mucho esfuerzo posterior, sobre todo cuando el daño '
                                  'está en pavimentos y juntas.',
                                  'Para casos locales, la página de <a '
                                  'href="/limpieza-despues-de-incendio-mostoles/">limpieza después de '
                                  'incendio en Móstoles</a> reúne el enfoque de intervención en la '
                                  'zona. Y si dudas sobre qué hacer antes de llamar, la sección de <a '
                                  'href="/faq/">preguntas frecuentes</a> te ayuda a separar lo urgente '
                                  'de lo que puede esperar.']},
                  {'h2': 'Cuando el suelo queda limpio, la vivienda vuelve a ser transitable',
                   'paragraphs': ['Un incendio de cuadro eléctrico deja una interrupción muy concreta: '
                                  'de repente, una parte de la casa ya no se reconoce. El suelo '
                                  'oscurecido refuerza esa sensación porque está en todas las rutas de '
                                  'paso. Lo ves al entrar, al rodear la zona dañada y al intentar '
                                  'imaginar la vivienda limpia otra vez.',
                                  'En este trabajo, la zona tratada quedó recuperada al 100%: el '
                                  'hollín salió del pavimento y las juntas volvieron a verse limpias '
                                  'dentro del conjunto.',
                                  'La decisión útil es no improvisar sobre el suelo afectado y pedir '
                                  'una valoración antes de fregar, mezclar productos o extender el '
                                  'hollín. Si necesitas una limpieza después de incendio en una '
                                  'vivienda, llama al 681811301 o solicita <strong>Recibir orientación '
                                  'paso a paso</strong>. Primero ordenamos la situación; después se '
                                  'decide cómo recuperar el suelo sin empeorarlo.']}],
     'howto_steps': [],
     'faq': [('¿Puedo fregar un suelo porcelánico con hollín después de un incendio?',
              'Puedes retirar paso y evitar que se pise la zona, pero fregar sin orientación puede '
              'arrastrar hollín a las juntas y extenderlo. Si el suelo está contaminado por humo o '
              'hollín, conviene valorar antes qué parte necesita limpieza mecánica profesional.'),
             ('¿La limpieza con monodisco sirve para porcelánico tras un incendio?',
              'Sí, cuando el diagnóstico lo permite. En este caso se utilizó limpieza mecánica con '
              'monodisco sobre suelo porcelánico porque había hollín en superficie y juntas. La clave '
              'es ajustar la intervención al material y al tipo de residuo, no usar fuerza sin '
              'criterio.'),
             ('¿Se pueden recuperar las juntas manchadas por hollín?',
              'Depende del estado de la junta y de cuánto residuo haya retenido, pero no hay que '
              'darlas por perdidas de entrada. En la vivienda de Móstoles, el trabajo permitió '
              'recuperar el suelo al 100%, incluyendo la lectura limpia del conjunto.'),
             ('¿Qué hago antes de pedir una limpieza después de incendio?',
              'Evita pisar la zona afectada, no mezcles productos y no extiendas agua o hollín hacia '
              'otras estancias. Haz fotos generales si necesitas recordar el estado inicial y pide '
              'orientación profesional antes de tocar suelos, juntas o paredes afectadas.')],
     'related': ['cuanto-cuesta-limpieza-tras-incendio',
                 'necesito-vaciar-piso-tras-incendio',
                 'como-eliminar-olor-humo']},
    {'slug': 'limpieza-despues-incendio-vigas-madera-murcia',
     'title': 'Limpieza después de incendio: el reloj no sustituye la revisión de las vigas',
     'meta': 'Limpieza después de incendio en vigas de madera: cómo ordenar las decisiones, '
             'pedir una revisión clara y evitar actuar bajo presión en Murcia.',
     'category': 'ciudad',
     'city': 'Murcia',
     'quick_answer': 'Después de un incendio, es comprensible querer recuperar cuanto antes la '
                     'normalidad. Pero el reloj, por sí solo, no indica qué necesita cada superficie '
                     'ni permite valorar unas vigas de madera. Antes de decidir sobre una limpieza, '
                     'conviene aclarar el alcance, qué se ha observado y qué aspectos siguen '
                     'pendientes de revisión.',
     'sections': [{'h2': 'El plazo no sustituye la revisión de las vigas',
                   'paragraphs': ['<img src="/assets/limpieza-despues-incendio-vigas-madera-murcia.webp" '
                                  'width="583" height="777" '
                                  'alt="Profesional en escalera trabaja con un paño junto a vigas de madera oscuras y un techo claro en una vivienda de Murcia." '
                                  'loading="lazy">',
                                  'En una intervención de limpieza, una fecha sin alcance definido dice '
                                  'poco. Antes de estimar la duración, conviene nombrar qué elementos se '
                                  'revisarán y si la propuesta cubre las vigas, la estancia completa u '
                                  'otras superficies. No son el mismo encargo.',
                                  'La fecha de visita, el momento de recibir una propuesta y la duración '
                                  'de un trabajo son preguntas distintas. Si todavía no se han definido '
                                  'las zonas que entran en la revisión, un plazo único no describe qué '
                                  'ocurrirá en esa vivienda. Pide que separen esas fechas y expliquen '
                                  'qué información falta para concretarlas.',
                                  'La expresión <strong>limpieza después de incendio</strong> abarca '
                                  'situaciones distintas. Sin una revisión del lugar y de las superficies, '
                                  'no se puede concluir qué tareas hacen falta, qué límites existen o si '
                                  'hay otros aspectos que deben valorarse antes. Tampoco es prudente '
                                  'deducir el estado de la madera a partir de una impresión general.',
                                  'Una secuencia sensata empieza por reunir información y separar lo '
                                  'confirmado de lo que aún no se sabe. El paso siguiente es definir el '
                                  'alcance de la revisión y, solo entonces, hablar de opciones. No hay '
                                  'que convertir la rapidez en una prueba de calidad: cada decisión debe '
                                  'responder a lo que se haya podido observar, no a una fecha supuesta.']},
                  {'h2': 'Antes de contratar, pregunta qué incluye la revisión',
                   'paragraphs': ['Pregunta qué zonas y elementos se valorarán, cuáles quedan fuera y '
                                  'qué observaciones respaldan cada conclusión. En una casa con estructura '
                                  'de madera, aclara si la propuesta revisa cada elemento por separado o '
                                  'solo determinadas superficies.',
                                  'La revisión no garantiza que un elemento se limpie o conserve, ni '
                                  'implica que exista un daño. Sirve para separar lo observado de lo que '
                                  'aún requiere valoración.',
                                  'En una vivienda de Murcia con madera vista, la conversación sobre la '
                                  'limpieza debe aclarar qué elementos se incluyen y qué observaciones la '
                                  'sustentan. Saber que la estructura es de madera no permite anticipar '
                                  'el acabado ni el resultado de un servicio; esa precisión ayuda a '
                                  'evitar respuestas genéricas.',
                                  'Cuando estos elementos están en altura, la propuesta también debería '
                                  'precisar qué zonas se revisarán y si el acceso a algún punto queda '
                                  'fuera del alcance inicial. La persona propietaria no necesita elegir '
                                  'equipos ni técnicas; basta con que la valoración identifique límites '
                                  'y explique qué información hace falta para concretar el siguiente paso.']},
                  {'h2': 'Preguntas prudentes antes de decidir',
                   'paragraphs': ['Antes de acordar el trabajo, pregunta qué elementos incluye la '
                                  'revisión, qué observaciones están confirmadas y qué puntos siguen '
                                  'pendientes. También pide que te expliquen los límites de la propuesta '
                                  'con palabras claras.',
                                  'Pregunta qué tareas se incluyen, qué información falta para valorar el '
                                  'caso y cómo te comunicarán un cambio de alcance. No tomes una fecha de '
                                  'respuesta como si confirmara por sí sola el estado de la madera.',
                                  'Estas preguntas ordenan la conversación, no sustituyen una inspección. '
                                  'Si una respuesta depende de una valoración pendiente, conviene dejarlo '
                                  'claro antes de acordar el trabajo.']},
                  {'h2': 'La madera requiere hablar con precisión',
                   'paragraphs': ['Las vigas pueden llamar la atención tras un incendio, pero su '
                                  'apariencia por sí sola no determina qué ocurrió ni qué tratamiento '
                                  'correspondería. La conversación debe distinguir lo que se ha observado '
                                  'de lo que aún requiere valoración. Sin ese contraste, no se puede '
                                  'afirmar si existe hollín, quemadura, daño o un resultado concreto de '
                                  'limpieza.',
                                  'También conviene separar las vigas de los materiales que las rodean. '
                                  'El techo claro, sus revestimientos y la madera pueden formar parte del '
                                  'mismo espacio sin compartir estado ni necesidades. Si una propuesta '
                                  'resume todas las superficies en una frase, es razonable preguntar qué '
                                  'elementos se revisaron y cuáles no, para entender exactamente a qué '
                                  'se refiere cada conclusión.',
                                  'Por eso, una comunicación responsable evita etiquetar las vigas como '
                                  'dañadas, limpias o recuperables sin una valoración fiable. También '
                                  'distingue entre lo que alguien observa y lo que una revisión permite '
                                  'sostener. Si se necesita una respuesta específica sobre un elemento, '
                                  'la pregunta adecuada es qué evaluación permite responderla, no qué '
                                  'conclusión cabe adivinar desde fuera.',
                                  'La página de <a href="/servicios/limpieza-tras-incendio/">limpieza '
                                  'tras incendio</a> puede servir para conocer el servicio y plantear '
                                  'dudas sobre su alcance. La información general no reemplaza la '
                                  'valoración de una vivienda concreta; sí puede ayudar a preparar una '
                                  'conversación más clara.']},
                  {'h2': 'El calendario se concreta después de acordar el alcance',
                   'paragraphs': ['Preguntar por fechas es razonable, pero una fecha estimada debe '
                                  'vincularse a una tarea concreta. La visita de valoración, la '
                                  'preparación de una propuesta y la eventual intervención son momentos '
                                  'distintos. Sin saber qué superficies entran en el trabajo, un plazo '
                                  'único para las vigas no describe lo que va a ocurrir en una vivienda '
                                  'concreta.',
                                  'La respuesta puede indicar qué falta para fijar el siguiente paso, '
                                  'sin adelantar una duración que no se ha confirmado. Así se organiza la '
                                  'recuperación sin presentar el tiempo como garantía. Si cambian las '
                                  'zonas incluidas o aparece una necesidad distinta, la propiedad debería '
                                  'poder entender por qué se modifica el plan y qué parte de la propuesta '
                                  'resulta afectada.',
                                  'Una estimación temporal es más útil cuando identifica a qué tarea '
                                  'corresponde y qué supuestos la acompañan. Pregunta si se refiere a la '
                                  'valoración, a la preparación de una propuesta o al trabajo acordado. '
                                  'Si esas etapas aparecen mezcladas, no podrás saber qué fecha está '
                                  'confirmando la respuesta ni qué puede modificarla.',
                                  'En una vivienda con varias superficies, el alcance puede cambiar si la '
                                  'consulta inicial se amplía. Por eso, pide que cualquier ajuste se '
                                  'explique antes de tomarlo como parte del mismo encargo. La comunicación '
                                  'debe dejar claro qué elemento se incorpora, qué motivo se ha observado '
                                  'y si la previsión temporal necesita revisarse.',
                                  'La planificación también depende de decisiones que corresponden a la '
                                  'propiedad, como confirmar qué áreas desea incluir en la consulta. No '
                                  'hace falta fijar por adelantado una fecha para cada resultado. Primero '
                                  'se aclara qué se revisará; después, quien presenta la propuesta puede '
                                  'explicar qué plazo estima y a qué parte del servicio se refiere.',
                                  'Si varias personas coordinan la recuperación, compartir una descripción '
                                  'común del alcance evita confundir una visita con el inicio del trabajo. '
                                  'Anota qué fecha se ha propuesto para cada etapa y qué información falta '
                                  'para confirmarla. Así, el calendario sirve para organizarse, sin '
                                  'atribuirle respuestas que solo puede dar una valoración de la vivienda.']},
                  {'h2': 'Un orden de decisiones que evita la presión',
                   'paragraphs': ['Primero, conviene identificar qué información está disponible y qué '
                                  'preguntas siguen abiertas. Después, acordar qué revisión hace falta y '
                                  'qué elementos incluye. Con esa base, ya se puede hablar de posibles '
                                  'trabajos, límites y próximos pasos sin prometer resultados ni asignar '
                                  'plazos que no estén confirmados.',
                                  'Si la situación genera dudas, puede resultar útil repasar la página '
                                  'de <a href="/limpieza-despues-de-incendio-murcia/">limpieza después de '
                                  'incendio en Murcia</a> como orientación general. Para cuestiones sobre '
                                  'el olor, está disponible <a href="/blog/como-eliminar-olor-humo/">la '
                                  'información sobre el olor a humo</a>; cualquier decisión sobre una '
                                  'vivienda concreta debe basarse en su valoración, no en una '
                                  'recomendación genérica.',
                                  'El reloj puede ayudar a organizar conversaciones y prioridades, pero '
                                  'no reemplaza esa revisión ni determina qué resultado es posible. Pedir '
                                  'que expliquen el alcance y reconozcan lo que todavía no saben permite '
                                  'decidir con menos presión y con expectativas más realistas.',
                                  'Para recibir orientación paso a paso, llama al '
                                  '<a href="tel:681811301">681811301</a>.']}],
     'howto_steps': [],
     'faq': [('¿El tiempo transcurrido permite saber qué necesitan las vigas?',
              'No por sí solo. Para valorar unas vigas concretas hace falta una revisión que explique '
              'qué se ha observado y qué aspectos siguen sin confirmarse.'),
             ('¿Se puede asegurar de antemano que las vigas se conservarán?',
              'No con la información disponible. La posibilidad de conservarlas o limpiarlas no debe '
              'afirmarse sin una valoración específica.'),
             ('¿Qué conviene preguntar al solicitar una revisión?',
              'Qué zonas y elementos incluye, qué observaciones están confirmadas, qué queda pendiente '
              'y cuáles son los límites de la valoración propuesta.'),
             ('¿Qué diferencia hay entre revisión e intervención?',
              'La revisión recoge observaciones y ayuda a definir el alcance; la intervención es el '
              'trabajo que, si se acuerda, responde a ese alcance. No conviene presentarlos como si '
              'fueran la misma etapa.'),
             ('¿Qué fechas conviene diferenciar al pedir una propuesta?',
              'La visita de valoración, la entrega de la propuesta y el posible inicio del trabajo. '
              'Pide que cada una se explique por separado; sin un alcance definido, no hay un '
              'calendario aplicable a todas las viviendas.')],
     'related': ['cuanto-cuesta-limpieza-tras-incendio',
                 'limpieza-despues-incendio-suelo-porcelanico-mostoles',
                 'como-eliminar-olor-humo']},
    # ---------------- 20261114-0902 · alpha ----------------
    {'slug': 'limpieza-despues-incendio-portal-comunidad-paiporta',
     'title': 'Limpieza después de incendio en Paiporta: por qué el portal tardó más de lo esperado',
     'meta': 'Incendio eléctrico en Paiporta: el portal quedó negro de hollín. Qué puede hacer un vecino antes de que llegue el equipo, qué no debe tocar y por qué el orden de las fases cambia el resultado.',
     'category': 'ciudad',
     'quick_answer': 'Un incendio eléctrico en Paiporta dejó el portal de la comunidad completamente ennegrecido. La limpieza después del incendio tardó más de lo previsto en algunas zonas porque alguien había intentado limpiar en seco antes de llamar. Qué hace bien quien actúa rápido y qué error lo complica todo.',
     'sections': [
         {'h2': 'Llega el olor antes que nadie',
          'paragraphs': [
              '<img src="/assets/limpieza-despues-incendio-portal-comunidad-paiporta.webp" '
              'width="1200" height="800" '
              'alt="Técnico en escalera limpiando azulejos negros de hollín en portal de comunidad de vecinos en Paiporta tras incendio eléctrico" '
              'loading="lazy">',
              'Cuando hay un incendio en un edificio, los vecinos del portal lo saben antes de ver nada. '
              'El olor a quemado baja por la escalera y se instala en el rellano. Después viene la imagen: '
              'las paredes que eran blancas son negras. Los azulejos que brillaban están opacos. El techo '
              'ha cambiado de color.',
              'En una comunidad de Paiporta, un incendio eléctrico produjo exactamente eso. El humo subió '
              'por el portal y se depositó en los azulejos de gres de suelo a techo. El aspecto era el de '
              'un espacio completamente ahumado, aunque la estructura no había sufrido daños mayores.',
              'La reacción natural de los vecinos fue querer limpiar. Y eso, en algunas zonas, complicó el '
              'trabajo posterior.',
          ]},
         {'h2': 'Lo que un vecino puede hacer bien antes de que llegue el equipo',
          'paragraphs': [
              'No todo lo que se puede hacer es malo. Hay acciones que ayudan y no estropean nada:',
              'Fotografiar el estado del portal desde distintos ángulos, con y sin flash. Esas fotos son '
              'útiles para el seguro, para el administrador de finca y como registro del antes. Ventilar '
              'el espacio sin forzar corrientes de aire que redistribuyan el hollín suelto. Avisar al '
              'administrador de finca para que notifique el seguro antes de que nadie toque nada.',
              'Lo que conviene no hacer: pasar trapos en seco por las paredes, usar agua sin producto '
              'específico, ni encender la aspiradora doméstica para intentar retirar el hollín de las '
              'superficies verticales.',
          ]},
         {'h2': 'Por qué el hollín fijado tarda más en salir',
          'paragraphs': [
              'El hollín seco sobre azulejo liso tiene una ventana de actuación. Mientras está en la '
              'superficie, sin contacto y sin humedad, se puede retirar con aspiración y productos '
              'adecuados de forma relativamente eficaz.',
              'Cuando alguien frota en seco, el hollín se incrusta en las juntas y en cualquier '
              'irregularidad de la superficie. Cuando alguien aplica agua sin producto específico, las '
              'partículas se disuelven parcialmente y penetran. En el portal de Paiporta, las zonas que '
              'nadie había tocado salieron más rápido que las que algún vecino había intentado limpiar '
              'a su manera.',
              'La '
              '<a href="/servicios/limpieza-tras-incendio/">limpieza después de incendio</a> '
              'requiere un orden: primero aspiración del hollín suelto, luego producto específico '
              'aplicado de arriba abajo, luego aclarado. Saltarse el primer paso multiplica el tiempo '
              'del segundo.',
          ]},
         {'h2': 'Qué se recupera y qué no',
          'paragraphs': [
              'El azulejo de gres es una superficie que aguanta bien la limpieza después de un incendio '
              'cuando no ha habido calor directo. En el portal de Paiporta, los azulejos recuperaron su '
              'color blanco original. Las fotos del antes y el después muestran el contraste completo.',
              'Las juntas entre azulejos necesitaron más atención: son más porosas que la superficie lisa '
              'y retienen el hollín con más fuerza. En algunos casos, las juntas muy afectadas necesitan '
              'rejuntado posterior a la limpieza.',
              'Los marcos de madera, las luminarias y el buzón también reciben hollín. Dependiendo del '
              'material y del tiempo transcurrido, pueden limpiarse o necesitar sustitución.',
              'Si el portal de tu comunidad ha sufrido un incendio, lo primero es documentar y no tocar. '
              'Consulta también la sección de '
              '<a href="/faq/">preguntas frecuentes sobre limpieza después de incendio</a> '
              'o mira si cubrimos tu zona en '
              '<a href="/limpieza-despues-de-incendio-valencia/">limpieza después de incendio en Valencia</a>. '
              'Para recibir orientación paso a paso, llama al '
              '<a href="tel:681811301">681 81 13 01</a>.',
          ]},
     ],
     'howto_steps': [],
     'faq': [
         ('¿Qué hago si un vecino ha intentado limpiar el hollín antes de llamar a un profesional?',
          'No estropees más. Deja de intentar limpiar y llama al profesional. Cuéntale qué se hizo y '
          'en qué zonas: eso le permite ajustar el producto y la técnica para recuperar esas áreas, '
          'aunque requieran más tiempo.'),
         ('¿Se puede recuperar el color original de los azulejos del portal tras un incendio?',
          'En la mayoría de los casos sí, si la superficie no ha sufrido calor directo intenso. El '
          'azulejo de gres responde bien a la limpieza profesional. Las juntas pueden necesitar más '
          'trabajo o rejuntado posterior.'),
         ('¿Cuánto tiempo puede pasar desde el incendio hasta la limpieza sin que empeore?',
          'Cuanto antes mejor, especialmente si hay humedad ambiental. El hollín seco se fija con la '
          'humedad y el tiempo. En un portal cerrado, unas horas pueden marcar la diferencia en el '
          'trabajo necesario.'),
     ],
     'related': ['limpieza-despues-incendio-suelo-porcelanico-mostoles',
                 'que-hacer-despues-de-un-incendio',
                 'como-eliminar-olor-humo']}
]

CATEGORY_LABEL = {
    "general": "Guía general",
    "seguros": "Seguros",
    "ciudad": "Por ciudad",
}
