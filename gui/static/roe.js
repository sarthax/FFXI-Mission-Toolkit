(function(){
var D=null,tab='next',Q='',F='',open={},PAGE=300;
var $=function(i){return document.getElementById(i);};
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function jget(u){return fetch(u).then(function(r){return r.json().then(function(j){if(!r.ok)throw new Error(j.detail||r.status);return j;});});}
function jpost(u,b){return fetch(u,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}).then(function(r){return r.json().then(function(j){if(!r.ok)throw new Error(j.detail||r.status);return j;});});}
var SC={untested:'#888',pass:'#1e9e6a',partial:'#d68910',fail:'#c0392b',blocked:'#8e44ad',not_built:'#566573'};
var SL={untested:'untested',pass:'pass',partial:'partial',fail:'fail',blocked:'blocked',not_built:'not built'};
function chip(s,n){return '<span class="chip" style="border-color:'+SC[s]+';color:'+SC[s]+'">'+SL[s]+(n==null?'':' '+n)+'</span>';}
function mark(r){return '<select class="rs" style="color:'+SC[r.status]+'">'+D.states.map(function(s){return '<option value="'+s+'"'+(s===r.status?' selected':'')+'>'+SL[s]+'</option>';}).join('')+'</select> <input class="rn" placeholder="note" value="'+esc(r.note)+'" size="28"> <button type="button" class="rb">Save</button> <span class="muted rm">'+esc(r.updated)+'</span>';}
function load(){return jget('/domains/roe/overview.json').then(function(d){D=d;draw();}).catch(function(e){$('roe-sum').innerHTML='<b style="color:#c0392b">'+esc(e.message)+'</b>';});}
function match(r,text){return (!F||r.status===F)&&(!Q||text.toLowerCase().indexOf(Q.toLowerCase())>=0);}
function counts(c){return D.states.filter(function(s){return c[s];}).map(function(s){return chip(s,c[s]);}).join(' ');}
var CATS=['Tutorial','Combat (Wide Area)','Combat (Region)','Fishing','Crafting','Harvesting','Content','Achievements','Unity',"Vana'versary",'Other','Limited-time Challenges','Unsorted'];
var SEL=null;
function tally(rows){var c={};rows.forEach(function(r){c[r.status]=(c[r.status]||0)+1;});return c;}
function group(rows,fn){var o={},keys=[];rows.forEach(function(r){var k=fn(r);if(!o[k]){o[k]=[];keys.push(k);}o[k].push(r);});return keys.map(function(k){return [k,o[k]];});}
/* A collapsed section: summary line now, contents rendered only when open. */
var lazy={};
function section(id,title,summary,body,depth){
 var isOpen=!!open[id]||(!!(Q||F)&&depth<1);
 lazy[id]=body;
 return '<details class="rsec" data-t="'+esc(id)+'"'+(isOpen?' open':'')+' style="margin:4px 0 4px '+(depth*14)+'px"><summary><b>'+esc(title)+'</b> '+summary+'</summary><div class="rsb">'+(isOpen?body():'')+'</div></details>';
}
function summary(rows){return '<span class="muted">'+rows.length+'</span> '+counts(tally(rows));}
function draw(){
 var y=window.scrollY;lazy={};
 $('roe-sum').innerHTML='<div>Test steps: '+counts(D.counts.steps)+'</div><div>Objectives: '+counts(D.counts.objectives)+'</div><div>Sparks rewards: '+counts(D.counts.rewards)+'</div><div class="muted">Catalog built '+esc(D.generated||'never')+'.</div>';
 var T=[['next','Pick up here'],['flow','Quest flow'],['tests','Tests'],['npcs','NPCs'],['objectives','Objectives'],['rewards','Sparks exchange']];
 $('roe-tabs').innerHTML=T.map(function(t){return '<button type="button" class="chip rt" data-t="'+t[0]+'" style="color:inherit;background:transparent;'+(tab===t[0]?'font-weight:700;outline:2px solid currentColor':'')+'">'+t[1]+'</button>';}).join(' ');
 $('roe-filter').style.display=(tab==='next'||tab==='flow')?'none':'';
 $('roe-body').innerHTML=({next:nextV,flow:flowV,tests:testsV,npcs:npcsV,objectives:objectivesV,rewards:rewardsV})[tab]();
 wire($('roe-body'));
 document.querySelectorAll('.rt').forEach(function(b){b.onclick=function(){tab=b.dataset.t;draw();};});
 window.scrollTo(0,y);
}
function stepRows(steps){return steps.map(function(s){return '<tr data-key="'+esc(s.key)+'"><td>'+esc(s.text)+'</td><td>'+mark(s)+'</td></tr>';}).join('');}
function testBlock(t,steps,prefix){
 var done=t.steps.filter(function(s){return s.status==='pass';}).length;
 return section((prefix||'t:')+t.id,t.title,chip(t.status)+' <span class="muted">'+done+'/'+t.steps.length+' passed'+(t.objectives.length?' &middot; objective '+t.objectives.join(', '):'')+'</span>',function(){return '<table class="grid"><tr><th>Step</th><th>Result</th></tr>'+stepRows(steps)+'</table>';},1);
}
function testGroups(tests,prefix,pick){
 return group(tests,function(t){return t.group;}).map(function(g){
  var all=[];g[1].forEach(function(t){all=all.concat(pick(t));});
  return section(prefix+g[0],g[0],'<span class="muted">'+g[1].length+' tests</span> '+counts(tally(all)),function(){return g[1].map(function(t){return testBlock(t,pick(t),prefix);}).join('');},0);
 }).join('');
}
function nextV(){
 var h='<h4>Resume notes</h4><ul>'+D.log.slice().reverse().map(function(l){return '<li><span class="mono">'+esc(l.date)+'</span> '+esc(l.text)+'</li>';}).join('')+'</ul><div><input id="roe-note" placeholder="where to pick up next" size="80"> <button type="button" id="roe-add">Add note</button></div>';
 var left=function(t){return t.steps.filter(function(x){return x.status!=='pass'&&x.status!=='not_built';});};
 return h+'<h4>Built and not yet passed</h4>'+testGroups(D.tests.filter(function(t){return t.built&&left(t).length;}),'n:',left);
}
function testsV(){
 var pick=function(t){return t.steps.filter(function(x){return match(x,t.group+' '+t.title+' '+x.text);});};
 return testGroups(D.tests.filter(function(t){return pick(t).length;}),'t:',pick)||'<p class="muted">Nothing matches.</p>';
}
function flowV(){
 var W=178,H=54,GX=34,GY=12,cols={},pos={},maxR=0;
 D.quests.forEach(function(q){(cols[q.col]=cols[q.col]||[]).push(q);});
 for(var c in cols)maxR=Math.max(maxR,cols[c].length);
 var height=maxR*(H+GY)+GY,n=Object.keys(cols).length;
 D.quests.forEach(function(q){var list=cols[q.col],i=list.indexOf(q);pos[q.id]={x:q.col*(W+GX)+4,y:GY+i*(H+GY)};});
 var s='<svg width="'+(n*(W+GX))+'" height="'+height+'" viewBox="0 0 '+(n*(W+GX))+' '+height+'" font-size="11">';
 D.quests.forEach(function(q){q.after.forEach(function(a){
  if(q.col===7)return;
  var f=pos[a],t=pos[q.id],x1=f.x+W,y1=f.y+H/2,x2=t.x,y2=t.y+H/2,m=x1+GX/2;
  s+='<path d="M'+x1+' '+y1+' H'+m+' V'+y2+' H'+x2+'" fill="none" stroke="#8888" stroke-width="1.5"/>';
 });});
 D.quests.forEach(function(q){
  var p=pos[q.id],name=q.name.length>28?q.name.slice(0,27)+'\u2026':q.name,need=q.needs.length>31?q.needs.slice(0,30)+'\u2026':q.needs;
  s+='<g class="rq" data-q="'+q.id+'" style="cursor:pointer"><title>'+esc(q.name+' | needs: '+q.needs+(q.reward?' | reward: '+q.reward:''))+'</title><rect x="'+p.x+'" y="'+p.y+'" width="'+W+'" height="'+H+'" rx="7" fill="'+SC[q.status]+'" fill-opacity="0.14" stroke="'+SC[q.status]+'" stroke-width="'+(SEL===q.id?3.5:1.5)+'"'+(q.status==='not_built'?' stroke-dasharray="5 3"':'')+'/><text x="'+(p.x+8)+'" y="'+(p.y+16)+'" fill="currentColor" font-weight="700">'+esc(name)+(q.repeatable?' \u21bb':'')+'</text><text x="'+(p.x+8)+'" y="'+(p.y+31)+'" fill="currentColor" opacity="0.75">'+esc(need)+'</text><text x="'+(p.x+8)+'" y="'+(p.y+46)+'" fill="'+SC[q.status]+'">'+SL[q.status]+' \u00b7 '+q.passed+'/'+q.total+'</text></g>';
 });
 s+='</svg>';
 var h='<p class="muted">Left to right is quest order; click a box to record its steps. Dashed = not built. The last two columns all follow To Kill Mocking Birds. Order and requirements come from FFXIclopedia and are not yet confirmed in game.</p><div style="overflow-x:auto">'+s+'</div>';
 var q=D.quests.filter(function(x){return x.id===SEL;})[0];
 if(q){
  h+='<div style="border:1px solid var(--border,#444);border-radius:8px;padding:10px;margin-top:10px"><b>'+esc(q.name)+'</b> '+chip(q.status)+'<div class="muted">Needs: '+esc(q.needs)+(q.reward?' &middot; Reward: '+esc(q.reward):'')+' &middot; Source: '+esc(q.source)+'</div>';
  h+=D.tests.filter(function(t){return q.tests.indexOf(t.id)>=0;}).map(function(t){open['f:'+t.id]=open['f:'+t.id]!==false;return testBlock(t,t.steps,'f:');}).join('')+'</div>';
 }
 return h;
}
function npcTable(rows){return '<table class="grid"><tr><th>NPC</th><th>Zone</th><th>Id</th><th>Events</th><th>Role</th><th>Result</th></tr>'+rows.map(function(n){return '<tr data-key="'+n.key+'"><td><b>'+esc(n.name)+'</b><div class="muted">'+esc(n.built?'':'not built')+'</div></td><td>'+esc(n.zone)+'</td><td class="mono">'+esc(n.npcid)+'</td><td class="mono">'+esc(n.events)+'</td><td>'+esc(n.role)+'</td><td>'+mark(n)+'</td></tr>';}).join('')+'</table>';}
function npcsV(){
 var rows=D.npcs.filter(function(n){return match(n,n.name+' '+n.zone+' '+n.role);});
 return group(rows,function(n){return n.group;}).map(function(g){return section('p:'+g[0],g[0],summary(g[1]),function(){return npcTable(g[1]);},0);}).join('')||'<p class="muted">Nothing matches.</p>';
}
function capped(rows){return rows.length>PAGE?'<p class="muted">Showing '+PAGE+' of '+rows.length+'. Filter to narrow the list.</p>':'';}
function objTable(rows){return capped(rows)+'<table class="grid"><tr><th>Id</th><th>Objective</th><th>Goal</th><th>Sparks</th><th>Exp</th><th>Repeat</th><th>Result</th></tr>'+rows.slice(0,PAGE).map(function(o){return '<tr data-key="'+o.key+'"><td class="mono">'+o.id+'</td><td>'+esc(o.name)+(o.category_source==='name'?' <span class="muted" title="category guessed from the name">(?)</span>':'')+'</td><td>'+o.goal+'</td><td>'+o.sparks+'</td><td>'+o.exp+'</td><td>'+(o.repeatable?'yes':'')+'</td><td>'+mark(o)+'</td></tr>';}).join('')+'</table>';}
function objectivesV(){
 var rows=D.objectives.filter(function(o){return match(o,o.id+' '+o.name+' '+o.category+' '+o.section);});
 return CATS.map(function(c){
  var r=rows.filter(function(o){return o.category===c;});if(!r.length)return '';
  return section('o:'+c,c,summary(r),function(){
   var g=group(r,function(o){return o.section||'No section';});
   if(g.length===1)return objTable(r);
   return g.map(function(x){return section('o:'+c+'|'+x[0],x[0],summary(x[1]),function(){return objTable(x[1]);},1);}).join('');
  },0);
 }).join('')||'<p class="muted">Nothing matches.</p>';
}
function rewardTable(rows){return capped(rows)+'<table class="grid"><tr><th>Line</th><th>Item id</th><th>Item</th><th>Cost</th><th>Stack</th><th>Result</th></tr>'+rows.slice(0,PAGE).map(function(r){return '<tr data-key="'+r.key+'"><td>'+r.line+'</td><td class="mono">'+r.item+'</td><td>'+esc(r.name)+'</td><td>'+r.cost+'</td><td>'+r.stack+'</td><td>'+mark(r)+'</td></tr>';}).join('')+'</table>';}
function rewardsV(){
 var rows=D.rewards.filter(function(r){return match(r,r.item+' '+r.name+' '+r.page_name);});
 return group(rows,function(r){return 'Page '+r.page+(r.page_name?': '+r.page_name:'');}).map(function(g){return section('r:'+g[0],g[0],summary(g[1]),function(){return rewardTable(g[1]);},0);}).join('')||'<p class="muted">Nothing matches.</p>';
}
function wire(root){
 root.querySelectorAll('details.rsec').forEach(function(d){if(d.dataset.w)return;d.dataset.w=1;d.addEventListener('toggle',function(){
  open[d.dataset.t]=d.open;var b=d.querySelector(':scope > .rsb');
  if(d.open&&!b.innerHTML){b.innerHTML=lazy[d.dataset.t]();wire(b);}
 });});
 root.querySelectorAll('.rq').forEach(function(g){g.onclick=function(){SEL=g.getAttribute('data-q');draw();};});
 var a=root.querySelector('#roe-add');if(a)a.onclick=function(){jpost('/domains/roe/log',{text:$('roe-note').value}).then(load).catch(function(e){alert(e.message);});};
 root.querySelectorAll('.rb').forEach(function(b){b.onclick=function(){var tr=b.closest('tr'),m=tr.querySelector('.rm');
  jpost('/domains/roe/mark',{key:tr.dataset.key,status:tr.querySelector('.rs').value,note:tr.querySelector('.rn').value}).then(load).catch(function(e){m.textContent=e.message;m.style.color='#c0392b';});};});
}
$('roe-q').oninput=function(){Q=this.value;draw();};
$('roe-f').onchange=function(){F=this.value;draw();};
load();
})();
