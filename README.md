# WEC Construcciones

Sitio estático de WEC Construcciones. La portada principal presenta pozos ciegos y biodigestores. Las especialidades tienen portadas independientes en `/piscinas/` y `/albanileria/`. GitHub Pages publica la carpeta raíz de `main`.

## Regenerar

```sh
python3 scripts/build.py
python3 scripts/validate.py
```

No necesita Node, dependencias web, base de datos ni un compilador CSS. Los HTML generados se versionan para GitHub Pages.

Para probar los importes y las superficies con Node sin instalar paquetes, ejecutar `node scripts/test-quote.js` y `node scripts/test-surface.js`.

## Portadas y guías por especialidad

En `scripts/especialidad.py` se generan la navegación, las tarjetas, la galería de portada, las guías con publicidad y el formulario compartido. Las entradas están enlazadas desde Servicios y en los pies de ambas especialidades. Cada publicación tiene URL propia, metadatos, datos estructurados y entrada en el sitemap.

### Albañilería general

La portada de `albanileria/` se configura en `scripts/albanileria.py`. Las 27 guías y sus fuentes se mantienen en `content/guias_albanileria.py`. Los estilos y el cálculo de superficies están en `assets/albanileria/`.

En `albanileria/#medidas` se calcula el área bruta de una cara rectangular con dos medidas en metros. Se admite coma o punto y hasta dos decimales. Las medidas válidas y el tipo de trabajo se incorporan al mensaje de WhatsApp. También se puede consultar sin medidas. El precio queda sujeto a evaluación.

[Imágenes de albañilería y de las nuevas guías de piscinas](content/imagenes-albanileria.md). Las ilustraciones están rotuladas en las páginas. Si se agregan fotos de obra, indicar su procedencia y mantener en el conjunto de imágenes generadas solo las que corresponda.

### Reparación de piscinas

Desde Servicios se puede entrar a `piscinas/`. La portada, el buscador de `piscinas/guias/` y las páginas individuales se generan con los comandos anteriores. Las consultas de piscinas usan el teléfono de WEC y las zonas configuradas. La persona puede indicar el problema o elegir una combinación de materiales. El valor se solicita por WhatsApp, sin aplicar los precios ni el traslado de las obras sanitarias.

- En `content/guias_piscinas.py` se mantienen las 33 guías, consultas de búsqueda, textos, palabras clave y fuentes. Cada guía necesita una clave y una ruta únicas. Las referencias en el texto usan `[texto](ruta-de-la-guia)` y las tres guías relacionadas usan claves cortas.
- En `scripts/piscinas.py` se definen las páginas, las imágenes, los modelos y los nombres de los materiales. Al incorporar imágenes ilustrativas, agregarlas a `GENERATED` para identificarlas también en las tarjetas.
- En el muestrario se pueden comparar la pileta completa y el detalle del borde con la misma combinación. Ambas vistas aplican las texturas de `assets/piscinas/muestras/` al dibujo de `templates/piscina.svg`. Los revestimientos siguen el orden de `TILES` y las piezas de borde el de `EDGES`. El estilo y la interacción están en `assets/piscinas/`. [Origen de las fotos y de las ilustraciones](content/piscinas-imagenes.md).

## Presupuestos y cobertura de obras sanitarias

Editar `content/prices.json` y volver a generar y validar. Los importes son pesos argentinos en efectivo por mano de obra. La cámara chica mide 0,5 × 0,5 m y la grande 1 × 1 m. Las longitudes sobre tierra y sobre los otros pisos se suman en renglones separados. El traslado se aplica una sola vez por obra según el partido o el importe de Capital Federal. Se trata de zonas de prueba, sin geolocalización ni kilometraje automático. Las localidades fuera de los partidos configurados no se cotizan.

El campo `prueba` controla el aviso de valores de prueba, tanto en la web como en el mensaje de presupuesto. Cambiar a `false` cuando las tarifas y la cobertura estén confirmadas. La estimación seguirá siendo provisoria. Las medidas se ingresan sin precios visibles. Solo se estima el pozo cuando existe una tarifa para la profundidad exacta. Si falta, se ofrece enviar las medidas por WhatsApp.

## Contenido

- `content/articles.py`: 59 artículos, cada uno con una intención principal, secciones propias y datos para iniciar una consulta.
- `content/editorial-map.json`: mapa de URLs e intenciones generado; revisar antes de agregar artículos para evitar solapamientos.
- `content/gallery.json`: galería compartida por inicio, servicios, artículos y trabajos. Agregar allí nuevas fotos y sus descripciones, poner el archivo optimizado en `assets/` y regenerar. No inventar localidad, fecha, cliente o solución de una obra.
- `content/search.py`, `content/decisions.py`, `content/faq.py` y `content/related.py` mantienen los títulos y descripciones de búsqueda, ejemplos prácticos, preguntas y relaciones editoriales de las guías.
- `scripts/home.py` y `scripts/components.py` arman la portada, la calculadora y los elementos compartidos. `templates/home-original.txt` conserva la referencia histórica del diseño, el mapa y las cláusulas originales de garantía y jurisdicción.
- `content/imagenes.md` documenta los recursos ilustrativos. Las portadas de las guías están en `assets/guias/` y se describen en `content/covers.json`. Las fuentes locales se distribuyen con sus licencias en `assets/fonts`.
- `assets/site.css` y `assets/site.js`: diseño, filtros, galería ampliable y consultas por WhatsApp.
- `site_config.json`: teléfono, dominio canónico y etiquetas de medición.

## Publicidad en las guías

Cada artículo incluye un solo espacio después de la segunda sección. En `scripts/estudio.py` se mantienen los cuatro avisos, el orden, la selección inicial por tema y los datos del estudio. Al regenerar se actualiza también la ficha `assets/estudio/contacto.vcf`. El logo y la vista de Puerto Madero provienen del sitio de Cárdenas & Asociados.

El diseño y la rotación viven en `assets/estudio/avisos.css` y `assets/estudio/avisos.js`. Los avisos cambian cada seis segundos desde que carga la guía, incluso cuando quedan fuera de pantalla al leer. Al elegir un aviso manualmente empieza un nuevo intervalo. El carrusel respeta la pausa manual, la interacción con el anuncio y la preferencia de movimiento reducido. Para comprobar un aviso se puede agregar `#publicidad` a la URL de una guía.

Los enlaces al sitio del estudio llevan el aviso y la guía en `utm_content`. El botón del estudio prepara su propio mensaje de WhatsApp con ambos nombres. El formulario y las conversiones de obra siguen reservados para los contactos de WEC.

## Dominio y publicación

GitHub Pages publica la raíz de `main` en `https://www.wecconstrucciones.com.ar/`. El archivo `CNAME` y la propiedad `base_url` de `site_config.json` deben usar el mismo dominio. Al cambiar esa dirección, regenerar y validar las páginas, `robots.txt` y `sitemap.xml`.

NIC Argentina delega en Cloudflare. En Cloudflare, `www` apunta mediante CNAME a `drcardenasenzo.github.io` y el dominio sin www usa los registros A y AAAA de GitHub Pages. Comprobar que ambas variantes lleguen a la versión HTTPS con www y conserven la ruta de cada guía.

## Medición

Al continuar a WhatsApp, los formularios emiten `whatsapp_click` con ubicación del botón y ruta de página; conservan el ID de Analytics y la acción de conversión de Ads del sitio anterior. No se envían campos del formulario a Analytics. El clic es una intención de contacto, no prueba de mensaje enviado, consulta calificada ni venta. GTM no se carga además de las etiquetas directas para evitar duplicación desconocida.

## Criterio editorial

Los temas afines se conectan por enlaces; no se crean páginas clonadas por localidad. No se prometen diagnósticos a distancia, resultados o precios sin presupuesto. Las guías de biodigestores enlazan documentación de fabricante y distinguen tratamiento de disposición. La galería se identifica como trabajos anteriores, no como imágenes del caso narrado.

Se conservó sin modificar la carpeta preexistente del generador de presupuestos. No forma parte del sitemap ni de la navegación comercial.


Cada nueva guía lleva su propia fecha de publicación en `published`, portada, frase principal, título, descripción y enlaces. Las 50 originales conservan sus rutas y fecha base. Los enlaces dentro de los párrafos se escriben como `[nombre del tema](slug-de-la-guia)`. El generador valida los enlaces a otras guías de la sección. En Piscinas y Albañilería también admite el enlace a la herramienta propia con `[texto](#muestras)` o `[texto](#medidas)`, respectivamente. Al revisar una guía, indicá su fecha en `modified` y conservá `published`. Para las demás páginas, usá la ruta relativa en `page_modified` de `site_config.json`. La fecha general `modified_date` corresponde a la revisión histórica del conjunto. El generador toma la fecha de cada URL para el sitemap y los datos estructurados. Ejecutá el generador y las pruebas antes de publicar. Las expresiones de búsqueda adicionales en `search.py` se usan en el buscador interno.
