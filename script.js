'use strict';
const rows = window.STUDENTS;
const el = id => document.getElementById(id);
const money = n => '₹' + n.toLocaleString('en-IN');
const pct = n => n === null ? '—' : n.toFixed(1) + '%';
const rate = (a,b) => b ? 100*a/b : null;
const sum = (list,key) => list.reduce((s,r)=>s+r[key],0);
const status = r => r.fee_paid === r.fee_due ? 'Paid' : r.fee_paid === 0 ? 'Unpaid' : 'Partial';
const attendance = r => rate(r.classes_attended,r.classes_scheduled);
const monthLabel = m => new Date(m+'-01T00:00:00Z').toLocaleDateString('en',{month:'short',timeZone:'UTC'});
const unique = key => [...new Set(rows.map(r=>r[key]))].sort();
const keys = {centre:'centre',course:'course',month:'enrollment_month'};
for (const [id,key] of Object.entries(keys)) {
  for (const val of unique(key)) el(id).add(new Option(key==='enrollment_month'?monthLabel(val)+' '+val.slice(0,4):val,val));
}
let page = 1, current = [];
const pageSize = 8;
function filtered(){
  return rows.filter(r=>Object.entries(keys).every(([id,key])=>!el(id).value || r[key]===el(id).value)
    && (!el('status').value || status(r)===el('status').value));
}
function render(){
  current = filtered();
  const due=sum(current,'fee_due'), paid=sum(current,'fee_paid'), risk=current.filter(r=>attendance(r)<75);
  el('enrolments').textContent=current.length;
  el('collected').textContent=money(paid);
  el('outstanding').textContent=money(due-paid);
  el('collectionRate').textContent=pct(rate(paid,due))+' of fees due';
  el('pending').textContent=current.filter(r=>r.fee_paid<r.fee_due).length+' accounts pending';
  el('attendance').textContent=pct(rate(sum(current,'classes_attended'),sum(current,'classes_scheduled')));
  el('atRisk').textContent=risk.length+' students below 75%';
  renderCharts(); renderInsights(risk); renderTable();
}
function renderCharts(){
 const centres=unique('centre').filter(c=>!el('centre').value || el('centre').value===c).map(c=>{
    const list=current.filter(r=>r.centre===c);
    return {name:c, due:sum(list,'fee_due'), paid:sum(list,'fee_paid')};
 });
 const max=Math.max(1,...centres.map(c=>c.due));
 el('centreChart').innerHTML=centres.map(c=>'<div><div class="bar-label"><strong>'+c.name+'</strong><span>'+money(c.paid)+' / '+money(c.due)+'</span></div><div class="bar-track" role="img" aria-label="'+c.name+': '+money(c.paid)+' collected, '+money(c.due-c.paid)+' outstanding"><div class="bar-paid" style="width:'+100*c.paid/max+'%"></div><div class="bar-due" style="width:'+100*(c.due-c.paid)/max+'%"></div></div></div>').join('');
 const months=unique('enrollment_month').map(m=>({name:monthLabel(m),count:current.filter(r=>r.enrollment_month===m).length}));
 const maxCount=Math.max(1,...months.map(m=>m.count));
 el('monthChart').innerHTML=months.map(m=>'<div class="month-col"><span class="month-value">'+m.count+'</span><div class="month-bar" style="height:'+130*m.count/maxCount+'px"></div><span class="month-label">'+m.name+'</span></div>').join('');
}
function renderInsights(risk){
 if (!current.length){el('insights').innerHTML='<p>No records match the selected filters.</p>';return;}
 const groups=unique('centre').map(c=>{const list=current.filter(r=>r.centre===c);return {name:c,gap:sum(list,'fee_due')-sum(list,'fee_paid'),n:list.length,rate:rate(sum(list,'classes_attended'),sum(list,'classes_scheduled'))};}).filter(g=>g.n);
 const largest=[...groups].sort((a,b)=>b.gap-a.gap)[0], lowest=[...groups].sort((a,b)=>a.rate-b.rate)[0];
 el('insights').innerHTML='<div class="insight"><strong>Fee follow-up</strong>'+ (largest.gap?largest.name+' has the largest gap: '+money(largest.gap)+'.':'All selected fees are paid.')+'</div><div class="insight"><strong>Attendance review</strong>'+lowest.name+' has the lowest selected centre rate ('+pct(lowest.rate)+').</div><div class="insight"><strong>Student intervention</strong>'+risk.length+' students need attendance review (below 75%).</div>';
}
function searched(){const q=el('search').value.trim().toLowerCase();return current.filter(r=>r.student_id.toLowerCase().includes(q));}
function renderTable(){
 const list=searched(), pages=Math.max(1,Math.ceil(list.length/pageSize));
 page=Math.min(page,pages);
 el('recordCount').textContent=list.length+' matching records · '+current.length+' filtered enrolments';
 el('records').innerHTML=list.slice((page-1)*pageSize,page*pageSize).map(r=>'<tr><td>'+r.student_id+'</td><td>'+r.centre+'</td><td>'+r.course+'</td><td>'+r.enrollment_month+'</td><td>'+money(r.fee_due)+'</td><td>'+money(r.fee_paid)+'</td><td class="'+(attendance(r)<75?'risk':'')+'">'+pct(attendance(r))+'</td><td><span class="pill '+status(r).toLowerCase()+'">'+status(r)+'</span></td></tr>').join('') || '<tr><td colspan="8" class="empty">No matching student records.</td></tr>';
 el('pageInfo').textContent='Page '+page+' of '+pages;
 el('prev').disabled=page===1;
 el('next').disabled=page===pages;
}
for (const id of [...Object.keys(keys),'status']) el(id).addEventListener('change',()=>{page=1;render();});
el('search').addEventListener('input',()=>{page=1;renderTable();});
el('prev').onclick=()=>{page--;renderTable();};
el('next').onclick=()=>{page++;renderTable();};
el('reset').onclick=()=>{for(const id of [...Object.keys(keys),'status','search'])el(id).value='';page=1;render();};
el('export').onclick=()=>{
 const fields=Object.keys(rows[0]);
 const list=searched();
 const csv=[fields.join(',')+',payment_status,attendance_pct',...list.map(r=>fields.map(k=>r[k]).join(',')+','+status(r)+','+attendance(r).toFixed(2))].join('\r\n');
 const url=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8'}));
 const a=document.createElement('a');a.href=url;a.download='student_mis_export.csv';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
};
render();
