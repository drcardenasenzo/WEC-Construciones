"""Situaciones y decisiones concretas para cada guía. Los ejemplos son hipotéticos."""

DECISIONS = {
    # Problemas
    'pozo-ciego-desmoronado': (
        'El derrumbe cortó el único paso de la casa',
        'Al pedir ayuda, indicá la dirección, la esquina más cercana y cuántas personas quedaron aisladas. Si es una casa al fondo, explicá qué parte del pasillo cedió. Nadie debería cruzar la zona para guiar a los equipos de emergencia. La consulta por la obra puede esperar.',
    ),
    'pozo-ciego-se-llena-rapido': (
        '¿Se llena más seguido o el camión retira menos en cada viaje?',
        'Mirá los comprobantes del atmosférico. Si antes pedías un camión grande y ahora el prestador manda uno más chico, la cantidad de viajes puede confundir. Preguntá cuánto retiró en cada visita y si pudo completar el trabajo. Compará los volúmenes de dos meses con un uso parecido de la casa antes de decidir si te conviene hacer otra obra.',
    ),
    'pozo-se-llena-despues-del-desagote': (
        '¿Qué parte de la instalación desagotaron?',
        'Si el baño volvió a fallar esa tarde, preguntá al prestador desde qué punto retiró el líquido. Puede haber más de una cámara y hasta dos pozos en un lote donde se construyó una segunda vivienda. Pedile que señale en un croquis dónde trabajó y después marcá qué baño sigue con problemas. Podés hacerlo sin abrir ninguna tapa.',
    ),
    'pozo-ciego-no-absorbe': (
        '¿Qué tendría que demostrar una propuesta de recuperación?',
        'Antes de pagar por “recuperar la absorción”, pedí que te expliquen cómo van a comprobar el resultado cuando la casa vuelva a su uso habitual. Si antes el baño funcionaba dos días después de cada desagote, verlo funcionar la tarde del trabajo te dice muy poco. Acordá cuándo revisarán la evolución y qué incluye la propuesta si vuelve el mismo problema.',
    ),
    'pozo-ciego-rebalsa-cuando-llueve': (
        '¿Qué pasa si también se inunda la cuadra?',
        'Separá en tu relato lo que pasó en la calle y lo que pasó dentro del lote. Por ejemplo, “el baño empezó a devolver agua antes de que se inundara la vereda” o “el agua entró desde la calle y después rebalsó el patio”. Si más vecinos tuvieron el problema, comentá si comparten desagües o si cada casa tiene su propio sistema. Son pistas distintas para organizar la visita.',
    ),
    'olor-pozo-ciego-patio': (
        '¿Conviene pedir una visita si el olor va y viene?',
        'Si ya sabés en qué horario suele sentirse, contalo al coordinar la revisión. En un PH de Capital Federal, por ejemplo, puede coincidir con el uso del lavadero compartido aun cuando tu unidad esté vacía. Preguntales a los demás ocupantes si lo notaron dentro de sus casas o solo en el patio. Esa diferencia ayuda a decidir a qué ambientes hará falta acceder el día de la visita.',
    ),
    'vuelve-agua-inodoro-pozo-ciego': (
        'Vivo en un PH, ¿a quién le aviso primero?',
        'Avisá a quienes comparten el desagüe y a la administración, si la hay. Si el agua vuelve en planta baja mientras en tu casa nadie usa el baño, incluí ese dato. En un PH conectado a la red cloacal de CABA también conviene averiguar si hubo inconvenientes en la cuadra. Puede que el pozo que recordás en el patio haya quedado en desuso hace años.',
    ),
    'piso-hundido-cerca-pozo': (
        '¿Cómo explico el problema si ya cambiaron las baldosas una vez?',
        'Buscá las fotos de la reparación anterior y compará la ubicación usando como referencia una puerta o la esquina de una pared. ¿Volvió a bajar la parte reparada o apareció un hundimiento al lado? Si conservás el presupuesto anterior, fijate si describía trabajos debajo del piso. Podés compartir esos antecedentes sin acercarte para hacer mediciones nuevas.',
    ),
    'tapa-pozo-ciego-rota': (
        'La tapa se mueve o hace ruido, ¿se puede volver a apoyar?',
        'Una tapa que se desplaza puede tener un marco deformado o haber perdido parte del asiento. Aunque se vea entera, el apoyo podría fallar al recibir peso. Quien revise el cierre tendrá que distinguir si corresponde cambiar la pieza, rehacer el asiento o reconstruir la cubierta. Evitá probarla con el pie.',
    ),
    'pozo-ciego-o-caneria-tapada': (
        '¿Y si el problema está después de la cañería?',
        'Si el caño está libre y el agua no encuentra salida, la revisión continúa por la cámara séptica y el pozo. Una [cámara que rebalsa](camara-septica-llena) puede tener la salida obstruida aunque todavía quede lugar en el pozo. En cambio, si la cámara descarga bien y el suelo está saturado, hay que evaluar la infiltración.',
    ),
    # Precios y obra
    'cuanto-cuesta-pozo-ciego': (
        'Traslado y forma de pago en Buenos Aires',
        'Decinos en qué localidad está la obra para confirmar si corresponde un adicional por traslado. Si la casa queda en Paso del Rey, por ejemplo, indicá también el partido de Moreno. En Capital Federal alcanza con el barrio para iniciar la consulta. WEC cobra la mano de obra en efectivo, la mitad al empezar y la otra mitad al terminar.',
    ),
    'comparar-presupuestos-pozo-ciego': (
        '¿Qué pasa si ambos presupuestos dicen “conexión incluida”?',
        'Pedí que cada instalador marque en el plano dónde empieza y termina su trabajo. Una oferta puede incluir desde el baño hasta el pozo y otra, solo desde la cámara al pozo. Si falta el tramo que atraviesa la cocina, preguntá cuánto costaría agregarlo con la reposición del piso incluida.',
    ),
    'cuanto-tarda-hacer-pozo-ciego': (
        '¿Desde cuándo se cuentan los días hábiles?',
        'El plazo de ejecución empieza con la obra. El relevamiento previo, la coordinación de una fecha y la entrega de materiales pueden llevar tiempo adicional. Si se empieza un jueves y se trabaja de lunes a viernes sin feriados, el quinto día hábil cae el miércoles siguiente. Confirmá por separado cuándo se habilita el paso de vehículos.',
    ),
    'materiales-pozo-ciego': (
        '¿Cómo sé si el corralón me cotizó la cantidad correcta?',
        'Compará las unidades de cada renglón. Si la lista de obra indica metros de caño y el corralón cotiza por tramo entero, pedí que aclare cuánto mide cada tramo y cuántos entrega. Preguntá también si los accesorios vienen incluidos o se venden por separado. Una foto del pedido completo permite revisar esas diferencias con WEC antes de pagar el flete.',
    ),
    'retiro-tierra-pozo-ciego': (
        '¿Dónde puede quedar el contenedor?',
        'En Capital Federal y en los partidos del conurbano pueden cambiar las condiciones para dejar un volquete en la calle. Consultá al proveedor por las reglas que rigen en tu dirección, el tiempo de permanencia y los materiales que acepta. Si la cuadra tiene poco espacio para maniobrar, conviene resolverlo antes de la [fecha de inicio](cuanto-tarda-hacer-pozo-ciego).',
    ),
    'pozo-ciego-sin-acceso-maquina': (
        '¿Vale la pena ofrecer la entrada por el lote de al lado?',
        'Si existe esa posibilidad, contala como una alternativa a confirmar. En una casa de pasillo, poder entrar por un portón lateral puede cambiar el recorrido de la tierra y los materiales. Pedí que se compare el costo de usar tu acceso con el de preparar y devolver en condiciones el otro paso. Antes de contar con esa entrada, acordá el permiso y los horarios con tu vecino.',
    ),
    'profundidad-pozo-ciego': (
        '¿Qué medida cargo para calcular el precio?',
        'Si tu presupuesto dice “Ø 1,20 m y 4 m de profundidad”, cargá 4 en profundidad y 1,20 en diámetro. El símbolo Ø identifica el ancho del círculo de lado a lado, pasando por su centro. Cuando dejás el diámetro vacío, la calculadora usa una referencia de WEC. Si falta la profundidad, podés pedir una evaluación sin elegir una medida al azar.',
    ),
    'ubicacion-pozo-ciego-terreno': (
        '¿Conviene más el frente o el fondo de la casa?',
        'Pedí que dibujen los dos recorridos posibles. Al frente tal vez haya que atravesar la entrada de autos. Al fondo quizás haya más metros de cañería, pero todo el trayecto sea por jardín. Si ambos lugares resultan aptos después de la evaluación, compará los metros por tipo de superficie, el costo de reponer pisos y cómo se llegará a cada punto cuando haga falta mantenimiento.',
    ),
    'reparar-o-hacer-pozo-nuevo': (
        'Si empiezo por la reparación, ¿qué gasto podría repetir?',
        'Imaginá que la reparación exige levantar el piso del patio y que por ahí también pasaría la conexión de un pozo nuevo. Consultá qué parte del trabajo se podría aprovechar en un reemplazo y qué habría que pagar dos veces. Si todavía hay dudas sobre el estado del pozo, pedí que el presupuesto distinga la revisión inicial de las tareas que vas a decidir después.',
    ),
    'casa-sin-cloacas': (
        'Me dijeron que la red llega pronto, ¿cómo planifico la obra?',
        'Pedí al prestador una respuesta para tu domicilio y contrastala con la fecha en que pensás ocupar la casa. Si estás en el área de AySA y vas a construir o ampliar, podés consultar la factibilidad técnica. Mientras se confirma, preguntale a quien proyecta la vivienda qué partes del recorrido sanitario se podrían aprovechar si más adelante hubiera que conectar la casa a la red.',
    ),
    # Cámaras sépticas
    'camara-septica-y-pozo-diferencias': (
        'Si ya tengo cámara séptica, ¿la sumo al presupuesto del pozo nuevo?',
        'Pedí dos presupuestos. El primero puede contemplar la conexión del pozo nuevo a la cámara actual si está en condiciones. En el segundo, incluí el reemplazo de la cámara. Compará también el recorrido de los caños. Si la cámara nueva se ubica en otro lugar, pueden cambiar los metros de conexión y el piso que habría que levantar.',
    ),
    'camara-inspeccion-camara-septica': (
        'Me cotizaron una cámara cloacal para conectar a la red',
        'Si la casa va a conectarse a la red, consultá qué punto de inspección prevé el prestador para la instalación interna. Puede que el presupuesto incluya ese acceso y falte indicar qué pasará con la [instalación sanitaria anterior](llego-cloaca-que-hacer-pozo). El esquema de la conexión debería mostrar dónde termina cada ramal.',
    ),
    # Sistemas sanitarios
    'pozo-ciego-pozo-absorbente-pozo-negro': (
        'Ya tengo un pozo cloacal y se llena seguido',
        'Si el depósito es estanco, los retiros periódicos son parte de su funcionamiento. Si se esperaba que el terreno absorbiera el líquido y ahora el [pozo se llena cada vez más rápido](pozo-ciego-se-llena-rapido), contanos desde cuándo cambió la frecuencia y si coincidió con lluvias o una reforma. Si conservás los remitos del camión, los volúmenes retirados ayudan a evaluar el caso.',
    ),
    'terreno-no-absorbe-efluentes': (
        '¿Sirve el estudio de suelo que encargué para construir la casa?',
        'Revisá qué pregunta tenía que responder ese informe. Si lo encargaste para calcular las bases de la casa, fijate si además incluye datos de infiltración en el lugar previsto para el sistema sanitario. Enviá el informe completo con el plano que ubica los puntos estudiados. Quien evalúe la disposición del efluente podrá indicarte qué información sirve y qué falta averiguar antes de cotizar.',
    ),
    'napa-alta-pozo-biodigestor': (
        '¿Desde dónde midieron la profundidad del agua?',
        'Si te pasaron una medida al hacer una pileta o construir la casa, averiguá dónde se tomó. Tal vez después de esa obra rellenaron el lote o quizás midieron en la parte más baja del fondo. Adjuntá la fecha y una referencia del lugar. Si recibiste dos informes con valores distintos, mandá ambos en vez de elegir el que parece más favorable.',
    ),
    # Biodigestores
    'precio-instalacion-biodigestor': (
        '¿La cámara de barros viene incluida?',
        'En el manual del biodigestor autolimpiable de Rotoplas, la cámara que recibe los barros de la extracción figura como un componente aparte. Si es el modelo que estás cotizando, preguntá si el vendedor la suma al pedido o si el instalador prevé construirla. Conviene saber qué incluye cada oferta antes de comparar el total.',
    ),
    'reemplazar-pozo-por-biodigestor': (
        '¿Puedo hacer el cambio en dos etapas?',
        'Si querés repartir el gasto, pedí que te indiquen qué sistema quedaría funcionando al final de cada etapa. Por ejemplo, puede interesarte saber si se puede preparar el nuevo sector del lote mientras la vivienda conserva el servicio actual. Acordá qué trabajos tienen que hacerse juntos el día del cambio y qué condiciones se deben cumplir para dejar fuera de uso el pozo anterior.',
    ),
    'biodigestor-o-camara-septica': (
        'La obra es en un patio chico, ¿cuál ocupa menos lugar?',
        'Dibujá en el mismo plano el espacio que requeriría cada instalación completa. En la opción con biodigestor incluí los accesorios del modelo y, si corresponde, la cámara de barros. En ambas, marcá el destino del líquido tratado y el espacio que tiene que quedar accesible. Después superponé el patio que imaginás usar. Ahí vas a ver si alguna alternativa interfiere con la galería, el lavadero o la parrilla.',
    ),
    'capacidad-biodigestor-vivienda': (
        'Por qué el volumen del tanque no es el consumo diario',
        'Los litros del nombre comercial describen un volumen. El uso diario depende de las duchas, los lavados y los inodoros conectados. El tanque mantiene líquido durante el funcionamiento y lo desplaza hacia la salida con cada aporte. Dividir los litros de la etiqueta por la cantidad de habitantes no permite dimensionarlo.',
    ),
    'como-funciona-biodigestor-domiciliario': (
        '¿Es normal que el tanque esté lleno?',
        'En el biodigestor autolimpiable que describe Rotoplas, sí. Durante el funcionamiento habitual, el líquido que ingresa desplaza un volumen equivalente hacia la salida prevista. Eso explica por qué el tanque mantiene su nivel aunque la familia siga usando el baño. Si en cambio el líquido aparece en el patio o vuelve a la casa, informá dónde ocurre para pedir una revisión. No hace falta abrir el equipo.',
    ),
    'salida-efluente-biodigestor': (
        'Me cotizaron un campo de infiltración, ¿qué lugar necesitaría?',
        'Pedí que lo ubiquen a escala en el plano del lote. En su manual, Rotoplas relaciona la longitud de cañería del campo con el modelo del equipo y el tiempo que tarda el suelo en absorber agua. Por eso interesa conocer qué dato del terreno usaron para calcular el tendido. Si ese dato está pendiente, tomá la superficie dibujada como preliminar antes de encargar el jardín o una pileta.',
    ),
    'mantenimiento-biodigestor': (
        'Compré una casa y no sé si le hicieron mantenimiento',
        'Buscá la constancia de instalación y los comprobantes de servicio. Un recibo del camión atmosférico puede ser de un pozo anterior. Antes de tomar esa fecha como referencia, verificá qué componente atendieron. Si no hay registros, una revisión inicial permite acordar qué tareas quedan pendientes.',
    ),
    'biodigestor-autolimpiable': (
        '¿Voy a seguir necesitando un camión atmosférico?',
        'Depende de cómo se resuelva el manejo de los barros y de qué otros componentes sigan activos. Por ejemplo, si la descarga termina en un pozo que pierde absorción, ese problema puede requerir atención aunque el mecanismo de limpieza del tanque funcione bien.',
    ),
    'biodigestor-mal-olor': (
        '¿A quién consulto si el olor apareció justo después del mantenimiento?',
        'Empezá por pedirle a quien hizo el mantenimiento el detalle de las tareas. Si además trabajaron en el lavadero o cambiaron un piso esa semana, incluí ambos antecedentes en el mismo mensaje. Por ejemplo, “antes el olor se sentía solo afuera, desde el viernes también llega al baño del fondo”. Eso permite coordinar una revisión de los lugares afectados antes de encargar otra limpieza.',
    ),
    'biodigestor-rebalsa': (
        'El instalador y quien hizo la salida son distintos, ¿a cuál llamo?',
        'Avisales a ambos y compartí el mismo esquema del recorrido. Pedí que uno coordine la revisión y que te indiquen quién va a comprobar la unión entre el equipo y la descarga. Si el informe del tanque termina en el caño de salida y el del terreno empieza varios metros más adelante, queda un tramo por revisar antes de autorizar un reemplazo.',
    ),
    'productos-limpieza-biodigestor': (
        '¿Alcanza con que el envase diga “biodegradable”?',
        'La palabra “biodegradable” no indica por sí sola si el producto es apto para un sistema séptico. Revisá si la etiqueta menciona ese uso y contrastala con el manual del equipo. Si la duda surgió por una falla, anotá el producto, la fecha y el lugar donde lo usaste. Esa coincidencia por sí sola no demuestra la causa.',
    ),
    'lavarropas-biodigestor': (
        '¿Qué dato del lavarropas sirve para evaluar la conexión?',
        'Buscá en la ficha del lavarropas cuántos litros consume el programa que usás habitualmente. Si figura el consumo por ciclo, multiplicalo por la cantidad de lavados de un día de mucha ropa. Indicá qué programa tomaste como referencia y si hacés las cargas seguidas. Compartí esa estimación con el instalador para que la considere junto con las demás descargas de la vivienda.',
    ),
    'biodigestor-debajo-entrada-autos': (
        'Entradas que también usan camionetas o camiones',
        'Una cochera proyectada para el uso habitual de un auto puede ser el único paso para una entrega de materiales o una máquina durante una reforma. Si el equipo ya está instalado, informá esa situación antes de coordinar el ingreso y evitá el tránsito por sectores cuya aptitud no esté confirmada.',
    ),
    'comprar-biodigestor-antes-instalar': (
        'El precio incluye envío, ¿me lo dejan donde se va a instalar?',
        'Confirmá con el vendedor dónde termina la entrega. En una casa al fondo de un pasillo en el conurbano, recibir el equipo en la vereda deja pendiente el ingreso hasta el patio. Pasale al instalador las medidas exteriores del modelo embalado y consultá cuánto costaría ese traslado interno. Si el acceso todavía está en duda, averiguá las condiciones de cambio antes de señarlo.',
    ),
    'puesta-en-marcha-biodigestor': (
        '¿Qué hago si la obra termina ahora y me mudo en unos meses?',
        'Pedí que quede anotado qué parte de la puesta en marcha se completó durante la entrega y qué queda pendiente para el día de la mudanza. Si hace falta otra visita, acordá quién la coordina y si está incluida. Guardá por separado la fecha de entrega y la del primer uso, junto con las indicaciones del fabricante para el tiempo que la casa quede vacía.',
    ),
    # Pozos existentes
    'anular-pozo-ciego': (
        'Qué pedir al terminar la anulación',
        'Conservá un croquis de la ubicación, una descripción de los trabajos y los comprobantes de retiro de residuos que correspondan. Si queda una cámara en servicio, pedí que la identifiquen. En una reforma futura esa distinción permite ubicar los accesos que todavía se necesitan.',
    ),
    'localizar-pozo-ciego': (
        '¿Dónde consigo un plano sanitario viejo en Capital Federal?',
        'Para inmuebles de CABA, podés pedir una copia digital de los planos sanitarios históricos en la Oficina Virtual de AySA. Si no están en su archivo, consultá a la Dirección General de Registro de Obras y Catastro de la Ciudad. Compará la fecha del plano con la de la última reforma del baño o del fondo. En provincia, consultá en el municipio donde está la propiedad.',
    ),
    'pozo-antiguo-durante-obra': (
        '¿Qué hago con los materiales y entregas que ya contraté?',
        'Avisale al responsable de la obra si está por llegar un camión de materiales, un volquete o una máquina. Pedile que confirme qué entregas hay que reprogramar y si existe otro acceso habilitado. Si el hallazgo quedó justo en el paso hacia el fondo, informalo también a los demás contratistas antes de que salgan para el domicilio. Incluí esas reprogramaciones al revisar el nuevo cronograma.',
    ),
    'comprar-casa-pozo-ciego': (
        'La publicación dice “cloacas”, pero el vendedor menciona un pozo',
        'Preguntá adónde descargan hoy el baño principal, el baño del fondo y el lavadero. Si hubo una conexión a la red, pedí la fecha y el detalle de los ambientes que se conectaron. Aunque ya esté todo conectado, averiguá qué hicieron con el pozo viejo. Incluí esa revisión en la visita a la propiedad, sobre todo si pensás ampliar apenas recibas las llaves.',
    ),
    'construir-sobre-pozo-ciego': (
        '¿Me conviene cambiar de lugar la ampliación?',
        'Antes de encargar materiales, pedile a quien proyecta que compare dos versiones del plano. Una conserva el ambiente donde lo imaginaste y la otra lo desplaza para evitar el sector del pozo. Para cada una, preguntá qué habría que estudiar, qué cañerías se moverían y qué superficie útil quedaría. Con esa comparación podés decidir si vale la pena seguir desarrollando la primera opción.',
    ),
    'raices-canerias-pozo-ciego': (
        'En el destape aparecieron raíces, ¿hay que cambiar todo el caño?',
        'Si te entregaron una filmación, pedí que identifiquen desde dónde empezó la revisión, hacia qué lado avanzó y hasta dónde pudieron ver. Una imagen de raíces en una unión deja abierta la pregunta sobre el resto del recorrido. Hacé marcar el punto en un croquis del jardín y consultá qué evidencia justifica reemplazar un tramo corto o renovar toda la conexión.',
    ),
    'agregar-bano-pozo-ciego': (
        'Todavía puedo mover el baño en el plano, ¿qué conviene comparar?',
        'Probá dos ubicaciones con quien está proyectando la reforma. Una puede acercar el baño a la instalación actual pero obligar a levantar el piso de la cocina. Otra puede permitir que el recorrido salga al jardín. Pedí el costo de las cañerías y de las terminaciones en cada opción que resulte viable. El recorrido más corto puede terminar siendo el más caro de reponer.',
    ),
    'casa-fin-semana-sistema-sanitario': (
        'Vivo en Capital y la quinta está en Exaltación de la Cruz, ¿qué dirección doy?',
        'Indicá la localidad de la quinta para estimar el traslado y contá en qué días puede recibirnos alguien. Si la casa queda cerrada entre semana, preguntá si se pueden coordinar la entrega de materiales y la visita de obra con la misma persona. Antes de decidir, revisá qué viajes contempla el presupuesto y cuánto costaría coordinar una visita adicional.',
    ),
    'separar-pluviales-pozo-ciego': (
        '¿A quién le pido la revisión si el techo es compartido?',
        'Si vivís en un PH y la bajada de la terraza pasa por tu patio, averiguá qué otras unidades descargan agua de lluvia por ahí. Coordiná con los vecinos o la administración el acceso a los sectores que deba revisar el profesional. Al pedir precio, separá las tareas sobre la bajada común de las que afectan a tu patio para que todos puedan evaluar la propuesta.',
    ),
    'llego-cloaca-que-hacer-pozo': (
        '¿Dónde consulto por la conexión si estoy en CABA o en La Plata?',
        'En Capital Federal y en las localidades del conurbano atendidas por AySA, buscá el trámite “Solicitar una conexión”. Si la propiedad está en La Plata y la atiende ABSA, consultá la solicitud de conexión en sus trámites comerciales. Cuando tengas la respuesta para tu domicilio, compartí con quien haga la obra interna la ubicación prevista para conectar y las fechas que te haya confirmado el prestador.',
    ),
    # Cámaras sépticas
    'camara-septica-pvc-o-cemento': (
        '¿La misma medida exterior significa la misma capacidad?',
        'Dos cámaras de un metro de ancho pueden tener distinto espesor de pared, altura de salida y espacio reservado para barros. La comparación útil es la cantidad de líquido que pueden tratar con el uso previsto. Por eso un instalador también pregunta cuántas personas viven en la casa y qué desagües se conectan.',
    ),
    'precio-camara-septica': (
        'Qué queda fuera del cálculo',
        'Los materiales y el envío se pagan aparte. La conexión desde el baño hasta la cámara, una demolición, el retiro de tierra y la reposición de baldosas necesitan un detalle propio. Cuando se cotiza una cámara comprada de antemano, el montaje se revisa según el modelo.',
    ),
    'camara-septica-llena': (
        'Cómo influye una reforma del patio',
        'Si el problema empezó después de cambiar el piso o mover el lavadero, el instalador puede comparar el recorrido original con el nuevo. Una conexión que quedó a otra altura puede alterar la salida. Una bajada de lluvia incorporada por error puede sobrecargar el sistema durante una tormenta.',
    ),
    # Precios y obra
    'pozo-ciego-para-bano': (
        'Por qué conviene revisar los niveles antes de hacer el piso',
        'Un baño al fondo puede quedar más bajo que el punto previsto para la cámara. Si el desnivel resulta insuficiente, el proyecto puede requerir otro recorrido o una ubicación diferente. Revisarlo con el instalador sanitario antes de cerrar el contrapiso permite comparar esas opciones sin tener que levantar una terminación nueva.',
    ),
    # Pozos existentes
    'cada-cuanto-desagotar-pozo-ciego': (
        '¿Por qué dos visitas tan seguidas?',
        'Antes de pensar que cambió el funcionamiento del pozo, compará los litros retirados. Si el primer viaje cubrió solo una parte, el segundo pudo completar el mismo vaciado. Pedí al prestador que aclare [qué volumen incluye el desagote](precio-desagote-pozo-ciego) y cuándo terminó el servicio.',
    ),
    # Problemas
    'reactivador-pozo-ciego': (
        'Qué hacer si ya usaste un producto',
        'Avisá al prestador antes de la visita. Si ya tenés el envase a mano, basta con el nombre y la fecha aproximada de uso. Evitá combinar productos o agregar otras sustancias. Ante una posible exposición, el Centro Nacional de Intoxicaciones atiende en el 0800 333 0160.',
    ),
    'camara-inspeccion-cloacal-rota': (
        'Cuánto puede abarcar el arreglo de la cámara',
        'Si te ofrecen cambiar la tapa, preguntá si el precio incluye el marco, la contratapa y la terminación alrededor. Si proponen reemplazar la cámara de inspección completa, pedí que identifiquen el daño que lo justifica. Al comparar presupuestos, fijate si contemplan retirar la cámara anterior, reconectar los ramales, comprobar el desagüe y reponer el piso.',
    ),
    'lecho-nitrificante-o-pozo-absorbente': (
        'Me cotizaron el mismo biodigestor con dos salidas distintas',
        'Supongamos que una propuesta incluye el campo de infiltración terminado y la otra cuenta con reutilizar un pozo que se llena cada vez más rápido. Antes de elegir la segunda por precio, preguntá qué evaluación respalda el uso de ese pozo y cuánto cambiaría el [presupuesto de instalación](precio-instalacion-biodigestor) si hubiera que reemplazarlo.',
    ),
    'pozo-ciego-aros-o-ladrillos': (
        '¿Qué material ayuda a que el pozo absorba mejor?',
        'La absorción depende de las capas permeables del terreno y de la superficie que el diseño deja disponible para infiltrar el efluente tratado. Si el suelo admite poca agua o la napa está alta, cambiar el material de la pared difícilmente resuelva esa limitación. El profesional debe comprobar la viabilidad del sistema y cómo sostener las paredes de forma segura.',
    ),
    'pozo-de-bombeo-cloacal': (
        '¿Por qué un presupuesto incluye dos bombas?',
        'Para el bombeo cloacal la guía que publica AySA contempla un mínimo de dos bombas automáticas, una de reserva. Compará si ambas propuestas incluyen el depósito, las protecciones eléctricas, las válvulas, la ventilación, las pruebas y los trabajos de albañilería. Un precio por una bomba suelta deja sin definir buena parte de la obra.',
    ),
    'trampa-de-grasa-biodigestor': (
        'El presupuesto incluye una cámara, ¿qué cámara es?',
        'En un plano podés encontrar una cámara de inspección para acceder a la cañería y otra destinada a los lodos del biodigestor. Cumplen funciones diferentes de la desengrasadora. Pedí que te señalen cuál recibiría el agua de la cocina y cómo se accedería a ella si más adelante se construye una galería.',
    ),
    'pozo-ciego-sin-camara-septica': (
        'Qué pedir por separado en el presupuesto',
        'Conviene distinguir la cámara, las conexiones de entrada y salida y la reposición del piso. Si hay dudas sobre el pozo, pedí que conste qué evaluación falta y cuánto del proyecto depende de ella. La [estimación de una cámara nueva](precio-camara-septica) cubre solo una parte de una adaptación.',
    ),
    'ventilacion-pozo-ciego': (
        'Qué trabajo puede hacer falta',
        'Según el hallazgo, el presupuesto puede incluir reparar una unión, restituir un ramal de ventilación cortado o cambiar el recorrido hasta el exterior. Pedí que aclare por dónde pasará el caño y cómo se resolverá el encuentro con la pared o el techo para evitar otra filtración.',
    ),
    'pozo-ciego-compartido-dos-casas': (
        'Cómo comparar dos propuestas de obra',
        'Pedí que cada propuesta marque en un croquis qué caños conserva, qué patios hay que abrir, dónde quedarán los accesos y cómo se repone el piso. Si se plantea un sistema independiente, hace falta revisar además el espacio, el suelo, la disponibilidad de cloacas y las autorizaciones que correspondan.',
    ),
    'pileta-cerca-pozo-ciego': (
        'Si la casa ya se conectó a la red',
        'Dejar de usar el pozo y haberlo anulado son situaciones distintas. El comprobante de la conexión a cloaca no describe en qué condiciones quedó la cavidad. Si falta esa información, conviene separar en el presupuesto la verificación, la posible [anulación del pozo](anular-pozo-ciego) y la reconstrucción del piso.',
    ),
    'biodigestor-aguas-grises': (
        'Qué se cotiza cuando los desagües están separados',
        'A veces el punto de unión está en un pasillo de tierra. Otras veces la cañería de la ducha pasa bajo el baño y queda demasiado baja para la entrada del equipo. En ese caso, cambiar el recorrido puede implicar abrir pisos y reponer impermeabilización y revestimientos. Pedí que esos trabajos figuren en la propuesta.',
    ),
    'camara-lodos-biodigestor': (
        'Recuperar el acceso o hacer una cámara',
        'Si la cámara existe, la propuesta puede limitarse a recuperar la abertura y adecuar la tapa al uso del sector. Si falta, habrá que definir ubicación, dimensiones y conexión compatibles con el modelo. Preguntá quién se ocupa del [mantenimiento del biodigestor](mantenimiento-biodigestor) y de la gestión sanitaria de los barros.',
    ),
    'biodigestor-levantado': (
        'Cómo se decide entre reubicar y reemplazar',
        'Si solo se afectó el acceso, la reparación puede ser localizada. Si se desplazó el cuerpo, la cotización debe distinguir la revisión del tanque, la base, la protección indicada por el fabricante y la reconstrucción del tendido. Una deformación o una fisura puede exigir consultar al fabricante antes de decidir si se reutiliza.',
    ),
    'precio-desagote-pozo-ciego': (
        'Cuándo revisar la instalación antes de seguir gastando',
        'Si el camión retira un volumen parecido cada vez pero ahora vuelve todas las semanas, compará si cambió el uso de la casa o si coincide con lluvias. Puede haber un aporte continuo de agua, un problema en la cámara o [poca absorción del terreno](pozo-ciego-no-absorbe). La revisión permite acotar qué obra tendría sentido cotizar.',
    ),
    'capacidad-camara-septica': (
        'Qué conviene definir antes de comprar',
        'Además de la capacidad, el instalador verifica si se puede ingresar la pieza, las alturas de conexión y el acceso para retirar los barros. Si la única entrada es un pasillo angosto, puede valer la pena comparar [una cámara premoldeada con una hecha en obra](camara-septica-pvc-o-cemento).',
    ),
    'precio-pozo-ciego-y-camara-septica': (
        'Cómo adaptar el ejemplo a tu casa',
        'El botón de esta guía deja seleccionados pozo y cámara. Ingresá los datos del proyecto y solo los tramos que haya que hacer de nuevo. Después elegí la zona para incorporar el traslado. Si no tenés plano, podés pedir una evaluación sin abrir ni medir un pozo existente.',
    ),
    'pozo-nuevo-y-anulacion-del-anterior': (
        'Cuánto falta para recuperar el patio',
        'Dos presupuestos de “pozo nuevo y cierre” pueden terminar en lugares distintos. Uno deja el terreno a nivel. Otro incluye retirar el revestimiento roto, rehacer el contrapiso y colocar baldosas. Para cotizar el [cegado del pozo viejo](anular-pozo-ciego) también hay que identificar las conexiones que todavía recibe, el estado de la cubierta y el acceso para el camión. Si va a pasar un auto por ese lugar, avisalo antes de acordar el cierre.',
    ),
    'cambio-cano-camara-pozo-ciego': (
        '¿Reparar la unión o cambiar todo el tramo?',
        'Si un informe ubica una junta rota y las demás están alineadas, podés pedir el costo de una intervención puntual. Cuando el agua queda retenida en varios sectores, hay que evaluar también el desnivel y el apoyo de la cañería. La calculadora orienta sobre el tendido nuevo. El retiro del caño anterior y la reposición del piso se cotizan aparte.',
    ),
    'tanque-para-pozo-ciego': (
        'La oferta dice “instalación incluida”',
        'Un presupuesto puede terminar con el tanque colocado y otro incluir el tendido desde la casa y la salida posterior. Para compararlos, marcá en la propuesta dónde empieza y dónde termina cada tramo. Si el equipo resulta ser una cámara, revisá el [precio de una cámara séptica](precio-camara-septica). La calculadora de WEC toma una cámara construida en obra. Para colocar una comprada necesitamos evaluar ese modelo.',
    ),
    'pozo-ciego-debajo-de-la-casa': (
        'Cómo organizar la obra con un solo baño',
        'Pedí que el presupuesto distinga los trabajos previos, el momento de cambiar la conexión y la intervención sobre el hueco viejo. Si hay dos baños, averiguá si comparten el mismo ramal. Una misma interrupción podría afectar a los dos. Antes de fijar una fecha, acordá con el responsable de la obra qué sectores van a quedar fuera de uso y qué alternativa habrá para la familia.',
    ),
}
