const assert = require('node:assert/strict');
const surface = require('../assets/albanileria/albanileria.js');

for (const [x,y,area] of [
  ['3,5','2.60',9.1], ['1,15','0,07',0.0805], [' 5 ','.25',1.25],
  ['3,33','2,22',7.3926], [',01','0,01',0.0001], ['9999.99','1',9999.99],
]) {
  const result = surface(x,y);
  assert.equal(result.area,area);
  assert.deepEqual(surface(y,x),{width:result.height,height:result.width,area});
}
for (const value of ['', ' ', '0', '00,00', '-2', '+1', '2,', '1.2.3', '1,234', '1e2', '1m', '10000', 'Infinity']) {
  assert.equal(surface(value,'1'),null);
  assert.equal(surface('1',value),null);
}
console.log('OK: superficies, coma y punto decimal, límites y medidas incompletas.');
const {laborRange}=surface;
for (const range of Object.values(require('../content/prices.json').albanileria)) {
  assert.deepEqual(laborRange(10,range),range.map(v=>10*v));
  for (const area of [NaN,Infinity,0,-1,0.001,501]) assert.equal(laborRange(area,range),null);
}
for (const values of [[10,1],[0,5],[1,NaN],[],undefined]) assert.equal(laborRange(40,values),null);
assert.deepEqual(laborRange(9.1,[29600,39900]),[269360,363090]);
// 1,005 × 39.900 termina en medio peso y debe redondearse a 40.100.
assert.deepEqual(laborRange(surface('1,50','0,67').area,[29600,39900]),[29748,40100]);
assert.deepEqual(laborRange(1.001,[21500,28000]),[21522,28028]);
console.log('OK: rangos de mano de obra de albañilería.');
