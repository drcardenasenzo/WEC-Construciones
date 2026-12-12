'use strict';
// Ejecutar con node scripts/test-quote.js sin instalar dependencias.
const assert = require('node:assert/strict');
const {calculate, message} = require('../assets/site.js');
const prices = require('../content/prices.json');
const fixed = {well:{price:600000,label:'4 metros'},chamber:{price:180000,label:'0,5 × 0,5 m'},
  pipes:[{meters:3.5,price:40000,label:'sobre tierra'},{meters:2,price:50000,label:'sobre cemento u otro piso'}],travel:null};
assert.equal(calculate(fixed).total,1020000);
assert.equal(calculate({...fixed,travel:150000}).total,1170000);
assert.equal(calculate({...fixed,travel:0}).lines.at(-1)[1],0);
assert.equal(calculate({...fixed,well:{price:0},chamber:{price:0},pipes:[],travel:1000}).total,0);
for (const meters of [NaN,Infinity,-3,2.55,1e25]) {
  assert.equal(calculate({...fixed,pipes:[{meters,price:40000}]}), null);
}
const areas = [prices.capital,...prices.provincia.map(area=>area.traslado)];
let tests=0;
for (const travel of areas) {
  for (const price of [0,...Object.values(prices.pozo)]) {
    for (const chamber of [0,...Object.values(prices.camara)]) {
      for (const meters of [0,0.1,3,10.5]) {
        const labor = price + chamber + meters*prices.metro.tierra + 2*prices.metro.cemento;
        const result = calculate({well:{price},chamber:{price:chamber},travel,
          pipes:[{meters,price:prices.metro.tierra},{meters:2,price:prices.metro.cemento}]});
        assert.equal(result.labor,labor);
        assert.equal(result.total,labor+travel);
        assert.equal(result.advance*2,result.total);
        tests++;
      }
    }
  }
}
const msg = message({place:'Moreno',estimate:calculate({...fixed,travel:0}),demo:true});
assert.match(msg,/provisorio \(valores de prueba\)/);
assert.match(msg,/1\.020\.000/);
assert.match(msg,/510\.000/);
assert.match(msg,/Materiales aparte/);
assert.match(msg,/Moreno/);
assert.doesNotMatch(message({place:'CABA',topic:'un biodigestor'}),/provisorio/);
console.log(tests + ' combinaciones verificadas, más casos de validación y mensajes.');
const {meters} = require('../assets/site.js');
for (const input of ['2,5','2.5']) assert.equal(meters(input),2.5);
for (const input of ['','-1','1,35','abc','0x4']) assert(Number.isNaN(meters(input)));
assert.equal(meters('',true),0);
