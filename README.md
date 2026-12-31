# WEC Construcciones

Sitio estático de WEC Construcciones. La portada principal presenta pozos ciegos y biodigestores. Las especialidades tienen portadas independientes en `/piscinas/` y `/albanileria/`. GitHub Pages publica la carpeta raíz de `main`.

## Regenerar

```sh
python3 scripts/build.py
python3 scripts/validate.py
```

No necesita Node, dependencias web, base de datos ni un compilador CSS. Los HTML generados se versionan para GitHub Pages.

Para probar los importes y las superficies con Node sin instalar paquetes, ejecutar `node scripts/test-quote.js`, `node scripts/test-surface.js` y `node scripts/test-pool.js`.

Para probar los recorridos por barrio, servicio y presupuesto con Chrome y Playwright, iniciar `python3 -m http.server 8381 --bind 127.0.0.1` y ejecutar `node scripts/test-journeys.cjs` en otra terminal. Las pruebas bloquean los dominios externos y capturan la vista previa de WhatsApp en el navegador. No envían consultas.

Con el mismo servidor, `node scripts/test-guides.cjs` prueba doce búsquedas de pozos y piscinas, las imágenes, los avisos del estudio, el contacto con WEC y los enlaces al presupuesto o al servicio. Admite `SITE`, `WIDTHS`, `SHOTS` y `ENGINE=webkit`. El comando `node scripts/test-quote.js` también contrasta los ejemplos en pesos de las guías con la calculadora.

El comando `node scripts/test-calculators.cjs` prueba los presupuestos de las tres especialidades de principio a fin. Requiere el mismo servidor y Chrome. Con `ENGINE=webkit` se ejecuta en WebKit si está instalado. `SITE` selecciona la URL de prueba, `WIDTHS=320,390,768,1024,1366` define los anchos y `SHOTS` puede apuntar a una carpeta existente para guardar capturas. Verifica medidas y redondeos, traslado, mensajes sin importes antiguos, navegación, espacio de los controles táctiles y superposición del acceso flotante con el botón de envío.

Con el mismo servidor, `node scripts/test-contact.cjs` recorre las tres portadas y un artículo. Controla el botón de WhatsApp durante el desplazamiento, el menú, la preferencia de movimiento reducido, las preguntas frecuentes, la búsqueda de partidos y la vista previa del mensaje. También admite `SITE`, `WIDTHS` y `ENGINE=webkit`. El número de contacto de WEC se configura en `site_config.json` y se utiliza como destino de WhatsApp. Los únicos enlaces telefónicos de las guías corresponden a servicios de emergencia y asistencia.

Al agregar o reemplazar fotos de portada, guías, muestras o servicios, ejecutar `node scripts/optimize-images.cjs` con `sharp` disponible en Node. Para actualizar solo imágenes de lectura y miniaturas de artículos, usar `node scripts/optimize-images.cjs --guides`. El comando genera versiones livianas en `assets/opt/` a partir de los archivos originales. Conservar ambos juegos de archivos en Git. La galería sigue abriendo los originales.

## Portadas y guías por especialidad

En `scripts/especialidad.py` se generan la navegación, las tarjetas, la galería de portada, las guías con publicidad y el formulario compartido. Las entradas están enlazadas desde Servicios y en los pies de ambas especialidades. Cada publicación tiene URL propia, metadatos, datos estructurados y entrada en el sitemap.

### Albañilería general

La portada de `albanileria/` se configura en `scripts/albanileria.py`. Las 31 guías y sus fuentes se mantienen en `content/guias_albanileria.py`. Los estilos y el cálculo de superficies están en `assets/albanileria/`.

En `albanileria/#medidas` se calcula el área bruta de una cara rectangular con dos medidas en metros. Se admite coma o punto y hasta dos decimales. Las medidas válidas y el tipo de trabajo se incorporan al mensaje de WhatsApp. También se puede consultar sin medidas. El precio queda sujeto a evaluación. Las cuatro referencias de mano de obra están en `content/prices.json`. Los enlaces `#medir-revoque`, `#medir-ceramico`, `#medir-porcelanato` y `#medir-patio` preseleccionan el trabajo.

[Imágenes de albañilería y de las nuevas guías de piscinas](content/imagenes-albanileria.md). Las ilustraciones están rotuladas en las páginas. Si se agregan fotos de obra, indicar su procedencia y mantener en el conjunto de imágenes generadas solo las que corresponda.

### Reparación de piscinas

Desde Servicios se puede entrar a `piscinas/`. La portada, el buscador de `piscinas/guias/` y las páginas individuales se generan con los comandos anteriores. Las consultas de piscinas usan el teléfono de WEC y las zonas configuradas. La persona puede indicar el problema o elegir una combinación de materiales. En `/piscinas/calculadora/` se comparan pintura y venecitas sobre el interior de una pileta rectangular. Para pendientes uniformes se calcula el largo inclinado y se promedian las alturas de ambos extremos. El cálculo está en `assets/piscinas/calculadora.js`. Los precios y los traslados de obras sanitarias se mantienen separados.

- En `content/guias_piscinas.py` se mantienen las 45 guías, consultas de búsqueda, textos, palabras clave y fuentes. Cada guía necesita una clave y una ruta únicas. Las referencias en el texto usan `[texto](ruta-de-la-guia)` y las tres guías relacionadas usan claves cortas.
- En `scripts/piscinas.py` se definen las páginas, las imágenes, los modelos y los nombres de los materiales. Al incorporar imágenes ilustrativas, agregarlas a `GENERATED` para identificarlas también en las tarjetas.
- En el muestrario se pueden comparar la pileta completa y el detalle del borde con la misma combinación. Ambas vistas aplican las texturas de `assets/piscinas/muestras/` al dibujo de `templates/piscina.svg`. Los revestimientos siguen el orden de `TILES` y las piezas de borde el de `EDGES`. El estilo y la interacción están en `assets/piscinas/`. [Origen de las fotos y de las ilustraciones](content/piscinas-imagenes.md).

## Precios de referencia

En `content/prices.json`, cargar los importes finales de WEC y su fecha de vigencia en `fecha`. La fecha de la planilla consultada se guarda por separado en `fecha_fuente_sanitaria`. Para aplicar un aumento proporcional al pozo, actualizar tanto `pozo.base` como el importe de redondeo del excedente, `pozo.paso`. Para el traslado, cambiar `movilidad_km` sin tocar las distancias. Los criterios, inclusiones y exclusiones se publican en [Información](https://www.wecconstrucciones.com.ar/informacion/#precios) desde `scripts/build.py`. Las referencias son de diciembre de 2026. Antes de actualizar, cotejar la unidad de cada ítem y revisar las fechas visibles, incluidas las de las herramientas de albañilería y piscinas. Regenerar el sitio y ejecutar las pruebas.

En obras sanitarias se estima la mano de obra en pesos, en efectivo. La referencia de pozo calzado con tapa corresponde a un **volumen**. En `assets/site.js`, `wellReference` aplica un mínimo, proyecta sobre ese volumen y ofrece consultar fuera del intervalo modelado. Se distingue entre cámara séptica, cámara de inspección e instalación de biodigestor. Los metros de caño sobre tierra y bajo piso se computan por separado. Se muestran importes recién al calcular. El enlace `#calcular-pozo-y-camara` incluye los dos trabajos y deja las medidas a cargo del visitante. El ejemplo de esa guía se actualiza desde los mismos importes. El traslado se agrega una vez con una referencia de kilómetros por partido. El acceso por agua y Brandsen requieren confirmar cobertura. Materiales y equipos se cotizan aparte.

## Servicios y zonas

- `content/trabajos.py` contiene los 22 nuevos servicios. `scripts/oficios.py` arma los directorios, la relación con las guías y los accesos a las herramientas. Los cuatro servicios sanitarios originales se mantienen en `content/services.py`.
- `content/obras_locales.py` contiene 40 consultas locales con su tema, alcance, fuente local y enlaces. `content/zonas.json` mantiene los 48 barrios porteños y las localidades de 39 partidos. El mapa estático simplificado usa datos del IGN vía Georef en `content/mapa-amba.json`. Las fuentes se enlazan en `/zonas/`. No se pide geolocalización.
- `scripts/zonas.py` genera las páginas y el buscador. `assets/zonas.js` filtra el listado y prepara la consulta. Localidades homónimas conservan las distintas alternativas. El recorrido por zona preselecciona la localidad mediante un fragmento de URL. Si se elige uno de los 26 servicios, el listado y el mapa enlazan directamente al trabajo.
- Al navegar a un servicio o calculadora en la misma pestaña, `assets/site.js` pasa la zona del listado y el título de la guía por `sessionStorage`. Se consumen una vez con destino específico y vigencia de cinco minutos. Se excluyen los campos de texto libre y el contacto. Si se bloquea el almacenamiento, se puede completar la zona al consultar.
- El sitemap reúne 230 páginas, incluidas 151 guías. La validación controla títulos, descripciones y H1 únicos, destinos internos y acceso desde la portada. El registro privado de Search Console queda fuera del repositorio.

## Contenido

- En `content/covers.json`, `consult` es el cierre de cada guía sanitaria y `example` es el ejemplo del formulario. En piscinas y albañilería se usa la pregunta `ask` de cada guía. Los textos de ayuda quedan fuera del mensaje de WhatsApp.
- `content/articles.py`: 75 artículos, cada uno con una intención principal, secciones propias y datos para iniciar una consulta.
- `content/editorial-map.json`: mapa de URLs e intenciones generado; revisar antes de agregar artículos para evitar solapamientos.
- `content/gallery.json`: galería compartida por inicio, servicios, artículos y trabajos. Agregar allí nuevas fotos y sus descripciones, poner el archivo optimizado en `assets/` y regenerar. No inventar localidad, fecha, cliente o solución de una obra.
- `content/search.py`, `content/decisions.py`, `content/faq.py` y `content/related.py` mantienen los títulos y descripciones de búsqueda, ejemplos prácticos, preguntas y relaciones editoriales de las guías.
- `scripts/home.py` y `scripts/components.py` arman la portada, la calculadora y los elementos compartidos. `templates/home-original.txt` conserva la referencia histórica del diseño, el mapa y las cláusulas originales de garantía y jurisdicción.
- `content/imagenes.md` documenta los recursos ilustrativos. Las portadas de las guías están en `assets/guias/` y se describen en `content/covers.json`. Las fuentes locales se distribuyen con sus licencias en `assets/fonts`.
- `assets/site.css` y `assets/site.js`: diseño, filtros, galería ampliable y consultas por WhatsApp.
- `assets/ticket.js` prepara los mensajes de WhatsApp con los resultados de cada calculadora. Alinea los importes en 25 columnas, deja el traslado pendiente como subtotal y separa pintura de venecitas. Las consultas sin cálculo incluyen el motivo y, cuando corresponde, la guía de origen. El enlace básico para navegadores sin JavaScript se genera en `scripts/components.py`. Los avisos del estudio usan su propio mensaje.
- `site_config.json`: teléfono, dominio canónico y etiquetas de medición.

Las [portadas del 29 de diciembre](content/imagenes-29.md) incluyen sus descripciones de generación y las variantes de cada archivo.

## Publicidad del estudio

Cada artículo incluye un solo espacio después de la segunda sección. Las nuevas páginas de zona y servicio y la calculadora de piscinas comparten ese formato. En `scripts/estudio.py` se mantienen los cuatro avisos, el orden, la selección inicial por tema y los datos del estudio. Al regenerar se actualiza también la ficha `assets/estudio/contacto.vcf`. El logo y la vista de Puerto Madero provienen del sitio de Cárdenas & Asociados.

El diseño y la rotación viven en `assets/estudio/avisos.css` y `assets/estudio/avisos.js`. Los avisos cambian cada seis segundos desde que carga la guía, incluso cuando quedan fuera de pantalla al leer. Al elegir un aviso manualmente empieza un nuevo intervalo. El carrusel respeta la pausa manual, la interacción con el anuncio y la preferencia de movimiento reducido. Para comprobar un aviso se puede agregar `#publicidad` a la URL de una guía.

Los enlaces al sitio del estudio llevan el aviso y la página de origen en `utm_content`. El botón del estudio prepara su propio mensaje de WhatsApp con ambos nombres. El formulario y las conversiones de obra siguen reservados para los contactos de WEC.

## Dominio y publicación

GitHub Pages publica la raíz de `main` en `https://www.wecconstrucciones.com.ar/`. El archivo `CNAME` y la propiedad `base_url` de `site_config.json` deben usar el mismo dominio. Al cambiar esa dirección, regenerar y validar las páginas, `robots.txt` y `sitemap.xml`.

NIC Argentina delega en Cloudflare. En Cloudflare, `www` apunta mediante CNAME a `drcardenasenzo.github.io` y el dominio sin www usa los registros A y AAAA de GitHub Pages. Comprobar que ambas variantes lleguen a la versión HTTPS con www y conserven la ruta de cada guía.

## Medición

El sitio registra la apertura del formulario y la salida a WhatsApp por separado. La medición de WEC usa la ruta canónica de la página, el botón, la guía previa si se conoce e identificadores aleatorios de evento, recorrido y navegador. El identificador del navegador vence a los 90 días. Los avisos del estudio quedan excluidos. El registro no recibe respuestas, mensajes, parámetros de URL ni fragmentos.

Ejecutá `node scripts/test-medicion.cjs` con Playwright y Chrome o `ENGINE=webkit node scripts/test-medicion.cjs` con WebKit. Las pruebas interceptan la red. Cuando agregues páginas o nuevos valores de `data-placement`, actualizá también el catálogo del panel privado, que se mantiene fuera del sitio público.

Al continuar a WhatsApp, los formularios emiten `whatsapp_click` con ubicación del botón y ruta de página; conservan el ID de Analytics y la acción de conversión de Ads del sitio anterior. No se envían campos del formulario a Analytics. El clic es una intención de contacto, no prueba de mensaje enviado, consulta calificada ni venta. GTM no se carga además de las etiquetas directas para evitar duplicación desconocida.

## Criterio editorial

Los temas afines se conectan por enlaces; no se crean páginas clonadas por localidad. No se prometen diagnósticos a distancia, resultados o precios sin presupuesto. Las guías de biodigestores enlazan documentación de fabricante y distinguen tratamiento de disposición. La galería se identifica como trabajos anteriores, no como imágenes del caso narrado.

Se conservó sin modificar la carpeta preexistente del generador de presupuestos. No forma parte del sitemap ni de la navegación comercial.


Cada nueva guía lleva su propia fecha de publicación en `published`, portada, frase principal, título, descripción y enlaces. Las 50 originales conservan sus rutas y fecha base. Los enlaces dentro de los párrafos se escriben como `[nombre del tema](slug-de-la-guia)`. El generador valida los enlaces a otras guías de la sección. En Piscinas y Albañilería también admite el enlace a la herramienta propia con `[texto](#muestras)` o `[texto](#medidas)`, respectivamente. Al revisar una guía, indicá su fecha en `modified` y conservá `published`. Para las demás páginas, usá la ruta relativa en `page_modified` de `site_config.json`. La fecha general `modified_date` corresponde a la revisión histórica del conjunto. El generador toma la fecha de cada URL para el sitemap y los datos estructurados. Ejecutá el generador y las pruebas antes de publicar. Las expresiones de búsqueda adicionales en `search.py` se usan en el buscador interno.
