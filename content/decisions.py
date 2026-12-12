"""Situaciones y decisiones concretas para cada guía. Los ejemplos son hipotéticos."""

DECISIONS = {
    # Problemas
    'pozo-ciego-desmoronado': (
        '¿A quién llamo si el derrumbe cortó el único paso de la casa?',
        'Si alguien quedó atrapado, aislado o en peligro, llamá al 911 desde un lugar seguro. Indicá la localidad, la calle, la altura y la esquina más cercana. Si es una casa al fondo, explicá por dónde se entra y qué parte del pasillo cedió. No cruces el sector para guiar a nadie. Una vez resuelta la emergencia, podés consultar por la reconstrucción o la anulación del pozo.',
    ),
    'pozo-ciego-se-llena-rapido': (
        '¿Cuánto estás gastando en desagotes por mes?',
        'Sumá lo que pagaste en los últimos tres meses y dividilo por tres. Si en ese tiempo pasaste de pedir un camión cada dos meses a pedir dos por mes, calculá también el gasto del último mes por separado. Con esas dos cifras podés decidir cuánto te conviene invertir en averiguar qué cambió, sin dar por hecho que una obra va a eliminar todos los desagotes.',
    ),
    'pozo-se-llena-despues-del-desagote': (
        '¿Qué conviene preguntarle a la empresa del camión?',
        'Averiguá desde qué punto retiraron líquido y si pudieron completar el trabajo previsto. Si te dijeron “se llenó”, preguntá si hablaban del camión o del pozo. Una carga completa del camión deja abierta la pregunta de cuánto quedó en la instalación. Esa aclaración cambia la consulta que vas a hacer si el baño volvió a fallar esa misma tarde.',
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
        'Si ya sabés en qué horario suele sentirse, contalo al coordinar la revisión. En un PH de Capital Federal, por ejemplo, puede coincidir con el uso del lavadero compartido aun cuando tu unidad esté vacía. Preguntales a los demás ocupantes si lo notaron dentro de sus casas o sólo en el patio. Esa diferencia ayuda a decidir a qué ambientes hará falta acceder el día de la visita.',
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
        '¿Compro una tapa de repuesto antes de la visita?',
        'Esperá a que se identifique la pieza que hay que cambiar. Si se rompió la tapa de inspección, además de la medida exterior interesa saber con qué marco tiene que encajar. Si conocés la marca por una factura, pasale ese dato a quien revise el cierre. Pedí que te confirme si se conserva el marco actual, quién provee el conjunto y cuándo podrá volver a usarse el paso. Mientras tanto, mantené el sector fuera de uso.',
    ),
    'pozo-ciego-o-caneria-tapada': (
        '¿Qué servicio pido si la cocina y el baño fallan en días distintos?',
        'Contá los dos episodios por separado, con las fechas y el resultado de cualquier intervención. Si al destapar la cocina volvió a desagotar la pileta pero el baño siguió igual, aclaralo al pedir la visita. Preguntá hasta dónde llega la revisión inicial y cuánto costaría ampliarla si se detectan dos problemas independientes. Así podés decidir qué trabajo autorizar primero.',
    ),

    # Precios y obra
    'cuanto-cuesta-pozo-ciego': (
        '¿Cuánto efectivo necesito para arrancar?',
        'Tomá la mitad del importe de mano de obra acordado con WEC y sumale los materiales que tengas que comprar antes de empezar. La otra mitad de la mano de obra se paga al terminar. Si comparás un trabajo en Moreno con otro en La Plata, revisá también el traslado. Antes de comprar, confirmá el presupuesto definitivo para tu dirección y separá cualquier gasto de flete o volquete.',
    ),
    'comparar-presupuestos-pozo-ciego': (
        'El mismo recorrido, dos precios por metro',
        'Imaginá que entre el pozo y la cámara hay tres metros de jardín y dos de piso de cemento. Si una propuesta dice “cinco metros de conexión” y la otra separa los tramos, preguntá qué superficies tuvo en cuenta la primera. Aclarar quién pica el cemento, quién retira el escombro y quién repone el piso te permite comparar cuánto vas a gastar hasta tener el patio terminado.',
    ),
    'cuanto-tarda-hacer-pozo-ciego': (
        'Si empezamos un jueves, ¿terminamos el lunes?',
        'En WEC estimamos hasta cinco días hábiles para una obra típica de pozo ciego. Confirmamos el plazo al revisar el lugar. Si el jueves fuera el primer día y se trabajara de lunes a viernes sin feriados, el quinto día sería el miércoles siguiente. Si tenés una mudanza o una entrega de llaves, avisá antes de fijar el inicio para coordinar esas fechas con la obra.',
    ),
    'materiales-pozo-ciego': (
        '¿Cómo sé si el corralón me cotizó la cantidad correcta?',
        'Compará las unidades de cada renglón. Si la lista de obra indica metros de caño y el corralón cotiza por tramo entero, pedí que aclare cuánto mide cada tramo y cuántos entrega. Preguntá también si los accesorios vienen incluidos o se venden por separado. Una foto del pedido completo permite revisar esas diferencias con WEC antes de pagar el flete.',
    ),
    'retiro-tierra-pozo-ciego': (
        '¿Qué significa que el retiro está incluido?',
        'En una casa al fondo puede haber tres trabajos distintos. Alguien saca la tierra del patio por el pasillo, alguien la carga en el contenedor y un transportista se lleva ese contenedor. Pedí que te confirmen hasta dónde llega el precio que te pasaron. Si también hay que levantar un piso, consultá al proveedor del volquete qué materiales acepta y cómo cotiza los viajes adicionales.',
    ),
    'pozo-ciego-sin-acceso-maquina': (
        '¿Vale la pena ofrecer la entrada por el lote de al lado?',
        'Si existe esa posibilidad, contala como una alternativa a confirmar. En una casa de pasillo, poder entrar por un portón lateral puede cambiar el recorrido de la tierra y los materiales. Pedí que se compare el costo de usar tu acceso con el de preparar y devolver en condiciones el otro paso. Antes de contar con esa entrada, acordá el permiso y los horarios con tu vecino.',
    ),
    'profundidad-pozo-ciego': (
        'La calculadora ofrece 4 y 6 metros, ¿cuál elijo?',
        'Si ya recibiste una propuesta para tu terreno, usá la profundidad indicada para estimar la mano de obra. Si recién estás averiguando, podés comparar ambos importes como referencias de costo. Dejá aclarado en el mensaje que la medida está por definir. Elegir una opción en la web no implica que tengas que encargar esa profundidad ni que resulte viable en tu lote.',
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

    # Sistemas sanitarios
    'camara-septica-y-pozo-diferencias': (
        'Si ya tengo cámara séptica, ¿la sumo al presupuesto del pozo nuevo?',
        'Podés pedir dos importes. En el primero, cotizá la obra suponiendo que la revisión confirme que la cámara sirve y se puede conectar al nuevo pozo. En el segundo, sumá el reemplazo de la cámara. Asegurate de que ambos contemplen cuántos metros de caño hacen falta desde la ubicación que corresponda en cada caso. Ahí vas a ver cuánto depende de conservarla.',
    ),
    'camara-inspeccion-camara-septica': (
        'En el presupuesto figura “cámara de 50 × 50”, ¿cuál es?',
        'La medida sola deja la duda abierta. Preguntá qué va a hacer esa cámara dentro de la instalación. Si la respuesta es “permitir un destape en la curva del pasillo”, están describiendo un acceso de inspección. Si la propuesta también contempla tratamiento antes del pozo, pedí que te señalen dónde se realiza y en qué renglón del presupuesto está incluido.',
    ),
    'pozo-ciego-pozo-absorbente-pozo-negro': (
        'Me ofrecieron un “pozo nuevo”, ¿qué tendría que preguntar?',
        'Preguntá qué va a pasar con el líquido que llega al pozo. ¿Se va a almacenar para que lo retire un camión o se prevé que se infiltre en el terreno? Si la propuesta es de almacenamiento, te interesa saber cómo se organizarían los retiros. Si prevé infiltración, preguntá qué evaluación respalda esa opción para tu lote. Podés pedir estas aclaraciones aunque el anuncio diga simplemente “pozos negros”.',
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
        '¿Qué pieza puede faltar aunque compres el kit completo?',
        'En el manual del biodigestor autolimpiable de Rotoplas, por ejemplo, la cámara que recibe los barros de la extracción figura como un componente que se resuelve aparte. Si ese es el modelo que estás cotizando, preguntá si el proveedor agrega la cámara, si la construye el instalador o si tenés que comprarla por tu cuenta. Tené en cuenta ese importe al comparar el kit con una obra completa.',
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
        '¿Por qué me ofrecen dos capacidades para una familia de cuatro?',
        'Preguntá qué columna de la tabla del fabricante usó cada vendedor. El manual de Rotoplas, por ejemplo, diferencia las viviendas donde el equipo recibe solamente aguas del inodoro de aquellas que también envían aguas jabonosas. Si un vendedor contó sólo el baño y el otro incluyó el resto de la casa, conviene que ambos revisen el mismo esquema antes de que elijas el modelo.',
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
        '¿Desde cuándo cuento para el primer mantenimiento?',
        'Buscá la fecha en que la casa empezó a usar el equipo. Si lo compraste en marzo y te mudaste en agosto, esas fechas pueden dar calendarios muy distintos. El manual de Rotoplas toma el inicio del uso como referencia para la primera extracción de barros y luego ajusta la frecuencia según lo observado. Confirmá con el responsable del servicio qué indicación corresponde a tu modelo.',
    ),
    'biodigestor-autolimpiable': (
        '¿Voy a seguir necesitando un camión atmosférico?',
        'Antes de descontar ese gasto de tus cuentas, preguntá cómo se retiran los barros del modelo elegido y qué pasa con ellos después. En el diseño de Rotoplas, por ejemplo, la extracción conduce los barros a una cámara prevista para recibirlos. Si en tu lote también queda un pozo existente, averiguá qué mantenimiento tendrá por separado. La respuesta para el tanque cubre sólo una parte del sistema.',
    ),
    'biodigestor-mal-olor': (
        '¿A quién consulto si el olor apareció justo después de un service?',
        'Empezá por pedirle a quien hizo el mantenimiento el detalle de las tareas. Si además trabajaron en el lavadero o cambiaron un piso esa semana, incluí ambos antecedentes en el mismo mensaje. Por ejemplo, “antes el olor se sentía sólo afuera, desde el viernes también llega al baño del fondo”. Eso permite coordinar una revisión de los lugares afectados antes de encargar otra limpieza.',
    ),
    'biodigestor-rebalsa': (
        'El instalador y quien hizo la salida son distintos, ¿a cuál llamo?',
        'Avisales a ambos y compartí el mismo esquema del recorrido. Pedí que uno coordine la revisión y que te indiquen quién va a comprobar la unión entre el equipo y la descarga. Si el informe del tanque termina en el caño de salida y el del terreno empieza varios metros más adelante, queda un tramo por revisar antes de autorizar un reemplazo.',
    ),
    'productos-limpieza-biodigestor': (
        '¿Alcanza con que el envase diga “biodegradable”?',
        'Buscá si la etiqueta menciona expresamente el uso en sistemas sépticos y contrastala con las indicaciones del biodigestor. Por ejemplo, Rotoplas advierte en su manual sobre la descarga de productos como cloro o amoníaco. Si el envase sólo describe cómo limpiar una superficie y tenés dudas sobre el desagüe, consultá al fabricante con una foto de los ingredientes antes de usarlo.',
    ),
    'lavarropas-biodigestor': (
        '¿Qué dato del lavarropas sirve para evaluar la conexión?',
        'Buscá en la ficha del lavarropas cuántos litros consume el programa que usás habitualmente. Si figura el consumo por ciclo, multiplicalo por la cantidad de lavados de un día de mucha ropa. Indicá qué programa tomaste como referencia y si hacés las cargas seguidas. Compartí esa estimación con el instalador para que la considere junto con las demás descargas de la vivienda.',
    ),
    'biodigestor-debajo-entrada-autos': (
        'El auto estaciona lejos del tanque, ¿qué dibujo en el plano?',
        'Marcá el recorrido desde el portón hasta donde queda el auto, incluido el giro para entrar o salir marcha atrás. Sumá los lugares donde suele detenerse una camioneta de reparto y el paso que necesitaría un camión durante una reforma. Si el equipo ya existe, usá el plano disponible para pedir la evaluación sin hacer maniobras de prueba sobre el terreno.',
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
        'Me ofrecen sellar el pozo, ¿eso incluye la anulación completa?',
        'Preguntá qué va a quedar debajo del piso una vez terminado el trabajo. Si la descripción se limita a cerrar la abertura, todavía falta saber cómo van a resolver las conexiones, el contenido y el espacio que ocupa el pozo. Si el plan es hacer una cochera, decilo al consultar. Vas a necesitar que quien proyecte esa obra conozca el alcance exacto de la anulación.',
    ),
    'localizar-pozo-ciego': (
        '¿Dónde consigo un plano sanitario viejo en Capital Federal?',
        'Para inmuebles de CABA, AySA ofrece un trámite para pedir una copia digital de los planos sanitarios históricos que conserva. Si encontrás el plano, compará su fecha con la de la última reforma del baño o del fondo. En la provincia de Buenos Aires, consultá por los antecedentes en el municipio de la propiedad. El trámite de planos domiciliarios de AySA está limitado a inmuebles de la Ciudad.',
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
}
