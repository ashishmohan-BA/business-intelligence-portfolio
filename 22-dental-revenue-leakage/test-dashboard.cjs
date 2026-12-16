// Tests the exact generated script without browser dependencies.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const html = fs.readFileSync(process.argv[2] || path.join(__dirname,'reports','dashboard.html'),'utf8');
class Element {
  constructor() { this.children=[]; this.value=''; this.textContent=''; this.handlers={}; }
  append(...items) { this.children.push(...items); }
  replaceChildren(...items) { this.children=items; }
  insertRow() { const r=new Element();this.append(r);return r; }
  insertCell() { return this.insertRow(); }
  setAttribute() {}
  add(x) { this.append(x); }
  addEventListener(event,fn) { this.handlers[event]=fn; }
}
const elements={};
const element=id=>elements[id] || (elements[id]=new Element());
element('basis').value='published';
element('payload').textContent=html.match(/id="payload">([\s\S]*?)<\/script>/)[1];
const document={getElementById:element, createElement:()=>new Element()};
function Option(label,value){this.label=label;this.value=value;}
function words(x){return typeof x==='string'?x:[x.textContent,...x.children.map(words)].join(' ');}
function select(id,value){const e=element(id);e.value=value;e.handlers.change();}
vm.runInNewContext(html.match(/<script>\s*([\s\S]*?)<\/script>/)[1],{document,Option});
assert.match(words(element('cards')),/196,018/);
assert.match(words(element('blocks')),/Sun 18:00/);
assert.match(words(element('bench')),/\$25\.48/);
select('basis','distinct source rows');
assert.match(words(element('cards')),/156,613/);
select('month','2019-01');
select('weekday','0');
assert.doesNotMatch(words(element('cards')),/156,613/);
const before=words(element('cards'));
select('code','D0601');
assert.match(words(element('bench')),/\$0\.00/);
assert.equal(words(element('cards')),before);
select('code','unavailable');
assert.match(words(element('bench')),/Not published/);
console.log('Dashboard checks passed: totals, ranking, sensitivity, filters, zero vs. missing and independent payment data');
