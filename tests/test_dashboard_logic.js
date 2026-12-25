/* Run without a browser: node tests/test_dashboard_logic.js */
const assert = require('node:assert/strict');
const vm = require('node:vm');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname,'..');
const elements = new Map();
function element(id) {
  if (!elements.has(id)) elements.set(id,{value:'',innerHTML:'',textContent:'',disabled:false,
    add(){},addEventListener(event,fn){this[event]=fn;}});
  return elements.get(id);
}
const context=vm.createContext({window:{},document:{getElementById:element},Option:class{},console});
vm.runInContext(fs.readFileSync(path.join(root,'data/students.js'),'utf8'),context);
vm.runInContext(fs.readFileSync(path.join(root,'script.js'),'utf8'),context);
assert.equal(element('enrolments').textContent,240);
assert.equal(element('collected').textContent,'₹43,98,000');
assert.equal(element('outstanding').textContent,'₹17,18,000');
element('centre').value='Delhi';element('centre').change();
assert.equal(element('enrolments').textContent,51);
element('status').value='Unpaid';element('status').change();
assert.equal(vm.runInContext('current.every(r=>r.fee_paid===0 && r.centre==="Delhi")',context),true);
element('reset').onclick();
element('search').value='S0001';element('search').input();
assert.equal(vm.runInContext('searched().length',context),1);
element('reset').onclick();element('next').onclick();
assert.equal(element('pageInfo').textContent,'Page 2 of 30');
console.log('Dashboard logic checks passed (browser-independent).');
