"""Cómputo orientativo del interior de una pileta rectangular de material."""
from components import PRICES, wa, price_month
from estudio import carousel

PATH = 'piscinas/calculadora/'
TITLE = 'Calculadora de pintura y venecitas para piletas'
AD = {'slug':'piscinas-calculadora','title':TITLE, 'notice':'obra'}

def diagram():
    return '''<figure class="basin-sketch">
    <svg viewBox="0 0 474 284" role="img" aria-labelledby="basin-caption">
      <title id="basin-caption">Esquema de una pileta rectangular. El largo y el ancho se toman por dentro y la profundidad va desde la terminación hasta el fondo.</title>
      <defs>
        <pattern width="17" height="17" patternUnits="userSpaceOnUse" id="grid"><path d="M0 17V0H17" fill="none" stroke="#779fba" opacity=".19"/></pattern>
        <linearGradient id="liner" x2="1" y2="1"><stop stop-color="#6cb8dd"/><stop offset="1" stop-color="#a5ddf4"/></linearGradient>
        <clipPath id="rim"><path d="M50 150 275 50 417 111 189 213Z"/></clipPath>
      </defs>
      <rect fill="url(#grid)" width="474" height="284"/>
      <g class="outline" stroke-linejoin="round">
        <path d="M35 146 275 40 434 109 189 222 35 153Z" fill="#fdfdf9"/>
        <path d="M35 146 189 215 434 109V118L189 231 35 160Z" fill="#e5eced"/>
        <g clip-path="url(#rim)">
          <path fill="#bfdfee" d="M50 150 275 50 417 111 189 213Z"/>
          <path fill="#5b9fc6" id="pool-far" d="M275 50 417 111V174L275 113Z"/>
          <path fill="url(#liner)" id="pool-bed" d="M50 213 275 113 417 174 189 276Z"/>
        </g>
        <path fill="none" d="M50 150 275 50 417 111 189 213Z"/>
      </g>
      <g class="pool-rule">
        <path d="M63 126 262 38m-3-6 6 13M60 119l6 14M294 38 415 90m-119-59-6 13m128 39-6 14M209 239 421 141m-216 91 7 14m207-112 6 14"/>
        <path d="M269 61h12m-6 0v42m-6 0h12M281 84h48" stroke-dasharray="3 2"/>
      </g>
      <g class="pool-label">
        <text id="basin-length" transform="translate(154 71) rotate(-24)">Largo</text>
        <text id="basin-width" transform="translate(362 55) rotate(23)">Ancho</text>
        <text id="basin-depth" x="281" y="96">Profundidad</text>
        <text id="basin-face" transform="translate(332 202) rotate(-24)">Pared lateral</text>
      </g>
    </svg>
    <figcaption>Esquema orientativo, sin escala. Usá las medidas que ya conocés o las del plano. Podés consultar con la pileta llena.</figcaption></figure>'''


def build(layout,site):
    minimum,maximum=PRICES['piscinas']['pintura']
    tiles=PRICES['piscinas']['venecitas']
    fields=''.join(f'''<label><span>{text} (m)</span><input name="{field}" type="text" placeholder="Ej. {hint}" maxlength="18" inputmode="decimal" aria-describedby="basin-hint" autocomplete="off"></label>'''
             for field,text,hint in [('largo','Largo','8'),('ancho','Ancho','4'),('bajo','Prof. menor','1,2'),('alto','Prof. mayor','1,8')])
    body=f'''<div class="wrap basin">
        <div class="basin-top"><p class="eyebrow">Pileta de hormigón · CABA y Gran Buenos Aires</p>
          <h1>{TITLE}</h1><p>Compará la mano de obra de pintura y venecitas para renovar tu pileta de material.</p>
        </div>
        <div class="basin-content" id="parte-1">
          {diagram()}
          <form id="pool-quote" class="needs-js" data-date="{price_month()}" data-costs="{minimum},{maximum},{tiles}">
            <fieldset><legend>Medidas interiores</legend>
              <p>Usá las medidas en metros de tu pileta rectangular. Si el fondo es plano, dejá vacía la profundidad mayor.</p>
              <div class="pool-fields">{fields}</div>
              <p class="note" id="basin-hint" role="status"></p>
            </fieldset>
            <div id="pool-out" aria-live="polite" aria-atomic="true" hidden>
              <p class="basin-total"></p><p class="basin-detail note"></p>
              <dl><div><dt>Pintura, dos manos</dt><dd id="pool-paint"></dd></div>
                <div><dt>Colocación de venecitas</dt><dd id="pool-tiles"></dd></div></dl>
              <p class="note">Son dos alternativas de mano de obra en pesos. Referencia de {price_month()}, sujeta a evaluación. Materiales, reparaciones y traslado aparte. <a href="../../informacion/#precios-piscinas" target="_blank" rel="noopener">Fuentes y alcance</a></p>
            </div>
            {wa('Consultar sin medidas',TITLE,'piscinas-calculo')}
            <button class="clear-measures" type="button" hidden>Limpiar medidas</button>
          </form>
          <noscript>Para calcular, activá JavaScript o {wa('consultanos por WhatsApp',TITLE,'piscinas-calculo','inline-link')}.</noscript>
        </div>
        <div class="basin-notes">
          <section id="parte-2"><h2>¿Por qué se cuentan más metros que los del fondo?</h2>
            <p>Una pileta de 8 × 4 m y 1,50 m de profundidad constante tiene 32 m² de piso. A eso se suman 24 m² entre las dos paredes largas y 12 m² entre las cortas. La superficie interior resulta de 68 m². Para dos manos se pinta dos veces el mismo paño. El valor de pintura ya contempla ambas pasadas.</p>
            <p>Si el fondo baja de manera uniforme a lo largo de la pileta, calculamos el largo inclinado del piso y la altura media de las paredes. Escaleras, playas húmedas, curvas y cambios de pendiente requieren un cómputo a medida.</p></section>
          {carousel(AD)}
          <section id="parte-3"><h2>Qué cambia al pasar de pintura a venecitas</h2>
            <p>La diferencia entre los dos importes no alcanza para decidir. Si hay que retirar pintura, recomponer revoque o reparar una pérdida, ese trabajo se cotiza por separado. Para venecitas contamos la colocación sobre una base apta. Para pintura, la preparación habitual y dos manos compatibles con el soporte.</p>
            <p>Contanos qué terminación hay hoy y si hay sectores flojos. Con una foto general y otra del detalle podemos orientar la consulta antes de coordinar la visita.</p>
            <nav aria-label="Más sobre los costos"><a href="../servicios/pintura-de-piletas/">Pintado de piletas</a><a href="../servicios/colocacion-de-venecitas/">Colocación de venecitas</a><a href="../#muestras">Ver colores y bordes</a><a href="../../zonas/">Localidades atendidas</a></nav>
          </section>
        </div></div>'''
    layout(PATH,TITLE,'Estimá los metros cuadrados de fondo y paredes. Compará mano de obra de pintura y colocación de venecitas en piscinas de hormigón de CABA y GBA.',body,
           topic=TITLE,image='piscinas/agua',crumbs=[('Calculadora',PATH)],with_ads=True,modified_on=PRICES['fecha'])
