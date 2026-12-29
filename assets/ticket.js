'use strict';

// Solo se guardan los datos públicos del cálculo y del trabajo. El nombre,
// la zona y el comentario se incorporan al continuar desde el formulario.
const wecTicket = (() => {
  const drafts = new WeakMap();
  const width = 25;
  const rule = '·'.repeat(width);
  const lines = (...values) => values.filter(Boolean).join('\n');
  const blocks = (...values) => values.filter(Boolean).join('\n\n');
  const bold = value => '*' + value + '*';
  const note = value => '_' + value + '_';
  const mono = (...rows) => '```' + lines(...rows) + '```';
  const money = n => '$' + n.toLocaleString('es-AR', {
    minimumFractionDigits:Number.isInteger(n) ? 0 : 2, maximumFractionDigits:2
  });

  // Una medida larga pasa a dos renglones antes de partir el importe.
  function row(label, amount) {
    const value = money(amount);
    const gap = width - label.length - value.length - 2;
    if (gap < -1) return label + '\n' + value.padStart(width);
    if (gap < 1) return label.padEnd(width - value.length) + value;
    return label + ' ' + '.'.repeat(gap) + ' ' + value;
  }

  function sanitary({items, travel, labor, total, advance, network}, date, access) {
    const well = items.find(item => item.kind === 'well');
    const chamber = items.find(item => item.kind === 'chamber');
    const pipes = items.filter(item => item.kind === 'pipe');
    const bio = chamber?.type === 'biodigestor';
    const pending = travel === null;
    const heading = well?.heading || well?.label || (bio ? 'Biodigestor' : chamber?.label);
    const rows = [];
    if (well) rows.push(row('Pozo',well.price));
    if (chamber) {
      const labels = {septica:'Cám. séptica', biodigestor:'Biodigestor', plastica:'Insp. plást.', cemento:'Insp. cemento'};
      const action = chamber.type === 'septica' ? 'Construcción' : 'Instalación';
      rows.push(row(well ? labels[chamber.type] || chamber.label : action, chamber.price));
    }
    const work = pipes.length && rows.length ? lines(bold(heading),mono(...rows)) : '';
    const costs = pipes.length ? [] : [...rows];
    for (const pipe of pipes) costs.push(row(pipe.measure + ' m ' + pipe.surface, pipe.price));
    if (items.length > 1) costs.push(rule,row('Mano de obra',labor));
    costs.push(pending ? 'Traslado      a confirmar' : row('Traslado',travel));
    if (items.length === 1) costs.push(rule);
    const caption = pending ? 'SUBTOTAL' : bio && !well ? 'TOTAL' : 'TOTAL ESTIMADO';
    const price = lines(pipes.length ? bold('Cañerías') : bold(heading),mono(...costs),
      bold(caption + '  ' + money(total)), pending && note('Importe sin traslado.'));
    const payments = pending ? 'Efectivo · 50 % al iniciar y 50 % al finalizar.' :
      lines(bold('Efectivo · 50 % y 50 %'), mono(row('Al iniciar',advance),row('Al terminar',advance)));
    const scope = bio ? 'Materiales, equipo y disposición del efluente aparte.' : 'Materiales y equipos aparte.';
    const terms = network ? 'En CABA hay que verificar la red cloacal y la viabilidad de la obra.' :
      well ? 'Para un pozo habitual se estiman hasta 5 días hábiles.' : '';
    return {
      title:'Presupuesto provisorio',
      detail:blocks(work,price,lines(access,payments)),
      conditions:lines(note([scope,terms].filter(Boolean).join(' ')),note((date ? 'Ref. '+date+' · ' : '')+'A confirmar en obra.'))
    };
  }

  function surfaceQuote({work, dimensions, area, costs, date, kind}) {
    const pool = kind === 'pool';
    const [low, high, tiles] = costs;
    const scope = pool ? 'Materiales, reparaciones previas y traslado aparte.' :
      'Sin materiales, traslado, retiro ni preparación.';
    return {
      title:pool ? 'Piscina de hormigón' : 'Albañilería',
      detail:blocks(lines(work,dimensions,area),lines(bold('Mano de obra estimada'),
        mono(pool && 'Pintura',row('Desde',low),row('Hasta',high),rule,
          pool && 'O bien',pool && row('Venecitas',tiles)))),
      conditions:lines(note('Referencia de '+date+'.'),note(scope+' A confirmar en obra.'))
    };
  }

  function message({name,place,description,topic,estimate,date,coverage,water,guide,section,surface,details}) {
    const access = water ? 'Cobertura y traslado por agua a confirmar.' :
      coverage && 'Quisiera confirmar si llegan a mi localidad.';
    const quote = estimate ? sanitary(estimate,date,access) : surface ? surfaceQuote(surface) : null;
    const article = guide && topic === guide;
    const location = place?.replace(/, Capital Federal$/, ' (CABA)').replace(/, Provincia de Buenos Aires$/, ' (PBA)');
    const person = [name && bold(name),location].filter(Boolean).join(' · ');
    const header = lines(bold('WEC · ' + (quote?.title || section || 'Consulta')),person,
      !topic && !quote && !guide && mono(rule));
    const subject = !article && topic && lines(bold('Motivo'),details || topic,mono(rule));
    const source = guide && lines(bold('Artículo de WEC'),'«'+guide+'»',article && mono(rule));
    const request = quote ? 'Quisiera un presupuesto definitivo.' :
      article ? 'Quisiera coordinar una visita y pedir un presupuesto.' : 'Quisiera más información y un presupuesto.';
    const client = lines((description || article) && bold('Consulta'),description,request);
    return blocks(header,quote?.detail || subject,source,!estimate && access,client,quote?.conditions);
  }

  function url(href, text) {
    const target = new URL(href);
    target.searchParams.set('text',text);
    return target.href.replace(/\+/g,'%20');
  }

  function prepare(link, draft) {
    drafts.set(link,draft);
    link.dataset.topic = draft.topic;
    link.dataset.summary = draft.summary || '';
    link.href = url(link.href,message(draft));
  }

  return {message,money,url,prepare,read:link=>drafts.get(link) || {topic:link.dataset.topic}};
})();

if (typeof module !== 'undefined') module.exports = wecTicket;
