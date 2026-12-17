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
    {'slug': 'que-hacer-despues-de-un-incendio',
     'title': 'Qué hacer después de un incendio en casa: guía paso a paso para las primeras 72 horas',
     'meta': 'Qué hacer después de un incendio en casa: cuándo se puede entrar, qué hacer hora a hora, '
             'salud, qué no tocar, cómo ventilar, documentar para el seguro y qué se recupera y qué '
             'no.',
     'category': 'general',
     'quick_answer': 'Después de un incendio en casa: no entre hasta que los bomberos lo autoricen, no reconecte luz ni gas, abra el parte al seguro y fotografíe cada estancia antes de tocar nada. Ventile en cruz sin aire acondicionado, no limpie el hollín con agua y llame a una empresa especializada: las primeras 72 horas deciden qué se recupera.',
     'sections': [{'h2': 'Antes de entrar: lo que deciden los bomberos',
                   'paragraphs': ['Cuando el fuego está apagado la vivienda sigue siendo peligrosa. '
                                  'Puede haber daños en la estructura, un falso techo a punto de caer, '
                                  'cables con el aislamiento fundido y gases de combustión en las '
                                  'habitaciones cerradas. Por eso los bomberos revisan la casa antes '
                                  'de irse, cortan la luz, el gas o el agua si no son seguros, y dicen '
                                  'si se puede entrar y a qué zonas.',
                                  'No reconecte ningún suministro por su cuenta. Si los bomberos han '
                                  'bajado el cuadro o cerrado la llave del gas, lo vuelve a abrir un '
                                  'técnico después de revisar la instalación, no usted. En un fuego '
                                  'eléctrico, el hollín que queda dentro de enchufes y cajas es '
                                  'conductor: dar la luz sin limpiarlos es la forma más rápida de '
                                  'tener un segundo incendio. Y guarde el nombre del parque y la hora '
                                  'de la intervención: el atestado es la primera prueba para el '
                                  'seguro.']},
                  {'h2': 'Las primeras 72 horas, hora a hora',
                   'paragraphs': ['Esto es lo que conviene hacer y en qué orden. No hace falta hacerlo '
                                  'todo el primer día, pero sí en este orden:'],
                   'table': [('Cuándo', 'Qué hacer', 'Por qué'),
                             ('Primeras 2 horas',
                              'Personas y mascotas fuera; esperar la autorización de bomberos; no '
                              'entrar a por nada',
                              'La estructura, los gases y la electricidad siguen siendo un riesgo'),
                             ('Primeras 6 horas',
                              'Abrir el parte al seguro por teléfono o app; anotar el número de '
                              'siniestro; pedir alojamiento alternativo si la póliza lo incluye',
                              'La compañía asigna perito antes y la cobertura de alojamiento suele '
                              'contar desde el parte'),
                             ('Primeras 24 horas',
                              'Entrar solo con autorización, con mascarilla FFP2 y guantes; fotos '
                              'generales desde la puerta de cada estancia y de detalle; no tocar, no '
                              'limpiar, no tirar; abrir ventanas en cruz',
                              'Lo que no está fotografiado el seguro no lo indemniza; el hollín fresco '
                              'todavía no se ha fijado'),
                             ('24 a 72 horas',
                              'Visita técnica de la empresa de limpieza; documentación del estado '
                              'inicial; sacar los textiles que se puedan recuperar para tratamiento; '
                              'empezar por cocina, baño y un dormitorio',
                              'A partir de las 72 horas el hollín ácido se fija en yeso, madera y tela '
                              'y lo que era limpieza pasa a reposición'),
                             ('Después',
                              'Limpieza por estancias, ozonización, memoria para el perito, y solo '
                              'entonces pintura y reposición',
                              'Pintar o reponer sobre hollín hace que el olor vuelva en días')]},
                  {'h2': 'Por qué importan las primeras 72 horas',
                   'paragraphs': ['El hollín no es solo suciedad: es el residuo ácido de la '
                                  'combustión, y entra en todo lo poroso. En las primeras horas está '
                                  'suelto y se puede aspirar y retirar en seco. A partir del segundo o '
                                  'tercer día empieza a reaccionar con la humedad del ambiente y se '
                                  'fija en el yeso de las paredes, en la madera de puertas y vigas, en '
                                  'la fibra de los textiles y en los plásticos. A partir de ahí, lo '
                                  'que se limpiaba se tiene que reponer, y el olor que se ventilaba se '
                                  'queda.',
                                  'Los metales tampoco esperan: el hollín ácido corroe grifería, '
                                  'electrodomésticos de acero y contactos eléctricos en días. Por eso '
                                  'la primera visita de una empresa especializada no es para limpiar '
                                  'todavía: es para documentar, proteger lo que se puede salvar y '
                                  'decidir el orden.']},
                  {'h2': 'Salud: qué no respirar, qué no comer, dónde no dormir',
                   'paragraphs': ['El humo y el hollín irritan ojos, garganta y pulmones horas después '
                                  'de apagado el fuego, y en las personas mayores, los niños y quien '
                                  'tenga asma el efecto es mayor. Entre con mascarilla FFP2, guantes y '
                                  'ropa que pueda tirar. Si alguien tiene tos persistente, mareo o '
                                  'dificultad para respirar, busque atención médica.',
                                  'Tire todos los alimentos que hayan estado expuestos al humo, al '
                                  'calor o al agua de extinción, incluidos los de la nevera y el '
                                  'congelador: la junta de la puerta no es hermética y los gases '
                                  'entran. Lo mismo con los medicamentos y los cosméticos abiertos. No '
                                  'use hornillos de gas, barbacoas ni estufas de camping dentro de '
                                  'casa para calentarse o cocinar mientras no haya luz: producen '
                                  'monóxido de carbono.',
                                  'Y no duerma en la vivienda hasta que esté limpia y ozonizada. El '
                                  'olor a humo concentrado en una habitación cerrada no es una '
                                  'molestia, es exposición continua a partículas de combustión. Si su '
                                  'póliza tiene alojamiento alternativo, es para esto.']},
                  {'h2': 'Qué NO hacer',
                   'paragraphs': ['Estos errores son los que más encarecen la limpieza y más '
                                  'indemnización hacen perder:'],
                   'list_items': ['<strong>No limpie el hollín con un trapo húmedo ni con '
                                  'agua.</strong> Lo fija en el yeso y convierte una limpieza en una '
                                  'imprimación y pintura.',
                                  '<strong>No encienda el aire acondicionado ni la '
                                  'calefacción.</strong> Reparten el hollín por los conductos y por '
                                  'las habitaciones que estaban limpias.',
                                  '<strong>No conecte electrodomésticos ni dé la luz</strong> hasta '
                                  'que un técnico revise la instalación y se limpien mecanismos y '
                                  'cuadro.',
                                  '<strong>No pinte encima del hollín.</strong> El olor atraviesa la '
                                  'pintura en días y hay que volver a empezar.',
                                  '<strong>No tire nada</strong> sin fotografiarlo. Lo que no está '
                                  'documentado el seguro no lo repone.',
                                  '<strong>No lleve la ropa a una tintorería normal.</strong> El '
                                  'lavado en seco convencional sella el olor a humo en la fibra.',
                                  '<strong>No use ambientadores, velas ni inciensos.</strong> '
                                  'Enmascaran el olor y después no se sabe si el tratamiento ha '
                                  'funcionado.',
                                  '<strong>No firme la conformidad del perito</strong> antes de tener '
                                  'el presupuesto de limpieza desglosado.']},
                  {'h2': 'Ventilar sí, pero bien',
                   'paragraphs': ['Ventilar es lo primero que hace todo el mundo, y casi siempre se '
                                  'hace mal. Lo correcto es abrir en cruz, dos ventanas enfrentadas, '
                                  'para que el aire entre por un lado y salga por otro sin remover el '
                                  'hollín que está posado. Lo incorrecto es poner un ventilador '
                                  'apuntando a las paredes, encender el aire acondicionado o la '
                                  'calefacción, o abrir solo la ventana de la habitación quemada, que '
                                  'empuja el humo hacia el resto de la casa. Si la vivienda tiene '
                                  'ventilación mecánica, apáguela: el sistema reparte el olor por '
                                  'todos los conductos.']},
                  {'h2': 'Documentar para el seguro desde el primer día',
                   'paragraphs': ['La Ley de Contrato de Seguro da siete días para comunicar el '
                                  'siniestro, pero cada hora que pasa sin fotos es una partida menos. '
                                  'Haga una foto general desde la puerta de cada estancia, incluidas '
                                  'las que no vieron el fuego pero huelen a humo, y después fotos de '
                                  'detalle de cada cosa dañada: muebles, ropa, electrodomésticos, '
                                  'paredes. Guárdelas con la fecha. Pida a la empresa de limpieza el '
                                  'presupuesto desglosado por estancias y la memoria con fotos antes y '
                                  'después: es lo que el perito valora. Lo explicamos en <a '
                                  'href="/blog/seguro-cubre-limpieza-incendio/">qué cubre el '
                                  'seguro</a> y en <a href="/blog/documentacion-perito-seguros/">qué '
                                  'pide el perito</a>.']},
                  {'h2': 'Qué se recupera y qué no',
                   'paragraphs': ['Orientación general; cada caso lo decide el estado real y lo '
                                  'documentamos en la memoria:'],
                   'table': [('Elemento', 'Normalmente', 'Condición'),
                             ('Paredes y techos de yeso',
                              'Se recuperan',
                              'Si se limpian en seco antes de 72 horas y nadie ha pasado un trapo '
                              'húmedo'),
                             ('Madera: puertas, vigas, tarima',
                              'Se recupera',
                              'Si no está carbonizada; el hollín superficial sale con esponja química'),
                             ('Suelos de terrazo, gres, hidráulico',
                              'Se recuperan',
                              'Limpieza en seco primero, desengrasado después'),
                             ('Ropa, cortinas, tapicerías',
                              'Depende',
                              'Tratamiento específico fuera de la vivienda; lo que no, se documenta '
                              'para reponer'),
                             ('Colchones y almohadas',
                              'Casi nunca',
                              'Absorben el olor en profundidad; se reponen con cargo al contenido'),
                             ('Electrodomésticos y electrónica',
                              'Depende',
                              'Revisión por técnico; el hollín dentro corroe contactos y placas'),
                             ('Plásticos derretidos o deformados', 'No', 'Se documentan y se reponen'),
                             ('Alimentos, medicamentos, cosméticos abiertos',
                              'No',
                              'Se tiran, incluidos nevera y congelador'),
                             ('Documentos y fotos en papel',
                              'A veces',
                              'Se airean en seco; no se limpian con agua ni se apilan húmedos')]},
                  {'h2': 'Cuándo llamar a una empresa especializada y cuándo volver a casa',
                   'paragraphs': ['Siempre que haya hollín en más de una estancia, olor en '
                                  'habitaciones que no vieron el fuego, o humo en conductos, escalera '
                                  'o patio, la limpieza doméstica no basta. Una empresa especializada '
                                  'no viene a fregar: viene a documentar, a retirar el hollín en seco '
                                  'por capas, a tratar los textiles fuera y a ozonizar cada estancia '
                                  'hasta que el medidor marca cero. La visita técnica debe ser '
                                  'gratuita y el presupuesto, cerrado y por estancias.',
                                  'Vuelva a dormir en casa cuando la ozonización haya terminado, se '
                                  'haya ventilado y no quede olor en ninguna habitación con la puerta '
                                  'cerrada durante una hora. Si a las 48 horas de la entrega nota '
                                  'olor, en nuestro caso volvemos sin cobrar. En las páginas de <a '
                                  'href="/limpieza-despues-de-incendio-madrid/">Madrid</a>, <a '
                                  'href="/limpieza-despues-de-incendio-sevilla/">Sevilla</a> y <a '
                                  'href="/limpieza-despues-de-incendio-alicante/">Alicante</a> '
                                  'explicamos qué cambia según el tipo de vivienda de cada ciudad.']}],
     'howto_steps': [{'name': 'Espere la autorización de bomberos',
                      'text': 'No entre a por nada. Anote el parque, la hora y pida el atestado si lo '
                              'hay.'},
                     {'name': 'Abra el parte al seguro',
                      'text': 'Por teléfono o app, en las primeras horas. Indique estancias afectadas '
                              'por fuego y por humo y anote el número de siniestro.'},
                     {'name': 'Entre protegido y fotografíe todo',
                      'text': 'Mascarilla FFP2, guantes. Una foto general desde la puerta de cada '
                              'estancia y de detalle de cada daño. No toque, no limpie, no tire.'},
                     {'name': 'No reconecte luz ni gas',
                      'text': 'Lo hace un técnico tras revisar la instalación. En fuego eléctrico, '
                              'antes hay que limpiar mecanismos y cuadro.'},
                     {'name': 'Ventile en cruz, sin aparatos',
                      'text': 'Dos ventanas enfrentadas. Sin aire acondicionado, calefacción, '
                              'ventiladores ni ventilación mecánica.'},
                     {'name': 'Tire alimentos y medicamentos expuestos',
                      'text': 'Incluidos los de nevera y congelador. No cocine con gas ni estufas de '
                              'camping dentro de casa.'},
                     {'name': 'Llame a una empresa especializada en 24 horas',
                      'text': 'Visita técnica gratuita, presupuesto cerrado por estancias y memoria '
                              'para el perito. Las 72 horas corren desde el fuego, no desde la '
                              'llamada.'},
                     {'name': 'No duerma en casa hasta la ozonización',
                      'text': 'Use el alojamiento alternativo de la póliza si lo tiene. Vuelva cuando '
                              'no quede olor en ninguna habitación cerrada.'}],
     'faq': [('¿Cuándo puedo volver a entrar en casa después de un incendio?',
              'Cuando los bomberos lo autoricen, y solo a las zonas que indiquen. Aunque el fuego esté '
              'apagado puede haber daños en la estructura, gases en habitaciones cerradas e '
              'instalación eléctrica afectada. No es una formalidad.'),
             ('¿Puedo dormir en casa si solo se ha quemado la cocina?',
              'Mejor no, al menos los primeros días. El olor que se nota en el resto de la casa es '
              'exposición a partículas de combustión, y la ozonización exige la vivienda cerrada y sin '
              'personas ni mascotas. Si su póliza incluye alojamiento alternativo, es para esto.'),
             ('¿Qué hago con la comida de la nevera y los medicamentos?',
              'Tirarlos, aunque parezcan intactos. La junta de la nevera no es hermética y los gases '
              'de combustión entran. Fotografíelos antes: el contenido de la nevera también es partida '
              'de contenido para el seguro.'),
             ('¿Y la ropa que huele a humo?',
              'No la lave en casa ni la lleve a una tintorería convencional: el lavado en seco con '
              'percloroetileno sella el olor. Sáquela de la vivienda en bolsas, inventaríela y que la '
              'trate un proceso específico. Lo que no se recupera se documenta para que el seguro lo '
              'reponga.'),
             ('¿Cuánto tarda la limpieza?',
              'Una cocina pequeña, dos o tres días; un piso completo con olor en todas las estancias, '
              'entre cinco y diez. Lo que más alarga el plazo es haber esperado más de 72 horas o '
              'haber limpiado con agua antes de la primera visita.'),
             ('¿La limpieza la paga el seguro?',
              'En la mayoría de pólizas de hogar, sí, dentro de la garantía de incendio, con parte en '
              'plazo, fotos y presupuesto desglosado. Las zonas comunes las cubre el seguro de la '
              'comunidad. Lo explicamos en qué cubre el seguro en una limpieza tras incendio.')],
     'related': ['como-eliminar-olor-humo',
                 'limpieza-hollin-paredes',
                 'seguro-cubre-limpieza-incendio',
                 'necesito-vaciar-piso-tras-incendio']},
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
    {'slug': 'cuanto-cuesta-limpieza-tras-incendio',
     'title': 'Cuánto cuesta una limpieza tras incendio en 2026: precios por tipo de vivienda y qué '
              'incluye',
     'meta': 'Cuánto cuesta una limpieza tras incendio: rangos de precio por cocina, piso, chalet y '
             'local, qué incluye un presupuesto serio, qué lo encarece y cómo lo paga el seguro.',
     'category': 'general',
     'quick_answer': 'Una limpieza tras incendio cuesta, orientativamente, entre 800 y 1.500 euros para una cocina con hollín localizado, entre 2.500 y 8.000 para un piso completo con olor en todas las estancias y desde 3.000 para un local. El precio real sale tras la visita técnica gratuita, y en la mayoría de pólizas de hogar lo cubre el seguro.',
     'sections': [{'h2': 'Rangos orientativos por tipo de siniestro',
                   'paragraphs': ['Estos son los rangos que manejamos al valorar una vivienda o un '
                                  'local. Son orientativos: el precio cerrado lo damos por escrito '
                                  'después de ver el daño, y no cambia salvo que al desmontar aparezca '
                                  'algo que no se veía, y en ese caso se lo decimos antes de seguir.'],
                   'table': [('Tipo de siniestro',
                              'Rango habitual',
                              'Plazo de trabajo',
                              'Qué suele incluir'),
                             ('Cocina pequeña con hollín localizado',
                              '800 – 1.500 €',
                              '1-2 días',
                              'Campana, muebles altos, techo, azulejos y ozonización de la cocina'),
                             ('Cocina con humo en salón y pasillo',
                              '1.500 – 3.000 €',
                              '2-3 días',
                              'Lo anterior más paredes, techos y textiles del salón, ozonización por '
                              'estancias'),
                             ('Piso completo con hollín y olor',
                              '2.500 – 8.000 €',
                              '5-10 días',
                              'Todas las estancias, armarios por dentro, conductos, textiles '
                              'inventariados y memoria para el seguro'),
                             ('Vivienda grande o chalet',
                              '6.000 – 15.000 €',
                              '1-3 semanas',
                              'Varias plantas, escaleras, garaje y exteriores afectados'),
                             ('Local comercial pequeño',
                              '3.000 – 8.000 €',
                              '3-7 días',
                              'Sala, cocina o almacén, certificado de descontaminación para reabrir'),
                             ('Nave industrial',
                              'Desde 8.000 €',
                              'Según superficie',
                              'Trabajo en altura, maquinaria y turnos para no parar la producción')]},
                  {'h2': 'Por qué en internet ves desde 500 hasta 4.000 euros por el mismo piso',
                   'paragraphs': ['Si busca precios, verá dos mundos. Los portales de presupuestos '
                                  'como Habitissimo publican medias de 5 a 7 euros por metro cuadrado '
                                  'y ponen un piso de 90 metros en unos 500 euros. Las empresas '
                                  'especializadas en descontaminación sitúan ese mismo piso entre '
                                  '1.500 y 4.000 euros. No es que unos mientan: es que no hablan del '
                                  'mismo trabajo.',
                                  'Los 500 euros corresponden a una limpieza doméstica a fondo: '
                                  'fregar, aspirar y ventilar. Eso elimina la suciedad visible, pero '
                                  'no el hollín ácido que ya ha entrado en el yeso, ni el olor que se '
                                  'ha quedado en los textiles y en los conductos. A las dos semanas la '
                                  'casa vuelve a oler y la pared vuelve a manchar. Los 1.500 a 4.000 '
                                  'euros corresponden a una limpieza técnica: esponja química en seco '
                                  'capa a capa, desengrasado, ozonización dosificada por estancia, '
                                  'textiles tratados fuera de la vivienda y una memoria fotográfica '
                                  'que el perito acepta.',
                                  'Nuestra recomendación es sencilla: pida siempre que le detallen qué '
                                  'incluye el precio. Si la palabra ozono, hollín o memoria para el '
                                  'seguro no aparece, está pagando una limpieza normal para un '
                                  'problema que no lo es.']},
                  {'h2': 'Qué hace variar el precio',
                   'paragraphs': ['Ocho factores explican casi toda la diferencia entre un presupuesto '
                                  'y otro:'],
                   'list_items': ['<strong>Superficie afectada.</strong> No la de la vivienda, sino la '
                                  'que ha tocado el humo. Una cocina cerrada con la puerta puesta es '
                                  'un trabajo; una cocina abierta al salón es otro.',
                                  '<strong>Tipo de hollín.</strong> El de aceite y grasa (cocina) es '
                                  'viscoso y se desengrasa; el de un incendio eléctrico es seco y se '
                                  'aspira; el de plásticos y sintéticos es pegajoso y es el que más '
                                  'horas exige.',
                                  '<strong>Tiempo transcurrido.</strong> Pasadas 72 horas el hollín '
                                  'empieza a fijarse en el yeso y en la madera. Lo que el primer día '
                                  'se limpia, a la semana hay que imprimar y pintar. Cuanto más tarde '
                                  'nos llame, más superficie hay que reponer y más cuesta.',
                                  '<strong>Textiles y mobiliario.</strong> Sofás, colchones, cortinas '
                                  'y ropa se tratan fuera de la vivienda con un proceso específico. Es '
                                  'una partida aparte y la más variable.',
                                  '<strong>Número de estancias que hay que ozonizar.</strong> La '
                                  'ozonización se dosifica por metros cúbicos y por tiempo; cada '
                                  'estancia cerrada es una sesión.',
                                  '<strong>Escombros y retirada.</strong> Muebles calcinados, '
                                  'electrodomésticos y restos de obra necesitan contenedor y gestión '
                                  'del residuo.',
                                  '<strong>Acceso y altura.</strong> Un cuarto sin ascensor en una '
                                  'finca antigua, techos de más de tres metros o una nave con cerchas '
                                  'suponen más horas por metro.',
                                  '<strong>Zonas comunes.</strong> Si el humo ha subido por la '
                                  'escalera o el patio, el portal y los rellanos son un presupuesto '
                                  'aparte, que va al seguro de la comunidad.']},
                  {'h2': 'Por metros, por horas o por estancias: cómo se calcula de verdad',
                   'paragraphs': ['Hay tres formas de presupuestar. Por metro cuadrado es la más '
                                  'habitual en los portales, y la menos fiable, porque el hollín no se '
                                  'reparte por igual en toda la casa. Por horas de cuadrilla es como '
                                  'calculan internamente la mayoría de empresas del sector: una '
                                  'cuadrilla de dos técnicos con su equipo tiene un coste por hora '
                                  'que, multiplicado por los días de trabajo, da el grueso del precio.',
                                  'Nosotros presupuestamos por estancias y por conceptos. Cada '
                                  'habitación lleva sus partidas: paredes y techos, suelo, '
                                  'carpintería, textiles, ozonización. Así el propietario ve qué paga '
                                  'y el perito del seguro ve qué valora, estancia por estancia, con '
                                  'las fotos del antes al lado. Es el formato que menos discusiones '
                                  'genera después.']},
                  {'h2': 'Qué partidas aparecen en un presupuesto y cuáles deberían ir incluidas',
                   'paragraphs': ['Esta es la lista de conceptos que debería ver en cualquier '
                                  'presupuesto de limpieza tras incendio, y cómo los tratamos '
                                  'nosotros:'],
                   'table': [('Partida', 'Cómo se cobra en el mercado', 'En nuestro presupuesto'),
                             ('Visita técnica y valoración',
                              'A veces se cobra como desplazamiento',
                              'Gratuita y sin compromiso'),
                             ('Memoria fotográfica para el seguro',
                              'Suele ir aparte o no existe',
                              'Incluida, por estancias, con fotos antes y después'),
                             ('Limpieza de hollín en paredes, techos y suelos',
                              'Por m² o por horas',
                              'Por estancia, con el método (seco, desengrasado, aclarado) detallado'),
                             ('Ozonización o hidroxilo',
                              'Aparte, por sesión (los portales citan 90-150 € por sesión)',
                              'Incluida en cada estancia tratada'),
                             ('Textiles, ropa y mobiliario tapizado',
                              'Aparte, por pieza o por kilo',
                              'Aparte, con inventario pieza a pieza y lo irrecuperable documentado'),
                             ('Retirada de escombros y residuos',
                              'Contenedor y gestión aparte',
                              'Aparte, con el coste del contenedor indicado antes'),
                             ('Zonas comunes (portal, escalera, patio)',
                              'Mezclado con la vivienda',
                              'Presupuesto separado para el seguro de la comunidad'),
                             ('Garantía de olor',
                              'Rara vez por escrito',
                              'Si a las 48 horas de la entrega queda olor, volvemos sin coste')]},
                  {'h2': 'Tres escenarios tipo, con números',
                   'paragraphs': ['Son escenarios orientativos para que se haga una idea, no facturas '
                                  'de trabajos concretos.',
                                  '<strong>Sartén que prende en una cocina de 9 metros, puerta '
                                  'cerrada.</strong> Hollín de grasa en campana, muebles altos, techo '
                                  'y azulejos; olor en el pasillo. Dos técnicos, dos días, una sesión '
                                  'de ozono en cocina y otra en pasillo. Entre 900 y 1.400 euros. El '
                                  'seguro del hogar lo suele cubrir íntegro.',
                                  '<strong>Incendio eléctrico en el salón de un piso de 80 metros, '
                                  'humo en todas las habitaciones.</strong> Hollín seco en paredes y '
                                  'techos de toda la vivienda, armarios por dentro, ropa y cortinas a '
                                  'tratar fuera, cuadro eléctrico y mecanismos a limpiar antes de dar '
                                  'la luz. Dos técnicos, seis a ocho días, ozonización de cinco '
                                  'estancias. Entre 3.500 y 6.000 euros más la partida de textiles.',
                                  '<strong>Fuego en la cocina de un restaurante de 120 '
                                  'metros.</strong> Campana y conductos, techo de la cocina, sala con '
                                  'olor, cámara y almacén. Turnos de noche para abrir la sala al '
                                  'tercer día. Entre 4.000 y 8.000 euros, con certificado de '
                                  'descontaminación.',
                                  'Si quiere ver cómo se traduce esto en una ciudad concreta, en las '
                                  'páginas de <a '
                                  'href="/limpieza-despues-de-incendio-madrid/">Madrid</a>, <a '
                                  'href="/limpieza-despues-de-incendio-barcelona/">Barcelona</a> y <a '
                                  'href="/limpieza-despues-de-incendio-valencia/">Valencia</a> '
                                  'explicamos qué cambia según el tipo de finca de cada zona.']},
                  {'h2': 'Cuándo lo paga el seguro y cuánto adelanta usted',
                   'paragraphs': ['En la mayoría de pólizas de hogar la limpieza tras incendio entra '
                                  'dentro de la cobertura de incendio, siempre que haya parte, memoria '
                                  'fotográfica y presupuesto desglosado. Si el humo ha afectado a la '
                                  'escalera, el portal o el patio, eso lo cubre el seguro de la '
                                  'comunidad de propietarios, no el suyo. Por eso entregamos dos '
                                  'presupuestos cuando hace falta.',
                                  'Lo que sí puede tener que asumir: la franquicia de su póliza, si la '
                                  'tiene; los conceptos que el perito deje fuera; y, en algunas '
                                  'compañías, el adelanto del importe hasta que la aseguradora paga. '
                                  'Lo habitual es que trabajemos directamente con el perito y que '
                                  'usted no adelante nada, pero lo dejamos claro antes de empezar, no '
                                  'después. Tiene el detalle en <a '
                                  'href="/blog/seguro-cubre-limpieza-incendio/">qué cubre el seguro en '
                                  'una limpieza tras incendio</a> y en <a '
                                  'href="/blog/documentacion-perito-seguros/">qué documentación pide '
                                  'el perito</a>.']},
                  {'h2': 'Errores que encarecen la limpieza',
                   'list_items': ['<strong>Pasar un trapo húmedo por la pared.</strong> Fija el hollín '
                                  'en el yeso y convierte una limpieza en una imprimación y pintura.',
                                  '<strong>Pintar encima.</strong> El olor atraviesa la pintura en '
                                  'días y hay que volver a empezar, ahora con dos capas que quitar.',
                                  '<strong>Esperar más de 72 horas.</strong> Cada día que pasa hay más '
                                  'superficie que ya no se recupera.',
                                  '<strong>Tirar cosas sin fotografiarlas.</strong> Lo que no está '
                                  'documentado el seguro no lo repone.',
                                  '<strong>Llevar la ropa a una tintorería normal.</strong> El lavado '
                                  'en seco convencional sella el olor a humo en la fibra.',
                                  '<strong>Usar ambientadores o velas.</strong> Enmascaran el olor y '
                                  'dificultan medir si el tratamiento ha funcionado.']}],
     'howto_steps': [{'name': 'Llame antes de tocar nada',
                      'text': 'Cuanto menos se mueva, mejor valora el seguro y menos cuesta limpiar. '
                              'Haga fotos generales de cada estancia desde la puerta.'},
                     {'name': 'Pida la visita técnica',
                      'text': 'Debe ser gratuita. Que miren armarios por dentro, conductos, cuadro '
                              'eléctrico y zonas comunes, no solo la habitación del fuego.'},
                     {'name': 'Exija el desglose por estancias y conceptos',
                      'text': 'Paredes, techos, suelo, textiles, ozonización, escombros y zonas '
                              'comunes, cada uno con su importe. Un precio único por metro cuadrado no '
                              'sirve para el perito.'},
                     {'name': 'Compruebe qué va incluido',
                      'text': 'Memoria fotográfica, tratamiento de olor y garantía por escrito. Si van '
                              'aparte, súmelos antes de comparar.'},
                     {'name': 'Compare el plazo, no solo el precio',
                      'text': 'Un presupuesto más barato que tarda tres semanas le cuesta tres semanas '
                              'fuera de casa o con el negocio cerrado.'}],
     'faq': [('¿Hay que pagar la visita técnica o el presupuesto?',
              'No. La visita y el presupuesto son gratuitos y sin compromiso. Si una empresa le cobra '
              'el desplazamiento para valorar, pregunte si lo descuenta del trabajo.'),
             ('¿Por qué mi presupuesto es más caro que la media por metro cuadrado que he visto en '
              'internet?',
              'Porque esa media corresponde a una limpieza doméstica, no a una descontaminación. El '
              'hollín ácido, la ozonización por estancias, los textiles tratados fuera y la memoria '
              'para el seguro no están en esos 5 o 7 euros por metro.'),
             ('¿Quién paga si lo cubre el seguro?',
              'Lo normal es que trabajemos directamente con el perito y que usted no adelante nada, '
              'salvo la franquicia si su póliza la tiene. Lo dejamos por escrito antes de empezar.'),
             ('¿Cuánto cuesta solo quitar el olor a humo?',
              'Si el hollín ya está limpio, la ozonización por estancia es la partida más pequeña. '
              'Pero el olor que vuelve suele venir de hollín que sigue en algún sitio: conductos, '
              'extractor, tambor de la persiana. Por eso no vendemos el olor por separado sin revisar '
              'primero.'),
             ('¿La limpieza de la escalera va en mi presupuesto?',
              'No. Portal, escalera, ascensor y patio son zonas comunes y las cubre el seguro de la '
              'comunidad. Preparamos un presupuesto aparte para el administrador de fincas.'),
             ('¿El precio puede subir una vez empezado el trabajo?',
              'Solo si al desmontar aparece daño que no se veía, por ejemplo hollín detrás de un '
              'armario empotrado o en un falso techo. Se lo decimos ese mismo día, con fotos, y usted '
              'decide antes de que sigamos.')],
     'related': ['seguro-cubre-limpieza-incendio',
                 'documentacion-perito-seguros',
                 'cuanto-tarda-limpiarse-casa-tras-incendio']},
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
    {'slug': 'seguro-cubre-limpieza-incendio',
     'title': '¿La limpieza tras incendio la cubre el seguro? Guía 2026',
     'meta': '¿La limpieza tras incendio la cubre el seguro? Qué incluye la garantía de incendio, '
             'continente y contenido, hogar frente a comunidad, exclusiones, plazos legales y cómo '
             'cobrar sin trabas.',
     'category': 'seguros',
     'quick_answer': 'Sí, en la mayoría de pólizas de hogar la limpieza tras incendio está cubierta '
                     'dentro de la garantía de incendio: daños del fuego, del humo y del hollín, de la '
                     'extinción, desescombro y descontaminación. Hace falta dar el parte en siete '
                     'días, no tocar nada antes de documentar y entregar al perito una memoria con '
                     'fotos y presupuesto por estancias.',
     'sections': [{'h2': 'Qué cubre la garantía de incendio de una póliza de hogar',
                   'paragraphs': ['La garantía de incendio es la base de cualquier seguro de hogar y '
                                  'casi nunca es opcional. Lo que cambia de una compañía a otra son '
                                  'los límites, las franquicias y la letra pequeña de humo y hollín. '
                                  'Esto es lo que suele incluir y dónde mirarlo en su póliza:'],
                   'table': [('Concepto', 'Cobertura habitual', 'Dónde mirarlo'),
                             ('Daños directos del fuego',
                              'Cubiertos hasta el capital de continente y contenido',
                              'Garantía de incendio, capitales asegurados'),
                             ('Daños por humo y hollín',
                              'Cubiertos si son consecuencia de un incendio; algunas pólizas los '
                              'limitan a humo accidental y repentino',
                              'Garantía de incendio o de humo, límites por garantía'),
                             ('Daños por la extinción (agua, espuma, polvo)',
                              'Cubiertos como parte del siniestro',
                              'Garantía de incendio'),
                             ('Desescombro y limpieza',
                              'Cubiertos, a veces con un límite propio (porcentaje del capital)',
                              'Gastos de desescombro y salvamento'),
                             ('Descontaminación y tratamiento del olor',
                              'Cubiertos cuando forman parte del presupuesto de limpieza aceptado por '
                              'el perito',
                              'Garantía de incendio, presupuesto desglosado'),
                             ('Reposición de muebles, ropa y electrodomésticos',
                              'Cubiertos hasta el capital de contenido, a valor de nuevo o real según '
                              'póliza',
                              'Capital de contenido, valor de reposición'),
                             ('Alojamiento alternativo',
                              'En muchas pólizas, si la vivienda no es habitable, con límite de días o '
                              'importe',
                              'Inhabitabilidad de la vivienda'),
                             ('Daños causados a vecinos',
                              'Cubiertos por la responsabilidad civil de la póliza',
                              'Responsabilidad civil familiar o del inmueble')]},
                  {'h2': 'Continente y contenido: por qué importa en una limpieza',
                   'paragraphs': ['La póliza reparte la vivienda en dos capitales. El '
                                  '<strong>continente</strong> es lo que no se puede llevar: paredes, '
                                  'techos, suelos, puertas, instalaciones fijas, cocina amueblada. El '
                                  '<strong>contenido</strong> es todo lo demás: muebles, ropa, '
                                  'electrodomésticos, cortinas, libros. Una limpieza tras incendio '
                                  'toca los dos, y el perito valora cada partida contra su capital.',
                                  'Esto tiene una consecuencia práctica: si su contenido está '
                                  'asegurado por 20.000 euros y la ropa, los sofás y los colchones que '
                                  'hay que tratar o reponer suman más, la compañía paga hasta el '
                                  'límite. Y si el capital del continente es muy inferior al valor '
                                  'real de la vivienda, puede aplicarse la regla proporcional de '
                                  'infraseguro que recoge la Ley de Contrato de Seguro: la aseguradora '
                                  'indemniza en la misma proporción en que estaba asegurado el bien. '
                                  'Revise los capitales antes de que haga falta; después del incendio '
                                  'ya no se pueden cambiar.',
                                  'Por eso nuestra memoria separa siempre las partidas de continente '
                                  '(paredes, techos, suelos, carpintería) de las de contenido '
                                  '(textiles tratados, mobiliario recuperado, mobiliario irrecuperable '
                                  'inventariado). Al perito le facilita el trabajo y al propietario le '
                                  'evita que una partida se quede sin asignar.']},
                  {'h2': 'Hogar o comunidad: quién paga cada parte',
                   'paragraphs': ['Cuando el humo sale de la vivienda, entra en juego el seguro de la '
                                  'comunidad de propietarios. La regla general es sencilla, pero '
                                  'conviene tenerla clara antes de pedir presupuesto:'],
                   'table': [('Elemento afectado', 'Qué póliza lo cubre'),
                             ('Interior de la vivienda donde empezó el fuego',
                              'Seguro de hogar del propietario (o del inquilino, según su póliza de '
                              'contenido)'),
                             ('Portal, escalera, rellanos, ascensor, patio de luces',
                              'Seguro de la comunidad de propietarios'),
                             ('Fachada, cubierta, bajantes y conductos comunes',
                              'Seguro de la comunidad'),
                             ('Vivienda de un vecino manchada por el humo',
                              'Su propio seguro de hogar, que después puede repetir contra la '
                              'responsabilidad civil del causante'),
                             ('Garaje y trasteros comunitarios',
                              'Seguro de la comunidad, salvo que el trastero esté asegurado como anexo '
                              'de la vivienda')]},
                  {'h2': 'Lo que puede quedar fuera',
                   'paragraphs': ['La garantía de incendio es amplia, pero hay cinco situaciones en '
                                  'las que el seguro recorta o deniega. Conviene conocerlas antes de '
                                  'discutir con el perito:'],
                   'list_items': ['<strong>Franquicia.</strong> Si su póliza la tiene, se descuenta de '
                                  'la indemnización. No es un recorte de cobertura, pero sorprende si '
                                  'no se sabía.',
                                  '<strong>Límites de humo y hollín.</strong> Algunas compañías cubren '
                                  'el humo solo cuando es accidental y repentino, con un sublímite, y '
                                  'excluyen la acción continuada del humo (una chimenea que ahúma '
                                  'durante meses). Un incendio es siempre repentino, pero el sublímite '
                                  'puede ser bajo.',
                                  '<strong>Dolo o culpa grave.</strong> La ley excluye el siniestro '
                                  'causado de mala fe por el asegurado. Un descuido corriente, como '
                                  'una sartén olvidada o una vela, no es culpa grave y está cubierto.',
                                  '<strong>Vivienda desocupada.</strong> Muchas pólizas reducen o '
                                  'excluyen coberturas si la vivienda lleva más de un número de días '
                                  'seguidos sin habitar. Revise ese plazo si es segunda residencia.',
                                  '<strong>Infraseguro y mejoras.</strong> Si los capitales son '
                                  'inferiores al valor real, la indemnización se reduce en proporción. '
                                  'Y el seguro repone lo que había, no una reforma mejor.']},
                  {'h2': 'Plazos que marca la Ley de Contrato de Seguro',
                   'paragraphs': ['Tres plazos conviene tener apuntados. El primero es suyo: el '
                                  'artículo 16 de la Ley de Contrato de Seguro obliga a comunicar el '
                                  'siniestro en un máximo de siete días desde que se conoce, salvo que '
                                  'la póliza dé más. Si se pasa, la aseguradora puede reclamarle los '
                                  'daños que ese retraso le haya causado; en la práctica, cuanto antes '
                                  'abra el parte, antes viene el perito.',
                                  'El segundo es de la compañía: según el artículo 18, debe pagar en '
                                  'los cuarenta días siguientes a la declaración del siniestro, al '
                                  'menos, el importe mínimo de lo que pueda deber, aunque la '
                                  'valoración completa tarde más. Si se retrasa sin causa justificada, '
                                  'el artículo 20 prevé intereses de demora.',
                                  'El tercero es el de los peritos: si no hay acuerdo sobre el '
                                  'importe, el artículo 38 permite que cada parte nombre un perito y, '
                                  'si estos tampoco se ponen de acuerdo, un tercer perito. Es un '
                                  'procedimiento que casi nunca hace falta cuando la memoria y el '
                                  'presupuesto están bien hechos desde el principio, pero existe. Lo '
                                  'explicamos con detalle en <a '
                                  'href="/blog/como-reclamar-seguro-incendio/">cómo reclamar al seguro '
                                  'tras un incendio</a> y en <a '
                                  'href="/blog/plazos-seguro-incendio/">los plazos del seguro</a>.']},
                  {'h2': 'Qué pide el perito y qué le entregamos nosotros',
                   'paragraphs': ['El perito no decide si le gusta la empresa de limpieza: decide si '
                                  'el daño está documentado y si el presupuesto es razonable para ese '
                                  'daño. Por eso lo que más acelera el pago es la documentación, no la '
                                  'insistencia. Esto es lo que le pide y lo que le entregamos:'],
                   'list_items': ['<strong>Parte abierto</strong> con fecha, hora aproximada, origen '
                                  'probable y estancias afectadas.',
                                  '<strong>Fotos del estado inicial</strong>, generales y de detalle, '
                                  'por estancia, antes de que nadie mueva nada. Las hacemos en la '
                                  'primera visita.',
                                  '<strong>Presupuesto desglosado</strong> por estancias y conceptos: '
                                  'paredes y techos, suelos, carpintería, textiles, ozonización, '
                                  'escombros. Separando continente y contenido.',
                                  '<strong>Inventario</strong> de los bienes irrecuperables, con foto, '
                                  'descripción y, si existe, factura o referencia.',
                                  '<strong>Memoria final</strong> con fotos antes y después por '
                                  'estancia, metros tratados, producto y horas por fase. Tiene el '
                                  'detalle en <a href="/blog/documentacion-perito-seguros/">qué '
                                  'documentación pide el perito</a>.']},
                  {'h2': 'Errores que hacen que el seguro recorte',
                   'list_items': ['<strong>Limpiar antes de que venga el perito o de hacer '
                                  'fotos.</strong> Lo que ya no se ve no se indemniza.',
                                  '<strong>Tirar muebles, ropa o electrodomésticos sin '
                                  'fotografiarlos.</strong> Sin foto no hay partida de contenido.',
                                  '<strong>Aceptar un presupuesto por metro cuadrado sin '
                                  'desglose.</strong> El perito no puede asignarlo a continente y '
                                  'contenido y lo recorta.',
                                  '<strong>Firmar la conformidad con la primera valoración</strong> '
                                  'sin comparar con el presupuesto de limpieza. Después es mucho más '
                                  'difícil reabrir.',
                                  '<strong>Dejar pasar los siete días</strong> para dar el parte, o '
                                  'darlo sin mencionar el humo en las estancias donde no hubo fuego.',
                                  '<strong>Mezclar zonas comunes y vivienda</strong> en un solo '
                                  'presupuesto cuando son dos seguros distintos.']},
                  {'h2': 'Cómo funciona en la práctica, ciudad a ciudad',
                   'paragraphs': ['El proceso es el mismo en todas las comunidades donde trabajamos, pero el tipo de finca cambia '
                                  'lo que el perito ve. En las fincas antiguas de <a '
                                  'href="/limpieza-despues-de-incendio-madrid/">Madrid</a> y <a '
                                  'href="/limpieza-despues-de-incendio-barcelona/">Barcelona</a> la '
                                  'discusión suele estar en las molduras, la madera y los suelos '
                                  'originales: ¿se limpian o se reponen? En los corrales y casas de '
                                  'patio de <a '
                                  'href="/limpieza-despues-de-incendio-sevilla/">Sevilla</a>, en qué '
                                  'parte es comunidad y qué parte es vivienda. En las páginas de cada '
                                  'ciudad explicamos cómo lo documentamos para que el perito tenga la '
                                  'respuesta antes de preguntar.']}],
     'howto_steps': [{'name': 'Abra el parte en 24 horas',
                      'text': 'Por teléfono o por la app de la compañía. Indique estancias afectadas '
                              'por fuego y por humo, aunque sean distintas. Tiene siete días por ley, '
                              'pero cada día cuenta para el hollín.'},
                     {'name': 'No toque nada y haga fotos',
                      'text': 'Generales desde la puerta de cada estancia y de detalle de lo dañado. '
                              'No limpie, no tire, no ventile con el aire acondicionado.'},
                     {'name': 'Llame a la empresa de limpieza antes que al reformista',
                      'text': 'La visita técnica es gratuita y documenta el estado inicial. El '
                              'presupuesto desglosado es lo que el perito va a valorar.'},
                     {'name': 'Pida dos presupuestos si hay zonas comunes',
                      'text': 'Uno para su seguro (vivienda) y otro para el administrador de fincas '
                              '(escalera, patio, ascensor).'},
                     {'name': 'Entregue al perito la memoria y el inventario',
                      'text': 'Con fotos antes y después, continente y contenido separados. Guarde '
                              'copia de todo lo que envíe.'},
                     {'name': 'Compare la valoración con el presupuesto antes de firmar',
                      'text': 'Si hay diferencias, pida por escrito qué partidas recorta y por qué. '
                              'Firmar la conformidad cierra la puerta.'}],
     'faq': [('¿El seguro cubre la limpieza si el incendio fue culpa mía (una sartén, una vela)?',
              'Sí. La ley solo excluye el siniestro causado de mala fe o por culpa grave del '
              'asegurado. Un descuido doméstico es exactamente lo que el seguro de hogar está pensado '
              'para cubrir.'),
             ('Soy inquilino. ¿Quién paga?',
              'El continente lo cubre el seguro del propietario; el contenido, el suyo si tiene póliza '
              'de inquilino. Si no la tiene, su ropa y sus muebles quedan fuera salvo que el '
              'propietario los tuviera asegurados. La limpieza de paredes y techos va con el seguro '
              'del propietario.'),
             ('¿Cubre el olor a humo en habitaciones donde no hubo fuego?',
              'Sí, el humo y el hollín son consecuencia del incendio y forman parte del mismo '
              'siniestro. Menciónelo en el parte y asegúrese de que el presupuesto incluye la '
              'ozonización de esas estancias; si no aparece, el perito no la valorará.'),
             ('¿Tengo que adelantar el dinero?',
              'Depende de la compañía y de la póliza. Lo habitual es que trabajemos directamente con '
              'el perito y que usted solo asuma la franquicia si la tiene. Lo dejamos por escrito '
              'antes de empezar.'),
             ('¿Y si el seguro dice que la limpieza no está cubierta?',
              'Pida la denegación por escrito con el artículo de la póliza en que se apoya. Muchas '
              'veces es un sublímite de humo o una partida mal asignada, no una exclusión real. En qué '
              'hacer cuando el seguro no cubre la limpieza explicamos cómo reclamar.'),
             ('¿Cuánto tarda el seguro en pagar?',
              'Por ley debe abonar el importe mínimo en cuarenta días desde el parte. La valoración '
              'completa suele resolverse en pocas semanas cuando la memoria y el presupuesto están '
              'desglosados; cuando faltan fotos o inventario, se alarga meses.')],
     'related': ['seguro-no-cubre-limpieza-incendio',
                 'documentacion-perito-seguros',
                 'seguro-hogar-vs-comunidad-incendio']},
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
    {'slug': 'como-reclamar-seguro-incendio',
     'title': 'Cómo reclamar al seguro después de un incendio: plazos, documentación y peritaje',
     'meta': 'Cómo reclamar al seguro después de un incendio paso a paso: plazos de la Ley de Contrato '
             'de Seguro, expediente que convence al perito, peritaje contradictorio del artículo 38, '
             'mora y reclamación ante la DGSFP.',
     'category': 'seguros',
     'quick_answer': 'Para reclamar al seguro después de un incendio: dé el parte en siete días, '
                     'entregue en cinco la relación de bienes dañados, documente con fotos antes de '
                     'tocar nada y presente al perito memoria, presupuesto por estancias e inventario. '
                     'Si no está de acuerdo con la valoración, nombre su propio perito; si deniegan, '
                     'reclame al SAC y a la DGSFP.',
     'sections': [{'h2': 'Tres reclamaciones distintas, tres caminos',
                   'paragraphs': ['"Reclamar al seguro" son en realidad tres cosas, y conviene saber '
                                  'en cuál está antes de escribir una sola carta. La primera es la '
                                  'declaración del siniestro: dar el parte, entregar la documentación '
                                  'y conseguir que la compañía valore y pague en plazo. La segunda es '
                                  'el desacuerdo con la cantidad: la compañía reconoce el siniestro '
                                  'pero el perito valora por debajo del daño real; para eso existe el '
                                  'peritaje contradictorio del artículo 38 de la Ley de Contrato de '
                                  'Seguro. La tercera es la denegación: la compañía dice que no cubre; '
                                  'para eso están el Servicio de Atención al Cliente y la Dirección '
                                  'General de Seguros.',
                                  'La mayoría de los problemas que vemos están en la primera: '
                                  'expedientes incompletos que se eternizan. Por eso esta guía empieza '
                                  'por ahí.']},
                  {'h2': 'Los plazos que marca la ley',
                   'paragraphs': ['La Ley 50/1980 de Contrato de Seguro fija plazos para las dos '
                                  'partes. Estos son los que importan en un incendio de vivienda:'],
                   'table': [('Quién', 'Qué', 'Plazo', 'Artículo'),
                             ('Usted',
                              'Comunicar el siniestro',
                              '7 días desde que lo conoce, salvo que la póliza dé más',
                              '16'),
                             ('Usted',
                              'Relación de bienes existentes, salvados y estimación de daños',
                              '5 días desde la comunicación',
                              '38'),
                             ('Compañía',
                              'Pagar el importe mínimo de lo que pueda deber',
                              '40 días desde la declaración',
                              '18'),
                             ('Compañía',
                              'Pagar sin incurrir en mora',
                              '3 meses desde el siniestro; después, intereses de demora',
                              '20'),
                             ('Ambas',
                              'Nombrar perito si hay desacuerdo en la cantidad',
                              '8 días desde que la otra parte lo requiere; si no, acepta su dictamen',
                              '38'),
                             ('Ambas',
                              'Pagar lo fijado por los peritos si nadie impugna',
                              '5 días desde que el dictamen es firme',
                              '38'),
                             ('Usted',
                              'Impugnar judicialmente el dictamen del tercer perito',
                              '180 días (la compañía, 30)',
                              '38'),
                             ('Usted',
                              'Prescripción de la acción',
                              '2 años desde el siniestro',
                              '23')]},
                  {'h2': 'El expediente que convence al perito',
                   'paragraphs': ['El perito no valora lo que usted le cuenta: valora lo que puede '
                                  'comprobar. Cuanto más completo llega el expediente, menos visitas, '
                                  'menos preguntas y antes paga la compañía. Esto es lo que debe '
                                  'contener, en este orden:'],
                   'list_items': ['<strong>Número de siniestro</strong> y copia del parte, con las '
                                  'estancias afectadas por fuego y por humo, aunque sean distintas.',
                                  '<strong>Atestado de bomberos o policía</strong>, si lo hay, con la '
                                  'causa probable. Es la prueba de que el incendio fue accidental.',
                                  '<strong>Fotos del estado inicial</strong>, generales desde la '
                                  'puerta de cada estancia y de detalle, antes de que nadie limpiara '
                                  'nada. Las hacemos en la primera visita si usted no pudo.',
                                  '<strong>Relación de bienes</strong> dañados y salvados, con foto, '
                                  'descripción y, cuando exista, factura o referencia. Es lo que la '
                                  'ley le pide en cinco días.',
                                  '<strong>Presupuesto de limpieza desglosado</strong> por estancias y '
                                  'conceptos, separando continente (paredes, techos, suelos, '
                                  'carpintería) y contenido (textiles, mobiliario). Un precio único '
                                  'por metro cuadrado no sirve.',
                                  '<strong>Memoria técnica</strong> que explique por qué el hollín no '
                                  'se va con una limpieza doméstica y qué se recupera y qué no. Tiene '
                                  'el detalle en <a href="/blog/documentacion-perito-seguros/">qué '
                                  'documentación pide el perito</a>.',
                                  '<strong>Memoria final</strong> con fotos antes y después por '
                                  'estancia, metros tratados, producto y horas por fase, entregada '
                                  'antes de la última visita del perito.']},
                  {'h2': 'Si no está de acuerdo con la cantidad: el peritaje contradictorio',
                   'paragraphs': ['Cuando la compañía acepta el siniestro pero su perito valora por '
                                  'debajo del presupuesto, no firme la conformidad. El artículo 38 le '
                                  'da un procedimiento propio, sin abogados ni juzgado: usted nombra '
                                  'un perito, la compañía el suyo, y los dos intentan ponerse de '
                                  'acuerdo. Si lo consiguen, firman un acta conjunta con la valoración '
                                  'y la compañía paga en cinco días. Si no, nombran un tercer perito '
                                  'de común acuerdo o, si tampoco se entienden, lo designa el juzgado; '
                                  'su dictamen vincula a las dos partes salvo que alguien lo impugne '
                                  'en plazo.',
                                  'Cada parte paga a su perito y el tercero se paga a medias. Compensa '
                                  'cuando la diferencia es de miles de euros, que es lo habitual '
                                  'cuando el perito de la compañía ha valorado una limpieza doméstica '
                                  'donde hacía falta una descontaminación. Un detalle importante: si '
                                  'la compañía le requiere por escrito para que nombre perito y usted '
                                  'deja pasar ocho días, se entiende que acepta su valoración. Anote '
                                  'la fecha de cualquier carta que reciba.']},
                  {'h2': 'Si la compañía tarda o no paga: artículos 18 y 20',
                   'paragraphs': ['Aunque la valoración completa tarde, la compañía debe pagar en '
                                  'cuarenta días el importe mínimo de lo que pueda deber. Es un '
                                  'adelanto, y la ley no lo condiciona a que el peritaje haya '
                                  'terminado. Pídalo por escrito citando el artículo 18 si pasan los '
                                  'cuarenta días sin noticias.',
                                  'Si pasan tres meses desde el siniestro sin pagar y sin causa '
                                  'justificada, la compañía incurre en mora y debe intereses: el '
                                  'interés legal del dinero aumentado en un cincuenta por ciento y, a '
                                  'partir de los dos años, no menos del veinte por ciento anual. Los '
                                  'jueces los imponen de oficio. Mencionarlo por escrito suele '
                                  'acelerar las cosas más que cualquier llamada. Lo detallamos en <a '
                                  'href="/blog/plazos-seguro-incendio/">los plazos del seguro tras un '
                                  'incendio</a>.']},
                  {'h2': 'Si deniegan la cobertura: SAC y Dirección General de Seguros',
                   'paragraphs': ['Una denegación se reclama por escrito al Servicio de Atención al '
                                  'Cliente o al Defensor del Asegurado de la compañía, citando la '
                                  'cláusula que considera mal aplicada y la cantidad que reclama. Si '
                                  'no contestan en plazo o mantienen el no, el siguiente escalón es el '
                                  'Servicio de Reclamaciones de la Dirección General de Seguros y '
                                  'Fondos de Pensiones, que es el supervisor público de los seguros '
                                  '(no el Banco de España, que supervisa bancos). Su informe no obliga '
                                  'a pagar, pero pesa. El paso a paso completo está en <a '
                                  'href="/blog/seguro-no-cubre-limpieza-incendio/">qué hacer si el '
                                  'seguro no cubre la limpieza</a>.']},
                  {'h2': 'Errores que debilitan la reclamación',
                   'list_items': ['<strong>Firmar la conformidad del perito</strong> para cobrar algo '
                                  'rápido. Cierra la puerta al artículo 38.',
                                  '<strong>Reclamar por teléfono.</strong> Solo cuenta lo escrito, con '
                                  'fecha y acuse de recibo.',
                                  '<strong>No entregar la relación de bienes en cinco días.</strong> '
                                  'La ley lo pide y su ausencia se usa después para recortar el '
                                  'contenido.',
                                  '<strong>Limpiar o tirar antes de fotografiar.</strong> Lo que ya no '
                                  'se ve no se indemniza.',
                                  '<strong>Un presupuesto por metro cuadrado sin desglose.</strong> El '
                                  'perito no puede asignarlo a continente y contenido.',
                                  '<strong>Mezclar vivienda y zonas comunes.</strong> Son dos seguros; '
                                  'la escalera la reclama la comunidad contra el suyo.',
                                  '<strong>Dejar correr los plazos</strong> de ocho días para nombrar '
                                  'perito y de dos años de prescripción.']},
                  {'h2': 'Cómo lo hacemos nosotros',
                   'paragraphs': ['No somos peritos ni abogados, y la reclamación es suya. Lo que '
                                  'ponemos de nuestra parte es el expediente: fotos del estado inicial '
                                  'en la primera visita, relación de bienes dañados, presupuesto por '
                                  'estancias con continente y contenido separados, memoria técnica y '
                                  'memoria final, en el formato que los peritos aceptan. Y si la '
                                  'valoración se queda corta, le decimos por escrito qué partida '
                                  'consideramos mal valorada y por qué, para que su perito tenga el '
                                  'argumento hecho. En las páginas de <a '
                                  'href="/limpieza-despues-de-incendio-barcelona/">Barcelona</a>, <a '
                                  'href="/limpieza-despues-de-incendio-malaga/">Málaga</a> y <a '
                                  'href="/limpieza-despues-de-incendio-murcia/">Murcia</a> explicamos '
                                  'cómo cambia la documentación según el tipo de finca.']}],
     'howto_steps': [{'name': 'Dé el parte en las primeras 24 horas',
                      'text': 'Por teléfono o app, con estancias afectadas por fuego y por humo. Anote '
                              'el número de siniestro. La ley da siete días; cada hora cuenta para el '
                              'hollín.'},
                     {'name': 'Fotografíe antes de tocar nada',
                      'text': 'Generales desde la puerta de cada estancia y de detalle de cada daño, '
                              'con fecha. Pida el atestado de bomberos o policía si lo hay.'},
                     {'name': 'Entregue la relación de bienes en cinco días',
                      'text': 'Dañados y salvados, con foto y referencia. Es el artículo 38 y es lo '
                              'que después sostiene la partida de contenido.'},
                     {'name': 'Pida la visita técnica de limpieza',
                      'text': 'Gratuita. De ella salen el presupuesto por estancias, la memoria '
                              'técnica y las fotos que faltaban.'},
                     {'name': 'Presente el expediente al perito y guarde copia',
                      'text': 'Parte, atestado, fotos, relación de bienes, presupuesto y memoria, por '
                              'correo electrónico para que quede fecha.'},
                     {'name': 'Compare la valoración con el presupuesto antes de firmar',
                      'text': 'Si hay diferencia, pida por escrito qué partidas recortan y por qué. No '
                              'firme la conformidad.'},
                     {'name': 'Si no hay acuerdo, nombre su perito; si deniegan, SAC y DGSFP',
                      'text': 'Artículo 38 para la cantidad; reclamación escrita y después Dirección '
                              'General de Seguros para una denegación. Dos años de prescripción.'}],
     'faq': [('¿Qué plazo tiene el seguro para pagar?',
              'Cuarenta días desde la declaración para el importe mínimo de lo que pueda deber '
              '(artículo 18). Si pasan tres meses sin pagar sin causa justificada, incurre en mora y '
              'debe intereses (artículo 20). La valoración completa suele cerrarse en semanas cuando '
              'el expediente está completo.'),
             ('¿Y si no estoy conforme con el peritaje?',
              'No firme la conformidad y nombre su propio perito (artículo 38). Si los dos peritos no '
              'se ponen de acuerdo, un tercero decide y su dictamen vincula a las dos partes. Cada uno '
              'paga a su perito y el tercero se paga a medias.'),
             ('¿Tengo que entregar un inventario? ¿En qué plazo?',
              'Sí. La ley pide la relación de bienes existentes, salvados y la estimación de daños en '
              'cinco días desde la comunicación del siniestro. Con foto y referencia de cada cosa. '
              'Nosotros la preparamos en la primera visita.'),
             ('¿Puedo reclamar si ya he limpiado?',
              'Sí, pero con menos pruebas. Lo que no está fotografiado el perito no lo puede valorar. '
              'Reúna lo que tenga: fotos del móvil, facturas, testigos, el atestado. Y no limpie nada '
              'más hasta documentarlo.'),
             ('¿La reclamación la hago yo o la comunidad?',
              'Cada uno la suya. Su vivienda la reclama usted contra su póliza de hogar; la escalera, '
              'el patio y el ascensor los reclama la comunidad de propietarios contra la suya, a '
              'través del administrador. Por eso entregamos dos presupuestos.'),
             ('¿Necesito abogado?',
              'Para el parte, el expediente y el peritaje contradictorio, no. Para la reclamación al '
              'SAC y a la DGSFP, tampoco. Solo si llega a juicio y el importe supera los dos mil euros '
              'hacen falta abogado y procurador.')],
     'related': ['seguro-cubre-limpieza-incendio',
                 'documentacion-perito-seguros',
                 'plazos-seguro-incendio',
                 'seguro-no-cubre-limpieza-incendio']},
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
    {'slug': 'seguro-no-cubre-limpieza-incendio',
     'title': 'Qué hacer si el seguro no cubre la limpieza tras incendio: motivos, reclamación y plan '
              'B',
     'meta': 'El seguro no cubre la limpieza tras incendio: por qué deniegan, cómo reclamar al SAC, al '
             'Defensor del Asegurado y a la DGSFP, qué plazos hay y cómo limpiar por fases mientras '
             'tanto.',
     'category': 'seguros',
     'quick_answer': 'Si el seguro no cubre la limpieza tras incendio, pida la denegación por escrito '
                     'con la cláusula exacta, reclame al Servicio de Atención al Cliente de la '
                     'compañía y, si no responde o mantiene la negativa, a la Dirección General de '
                     'Seguros. Mientras tanto, limpie por fases: primero lo que impide vivir en casa.',
     'sections': [{'h2': 'Primero: ¿es una denegación o un recorte?',
                   'paragraphs': ['La mayoría de los "no cubre" que vemos no son denegaciones '
                                  'completas. Son recortes de una partida (la ozonización, los '
                                  'textiles, la escalera), un sublímite de humo que se queda corto o '
                                  'una valoración del perito por debajo del presupuesto. Cada caso se '
                                  'pelea distinto, así que lo primero es saber exactamente qué le han '
                                  'dicho y por qué.',
                                  'Pida la respuesta por escrito, con el artículo de la póliza en que '
                                  'se apoya y la cantidad que sí reconocen. Sin ese papel no hay '
                                  'reclamación posible, y muchas compañías cambian de postura solo con '
                                  'tener que ponerlo negro sobre blanco.']},
                  {'h2': 'Por qué deniegan o recortan la limpieza',
                   'paragraphs': ['Estos son los motivos que más se repiten y lo que hay detrás de '
                                  'cada uno:'],
                   'table': [('Motivo que dan', 'Qué suele haber detrás', 'Se puede discutir'),
                             ('"La limpieza no es un daño cubierto"',
                              'Confunden limpieza doméstica con descontaminación. El hollín y el humo '
                              'son daños del incendio y el desescombro suele tener partida propia',
                              'Sí, casi siempre'),
                             ('Sublímite de humo y hollín',
                              'La póliza cubre el humo con un tope bajo o solo si es "accidental y '
                              'repentino"',
                              'Depende del condicionado; un incendio es siempre repentino'),
                             ('"Negligencia del asegurado"',
                              'Sartén olvidada, vela, estufa. La ley solo excluye el dolo y la culpa '
                              'grave; el descuido doméstico está cubierto',
                              'Sí'),
                             ('Causa excluida',
                              'Instalación eléctrica no homologada, obras sin licencia, uso '
                              'profesional de la vivienda sin declarar',
                              'A veces; depende de lo que diga la póliza y de lo que pruebe el perito'),
                             ('Retraso en dar el parte',
                              'Más de siete días desde el siniestro (art. 16 de la Ley de Contrato de '
                              'Seguro)',
                              'Sí, si el retraso no causó perjuicio a la aseguradora'),
                             ('Vivienda desocupada',
                              'Segunda residencia vacía más días seguidos de los que permite la póliza',
                              'Difícil si el plazo está en el condicionado'),
                             ('Infraseguro',
                              'Capitales asegurados muy por debajo del valor real; aplican la regla '
                              'proporcional',
                              'No, pero se puede discutir el valor real'),
                             ('Valoración por debajo del presupuesto',
                              'El perito no ha visto partidas, o el presupuesto no estaba desglosado',
                              'Sí, con memoria y presupuesto por estancias')]},
                  {'h2': 'Cómo reclamar, en orden',
                   'paragraphs': ['El camino tiene tres escalones y no se puede saltar ninguno. Hay '
                                  'que guardar justificante de cada paso, porque el siguiente escalón '
                                  'pide prueba del anterior.',
                                  '<strong>1. Servicio de Atención al Cliente o Defensor del Asegurado '
                                  'de la compañía.</strong> Reclamación por escrito con sus datos, '
                                  'número de póliza y de siniestro, los hechos, la cláusula que '
                                  'considera mal aplicada, la documentación que aporta y la cantidad '
                                  'que reclama. Pida acuse de recibo. La compañía tiene un plazo legal '
                                  'para contestar: un mes según la normativa más reciente, dos meses '
                                  'en los reglamentos más antiguos; compruebe cuál figura en su '
                                  'póliza.',
                                  '<strong>2. Servicio de Reclamaciones de la Dirección General de '
                                  'Seguros y Fondos de Pensiones (DGSFP).</strong> Si la compañía no '
                                  'contesta en plazo o mantiene la negativa, puede acudir a la DGSFP, '
                                  'que es el supervisor público de los seguros en España. No es el '
                                  'Banco de España, que supervisa bancos. Su informe no obliga a la '
                                  'aseguradora a pagar, pero tiene peso: muchas compañías rectifican '
                                  'antes de que llegue, y si llega a juicio el informe cuenta como '
                                  'prueba.',
                                  '<strong>3. Vía judicial.</strong> Si todo lo anterior falla, queda '
                                  'la demanda. La acción por un siniestro de daños prescribe a los dos '
                                  'años (art. 23 de la Ley de Contrato de Seguro), así que el reloj '
                                  'corre desde el día del incendio, no desde la última carta. Para '
                                  'importes de hasta 2.000 euros no hace falta abogado ni procurador; '
                                  'por encima, sí, y conviene valorar si compensa.',
                                  'Si el problema no es la cobertura sino la cantidad, hay un atajo: '
                                  'el artículo 38 de la misma ley permite nombrar un perito propio y, '
                                  'si no hay acuerdo con el de la compañía, un tercer perito cuyo '
                                  'dictamen vincula a las dos partes. Lo explicamos en <a '
                                  'href="/blog/como-reclamar-seguro-incendio/">cómo reclamar al seguro '
                                  'tras un incendio</a> y en <a '
                                  'href="/blog/plazos-seguro-incendio/">los plazos del seguro</a>.']},
                  {'h2': 'Qué documentación convierte un "no" en un "sí"',
                   'paragraphs': ['En nuestra experiencia, la mayoría de las denegaciones iniciales se '
                                  'revierten con papel, no con llamadas. Lo que más pesa:'],
                   'list_items': ['<strong>Fotos del estado inicial</strong> por estancia, antes de '
                                  'que nadie limpiara nada. Si ya no las tiene, las nuestras de la '
                                  'primera visita valen.',
                                  '<strong>Presupuesto desglosado</strong> por estancias y conceptos, '
                                  'separando continente y contenido, con la ozonización y los textiles '
                                  'como partidas propias.',
                                  '<strong>Memoria técnica</strong> que explique por qué el hollín no '
                                  'se va con una limpieza doméstica: naturaleza ácida, porosidad del '
                                  'yeso, olor en conductos y textiles. Es lo que diferencia un daño de '
                                  'una suciedad.',
                                  '<strong>Atestado de bomberos o policía</strong>, si lo hay, con la '
                                  'causa probable. Desmonta la mayoría de las acusaciones de '
                                  'negligencia.',
                                  '<strong>Inventario</strong> de lo irrecuperable, con foto y '
                                  'referencia.',
                                  '<strong>El condicionado completo de la póliza</strong>, no solo las '
                                  'condiciones particulares. Los sublímites y exclusiones están en el '
                                  'general.']},
                  {'h2': 'Mientras tanto: limpiar por fases',
                   'paragraphs': ['Una reclamación tarda semanas o meses, y el hollín no espera: '
                                  'pasadas 72 horas empieza a fijarse en el yeso y en los textiles, y '
                                  'lo que hoy se limpia en un mes hay que reponerlo. Por eso, en '
                                  'cuanto hay una denegación, planteamos la limpieza en etapas para '
                                  'que el coste inmediato sea el mínimo y nada se pierda por esperar.'],
                   'table': [('Fase', 'Qué incluye', 'Por qué va primero'),
                             ('1. Habitable',
                              'Cocina, baño y un dormitorio: hollín, desengrasado y ozonización de '
                              'esas estancias; cuadro eléctrico y mecanismos si el fuego fue eléctrico',
                              'Permite volver a dormir y cocinar en casa; evita el gasto de '
                              'alojamiento'),
                             ('2. Frenar el daño',
                              'Limpieza en seco de paredes y techos del resto de estancias, retirada '
                              'de textiles para tratamiento, conductos y extractor',
                              'Lo que no se trate ahora se fija y pasa de limpieza a reposición'),
                             ('3. Estético y reposición',
                              'Repaso final, pintura por parte de un tercero, muebles y textiles '
                              'irrecuperables',
                              'Puede esperar a la resolución de la reclamación o al pago')]},
                  {'h2': 'Errores que cierran la puerta a la reclamación',
                   'list_items': ['<strong>Firmar la conformidad con la valoración</strong> para '
                                  'cobrar algo rápido. Después es casi imposible reabrir.',
                                  '<strong>Reclamar por teléfono.</strong> Solo cuenta lo escrito y '
                                  'con acuse de recibo.',
                                  '<strong>Saltarse el SAC</strong> y escribir directamente a la '
                                  'DGSFP: la devuelven sin tramitar.',
                                  '<strong>Limpiar o tirar cosas</strong> antes de documentar. Sin '
                                  'fotos no hay partida.',
                                  '<strong>Dejar pasar los dos años</strong> de prescripción mientras '
                                  'se cruzan cartas.',
                                  '<strong>Aceptar un "no" verbal</strong> sin pedir la cláusula. '
                                  'Muchas veces no existe tal exclusión.']},
                  {'h2': 'Qué hacemos nosotros cuando el seguro dice que no',
                   'paragraphs': ['No somos abogados ni mediadores, y no podemos obligar a nadie a '
                                  'pagar. Lo que sí hacemos: le entregamos la memoria técnica y el '
                                  'presupuesto en el formato que la DGSFP y los peritos entienden, le '
                                  'decimos por escrito qué partida consideramos mal recortada y por '
                                  'qué, y planificamos la limpieza por fases para que el daño no '
                                  'crezca mientras reclama. En las páginas de <a '
                                  'href="/limpieza-despues-de-incendio-madrid/">Madrid</a>, <a '
                                  'href="/limpieza-despues-de-incendio-valencia/">Valencia</a> y <a '
                                  'href="/limpieza-despues-de-incendio-zaragoza/">Zaragoza</a> '
                                  'explicamos cómo lo documentamos según el tipo de finca. Y si la '
                                  'denegación nos parece sólida, también se lo decimos: hay casos que '
                                  'no compensa pelear.']}],
     'howto_steps': [{'name': 'Pida la denegación por escrito',
                      'text': 'Con la cláusula exacta y la cantidad que sí reconocen. Sin ese '
                              'documento no hay reclamación.'},
                     {'name': 'Reúna la documentación',
                      'text': 'Fotos iniciales, presupuesto desglosado, memoria técnica, atestado si '
                              'lo hay, inventario y el condicionado general de la póliza.'},
                     {'name': 'Reclame al SAC o al Defensor del Asegurado',
                      'text': 'Por escrito, con acuse de recibo, citando la cláusula que cree mal '
                              'aplicada y la cantidad que reclama. Guarde el justificante.'},
                     {'name': 'Empiece la fase 1 de limpieza',
                      'text': 'Cocina, baño y un dormitorio. No espere la respuesta para esto: cada '
                              'día que pasa hay más superficie que ya no se recupera.'},
                     {'name': 'Si no contestan en plazo o mantienen el no, acuda a la DGSFP',
                      'text': 'Con copia de la reclamación al SAC y de su respuesta. Su informe no '
                              'obliga, pero pesa.'},
                     {'name': 'Si es solo cuestión de cantidad, perito propio',
                      'text': 'Artículo 38 de la Ley de Contrato de Seguro: su perito, el de la '
                              'compañía y, si no hay acuerdo, un tercero cuyo dictamen vincula.'}],
     'faq': [('¿Merece la pena pelear una denegación?',
              'Casi siempre, al menos hasta el SAC. Una memoria técnica bien hecha revierte muchas '
              'negativas iniciales, sobre todo las que confunden limpieza doméstica con '
              'descontaminación. Si la exclusión es clara y está en el condicionado, le diremos que no '
              'compensa.'),
             ('¿Cuánto tarda una reclamación?',
              'El SAC de la compañía tiene un plazo legal para contestar, de uno a dos meses según la '
              'normativa que aplique a su póliza. La DGSFP suele tardar varios meses más. La vía '
              'judicial, más de un año. Por eso la limpieza no puede esperar a la reclamación.'),
             ('¿Puedo reclamar directamente a la Dirección General de Seguros?',
              'No. Exige prueba de haber reclamado antes al SAC o al Defensor del Asegurado de la '
              'compañía y de que no han contestado en plazo o han dicho que no. Si se salta ese paso, '
              'la devuelven.'),
             ('El seguro dice que fue negligencia porque dejé la sartén al fuego. ¿Tienen razón?',
              'Normalmente no. La Ley de Contrato de Seguro solo excluye el siniestro causado con dolo '
              'o culpa grave. Un descuido doméstico es exactamente lo que cubre un seguro de hogar. '
              'Pida la cláusula y el fundamento por escrito.'),
             ('¿Quién paga la limpieza mientras reclamo?',
              'Usted, al menos la fase 1. Si después el seguro paga, recupera lo adelantado. Por eso '
              'planteamos la limpieza por fases: el gasto inmediato es el mínimo para poder vivir en '
              'casa y para que el daño no crezca.'),
             ('¿Y si lo que no cubre es la escalera o el patio?',
              'Eso no es su seguro, es el de la comunidad de propietarios. Hable con el administrador '
              'de fincas: la reclamación la presenta la comunidad contra su propia póliza, con el '
              'presupuesto separado que le entregamos.')],
     'related': ['seguro-cubre-limpieza-incendio',
                 'como-reclamar-seguro-incendio',
                 'plazos-seguro-incendio']},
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

# Fechas reales por post (ISO). `published` = cuándo se publicó; `updated` =
# última revisión de contenido. Al ampliar o corregir un post, poner aquí su
# `updated` con la fecha del día. Los 21 posts iniciales salieron el
# 2026-05-23 (commit "6 posts long-tail"); el de Móstoles el 2026-10-01.
POST_DATES = {
    "como-reclamar-seguro-incendio": ("2026-05-23", "2026-12-17"),
    "que-hacer-despues-de-un-incendio": ("2026-05-23", "2026-12-10"),
    "seguro-no-cubre-limpieza-incendio": ("2026-05-23", "2026-12-03"),
    "limpieza-despues-incendio-portal-comunidad-paiporta": ("2026-12-03", "2026-12-03"),
    "limpieza-despues-incendio-vigas-madera-murcia": ("2026-12-01", "2026-12-01"),
    "seguro-cubre-limpieza-incendio": ("2026-05-23", "2026-11-26"),
    "cuanto-cuesta-limpieza-tras-incendio": ("2026-05-23", "2026-11-19"),
    "limpieza-despues-incendio-suelo-porcelanico-mostoles": ("2026-10-01", "2026-10-01"),
}
_DEFAULT_DATES = ("2026-05-23", "2026-05-23")
for _p in POSTS:
    _pub, _upd = POST_DATES.get(_p["slug"], _DEFAULT_DATES)
    _p.setdefault("published", _pub)
    _p.setdefault("updated", _upd)
