"use strict";
const $ = id => document.getElementById(id);
const esc = s => String(s ?? "").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const colors = ["#344d39","#987326","#c5500d","#276a85","#73468e"];
const names = {
  "Short passes":"Passaggi corti","Short passes accurate, %":"Precisione passaggi corti",
  "Long passes accurate, %":"Precisione lanci lunghi","Progressive open passes":"Passaggi progressivi senza pressione",
  "Lost balls after passes":"Palloni persi dopo passaggio","Progressive passes accurate, %":"Precisione passaggi progressivi",
  "Passes forward to the final third":"Passaggi in avanti in trequarti","Passes forward to the final third accurate, %":"Precisione in avanti in trequarti",
  "Final third entries through pass":"Ingressi in trequarti con passaggio","Tackles successful, %":"Contrasti riusciti",
  "Ball recoveries in opponent's half":"Recuperi nella metà avversaria","Mistakes leading to chances":"Errori che portano a occasioni",
  "Mistakes leading to goals":"Errori che portano a gol","Lost balls in own half":"Palloni persi nella propria metà",
  "Challenges":"Duelli","Actions successful, %":"Azioni riuscite","Bad ball control":"Controlli sbagliati",
  "Individual ball losses":"Perdite individuali","Key passes accurate, %":"Precisione passaggi chiave",
  "Passes for a shot":"Passaggi per il tiro","Carry":"Conduzioni","Final third entries through carry":"Ingressi in trequarti in conduzione",
  "Dribbling in the final third":"Dribbling in trequarti","Dribbling in the final third successful, %":"Dribbling riusciti in trequarti",
  "Crosses accurate, %":"Precisione cross","Passes into the penalty box accurate, %":"Precisione passaggi in area",
  "Shots from the penalty area":"Tiri da dentro area","Shots on target, %":"Precisione al tiro",
  "Shots on target from the penalty area, %":"Precisione da dentro area","Attacking challenges won, %":"Duelli offensivi vinti",
  "Fouls suffered":"Falli subiti","Shots from outside the penalty area":"Tiri da fuori area",
  "Open passes received":"Passaggi ricevuti senza pressione","Open passes received in the central third":"Ricezioni libere nel terzo centrale",
  "Open passes received in the final third":"Ricezioni libere in trequarti","Open passes received in the opponent's box":"Ricezioni libere in area",
  "Long open passes received":"Lanci ricevuti senza pressione","Super long open passes received":"Lanci molto lunghi ricevuti senza pressione",
  "xGPS (xG per shot)":"xG per tiro","xGC (xG conversion)":"Conversione xG",
  "Passes":"Passaggi","Passes accurate, %":"Precisione passaggi","Progressive passes":"Passaggi progressivi",
  "Long passes":"Lanci lunghi","Defensive challenges":"Duelli difensivi","Defensive challenges won, %":"Duelli difensivi vinti",
  "Interceptions":"Intercetti","Ball recoveries":"Recuperi","Tackles":"Contrasti","Air challenges":"Duelli aerei",
  "Air challenges won, %":"Duelli aerei vinti","Goals":"Gol","Shots":"Tiri","Shots on target":"Tiri in porta",
  "Key passes":"Passaggi chiave","Passes into the penalty box":"Passaggi in area","Crosses":"Cross",
  "Dribbles":"Dribbling","Dribbles successful, %":"Dribbling riusciti","Height":"Altezza",
  "xG (expected goals)":"xG","Lost balls":"Palloni persi","Chances created":"Occasioni create",
  "Attacking challenges":"Duelli offensivi","Actions in opponent's box":"Azioni in area",
  "Final third entries":"Ingressi in trequarti","Challenges won, %":"Duelli vinti"
};
const title = k => names[k] || k;
const bundles = [
  ["Costruzione","Passes","Passes accurate, %","Progressive passes"],
  ["Difesa","Defensive challenges won, %","Interceptions","Ball recoveries"],
  ["Finalizzazione","Shots","xG (expected goals)","Goals"],
  ["Rifinitura","Key passes","Passes into the penalty box","xA"],
  ["Uno contro uno","Dribbles","Dribbles successful, %","Attacking challenges"]
];
let rows=[], metrics={}, keys=[], ranges={}, rules=[], pins=[], target, automatic=false, turn=0, results=[], charts=[];
const fmt = (v,k) => v==null ? "n.d." : v.toLocaleString("it-IT",{maximumFractionDigits:4})+(metrics[k]?.pct?"%":k==="Height"?" cm":"");
const label = r => r.Player+" · "+r.Team;
const passes = (r,f) => r[f.k]!=null && (f.low ? r[f.k]<=f.v : r[f.k]>=f.v);
const op = f => f.low ? "≤" : "≥";
const color = i => colors[i%colors.length];
const count = n => n.toLocaleString("it-IT");
function defaults(k){
  const a=ranges[k], low=metrics[k].low;
  return {k,low,v:a[Math.round((a.length-1)*(low ? .4 : .6))]};
}
function setup(data){
  rows=data.rows;metrics=data.metrics;
  keys=Object.keys(metrics).sort((a,b)=>title(a).localeCompare(title(b)));
  ranges=Object.fromEntries(keys.map(k=>[k,rows.map(r=>r[k]).filter(Number.isFinite).sort((a,b)=>a-b)]));
  $("context").textContent=[data.season,data.role,count(rows.length)+" giocatori"].join("  ·  ");
  const pairs=bundles.map(([name,...ks])=>[name,...ks.filter(k=>metrics[k])]).filter(p=>p.length>2);
  if(["Punta","Attaccante","Ala","Trequartista"].includes(data.role))pairs.push(...pairs.splice(0,2));
  $("pairs").replaceChildren();
  pairs.forEach(([name,...ks])=>{
    const b=document.createElement("button");b.className="pair";
    b.innerHTML=`<div class="eyebrow">${name}</div>`+ks.map((k,i)=>`<span><i style="color:${color(i)}">●</i>  ${esc(title(k))}</span>`).join("")+"<b>Usa combinazione</b>";
    b.onclick=()=>{rules=ks.map(defaults);render()};$("pairs").append(b);
  });
  rules=(pairs[0]?.slice(1,3)||keys.slice(0,2)).map(defaults);
  pins=[];target=null;turn=0;automatic=false;
  $("query").value="";$("suggest").replaceChildren();
  render();
}

// Select a restrictive observed threshold at each step. Missing data alone
// must never make the target unique.
function findChain(player,variant){
  let pool=rows, chain=[];
  while(pool.length>1){
    const choices=[];
    for(const k of keys){
      if(player[k]==null || k==="Height" || chain.some(f=>f.k===k))continue;
      const f={k,v:player[k],low:metrics[k].low};
      const valid=pool.filter(r=>r[k]!=null);
      if(valid.length<pool.length*.8)continue;
      const hit=valid.filter(r=>passes(r,f));
      if(hit.length<valid.length)choices.push({...f,score:hit.length+pool.length-valid.length,hit});
    }
    if(!choices.length)break;
    choices.sort((a,b)=>a.score-b.score || a.hit.length-b.hit.length);
    const choice=choices[chain.length ? 0 : variant%choices.length];
    chain.push({k:choice.k,low:choice.low,v:choice.v});
    pool=choice.hit;
  }
  return chain;
}

function chart(canvas,pool,f,i){
  const width=canvas.clientWidth,height=canvas.clientHeight,ratio=Math.min(devicePixelRatio||1,2);
  if(!width)return;
  canvas.width=width*ratio;canvas.height=height*ratio;
  const c=canvas.getContext("2d");c.scale(ratio,ratio);
  const a=ranges[f.k],left=a[0],right=a[a.length-1];
  const x=v=>9+(width-18)*(v-left)/(right-left);
  const mid=height/2,cut=x(f.v),bins=Math.max(26,Math.round(width/6));
  const stacks=Array.from({length:bins},()=>[]);
  for(const r of pool)if(r[f.k]!=null)stacks[Math.round((bins-1)*(r[f.k]-left)/(right-left))].push(r);
  const density=stacks.map((_,b)=>stacks.reduce((acc,s,j)=>acc+s.length*Math.exp(-.5*((b-j)/1.9)**2),0));
  const peak=Math.max(1,...density);
  const envelope=b=>Math.sqrt(density[b]/peak)*(mid-16);
  c.beginPath();
  for(const side of [1,-1])for(let n=0;n<bins;n++){
    const b=side===1?n:bins-1-n;
    c.lineTo(9+(width-18)*b/(bins-1),mid+side*envelope(b));
  }
  c.closePath();c.fillStyle="#e1e3df";c.fill();
  c.save();c.clip();c.fillStyle=color(i)+"33";c.fillRect(f.low?0:cut,0,f.low?cut:width-cut,height);c.restore();
  const dots=[];
  stacks.forEach((s,b)=>s.forEach((r,j)=>{
    const y=mid+((j+.5)/s.length-.5)*Math.min(1.7*envelope(b),s.length*6);
    dots.push({r,x:x(r[f.k]),y,pass:passes(r,f),pin:pins.includes(r)});
  }));
  dots.sort((a,b)=>Number(a.pin)-Number(b.pin)||Number(a.pass)-Number(b.pass));
  c.strokeStyle=color(i);c.lineWidth=2.5;c.beginPath();c.moveTo(cut,4);c.lineTo(cut,height-4);c.stroke();
  for(const d of dots){
    const hue=[...String(d.r.League)].reduce((h,ch)=>(h*31+ch.charCodeAt(0))%360,0);
    c.beginPath();c.arc(d.x,d.y,d.pin?6:width<450?2.1:2.9,0,Math.PI*2);
    c.fillStyle=d.pin?"#fff":d.pass?`hsla(${hue},65%,46%,.28)`:"#b7bbb6";c.fill();
    c.strokeStyle=d.pin?"#111":d.pass?`hsla(${hue},65%,36%,.9)`:"#a1a7a1";
    c.lineWidth=d.pin?2.5:d.pass?1.4:.6;c.stroke();
  }
  const nearest=e=>{
    const box=canvas.getBoundingClientRect();let best=11,found;
    for(const d of dots){
      const dist=Math.hypot(d.x-e.clientX+box.left,d.y-e.clientY+box.top);
      if(dist<=best){found=d.r;best=dist}
    }
    return found;
  };
  canvas.onpointermove=e=>{
    const r=nearest(e),tip=$("tip");tip.hidden=!r;
    if(r){tip.textContent=label(r)+" · "+fmt(r[f.k],f.k);tip.style.left=Math.max(0,Math.min(innerWidth-222,e.clientX+10))+"px";tip.style.top=Math.max(0,e.clientY-65)+"px"}
  };
  canvas.onpointerleave=()=>$("tip").hidden=true;
  canvas.onclick=e=>{const r=nearest(e);if(r)profile(r)};
}

function makeStep(f,i){
  const step=document.createElement("article");
  step.className="step";step.style.setProperty("--accent",color(i));
  step.innerHTML=`<div class="row"><strong class="eyebrow">Filtro ${i+1}</strong><span class="count"></span><button class="remove" aria-label="Rimuovi filtro ${i+1}">×</button></div>
  <div class="controls"><select aria-label="Metrica ${i+1}"></select>
  <div class="adjust"><button class="op" title="Inverti soglia" aria-label="Inverti soglia">${op(f)}</button><button class="minus" aria-label="Riduci soglia">−</button><output></output><button class="plus" aria-label="Aumenta soglia">+</button></div></div>
  <canvas></canvas><input type="range" aria-label="Soglia ${esc(title(f.k))}"><div class="axis"></div><div class="info"></div>`;
  const q=s=>step.querySelector(s), select=q("select"), slider=q("input");
  keys.filter(k=>k===f.k||!rules.some(v=>v.k===k)).forEach(k=>select.add(new Option(title(k),k,false,k===f.k)));
  select.onchange=()=>{rules[i]=defaults(select.value);render()};
  q(".remove").onclick=()=>{rules.splice(i,1);render()};
  q(".op").onclick=()=>{f.low=!f.low;q(".op").textContent=op(f);update()};
  const a=ranges[f.k],values=[...new Set(a)];
  slider.min=a[0];slider.max=a[a.length-1];slider.step="any";slider.value=f.v;
  function set(v){f.v=v;slider.value=v;update()}
  slider.oninput=()=>set(Number(Number(slider.value).toFixed(4)));
  q(".minus").onclick=()=>set(values.filter(v=>v<f.v).pop()??values[0]);
  q(".plus").onclick=()=>set(values.find(v=>v>f.v)??values[values.length-1]);
  q(".axis").innerHTML=`<span>${fmt(a[0],f.k)}</span><span>${esc(title(f.k))}</span><span>${fmt(a[a.length-1],f.k)}</span>`;
  $("steps").append(step);
}
function update(){
  let pool=rows;charts=[];
  rules.forEach((f,i)=>{
    const step=$("steps").children[i],q=s=>step.querySelector(s);
    const before=pool,missing=before.filter(r=>r[f.k]==null).length;
    pool=before.filter(r=>passes(r,f));
    q(".count").innerHTML=`<b>${count(pool.length)}</b> su ${count(before.length)}`;
    q("output").textContent=fmt(f.v,f.k);
    q("input").setAttribute("aria-valuetext",fmt(f.v,f.k));
    const a=ranges[f.k];q(".minus").disabled=f.v<=a[0];q(".plus").disabled=f.v>=a[a.length-1];
    const canvas=q("canvas");
    charts.push(()=>chart(canvas,before,f,i));
    const info=pins.map(r=>r.Player+" · "+fmt(r[f.k],f.k)+" "+(!before.includes(r)?"già escluso":passes(r,f)?"✓":"×"));
    if(missing)info.unshift(missing+" senza dato");
    q(".info").textContent=info.join("   /   ");
  });
  charts.forEach(draw=>draw());
  $("summary").textContent=count(pool.length)+" su "+count(rows.length)+" candidati";
  showResults(pool);
}
function autoView(){
  charts=[];
  const root=$("automatic");
  if(!target){root.innerHTML="<p>Scegli un nome dalla ricerca per iniziare.</p>";showResults(rows);return}
  const chain=findChain(target,turn);
  let pool=rows,route=[rows.length];
  root.innerHTML=chain.map((f,i)=>{
    const n=pool.length,missing=pool.filter(r=>r[f.k]==null).length;
    pool=pool.filter(r=>passes(r,f));route.push(pool.length);
    return `<div class="stage" style="--accent:${color(i)}"><b class="eyebrow">Filtro ${i+1}</b><h2>${esc(title(f.k))} ${op(f)} ${fmt(f.v,f.k)}</h2><small>${count(pool.length)} su ${count(n)}${missing?" · "+missing+" senza dato":""}</small></div>`;
  }).join("")+`<div class="avatar">${esc(target.Player.split(" ").map(w=>w[0]).slice(0,2).join(""))}</div>
    <h2>${esc(target.Player)}</h2><small>${esc(target.Team)} · ${esc(target.Position)}</small>
    <div class="route">${pool.length===1 && rows.length>1?"Profilo unico nel campione":"Candidati rimasti"} · ${route.map(count).join(" → ")}</div>
    <button class="link" id="detail">Vedi profilo</button>
    <div class="actions"><button id="retry">↻ Altra combinazione</button><button id="edit">Modifica filtri</button></div>`;
  $("detail").onclick=()=>profile(target);
  $("retry").onclick=()=>{turn++;autoView()};
  $("edit").onclick=()=>{rules=chain;automatic=false;if(!pins.includes(target))pins=[target,...pins].slice(0,4);render()};
  $("retry").disabled=!chain.length;$("edit").disabled=!chain.length;
  showResults(pool);
}
function showResults(pool){
  results=pool;
  const root=$("results");
  root.innerHTML=`<div class="row"><h2>${count(pool.length)} ${pool.length===1?"giocatore":"giocatori"}</h2><small>Minuti ↓</small></div><div class="list"></div>`;
  const list=root.querySelector(".list");
  if(!pool.length){list.textContent="Nessun risultato. Allarga una soglia o rimuovi un filtro.";return}
  let shown=0;
  function more(){
    const next=pool.slice(shown,shown+40);
    next.forEach(r=>{
      const b=document.createElement("button");b.className="person";
      b.innerHTML=`<span>${pins.includes(r)?"◆ ":""}${esc(r.Player)}<small>${esc(r.Team)} · ${esc(r.League)}</small></span><span>${count(r["Minutes played"])}′<small>${esc(r.Position)} · ${esc(r.Age)} anni</small></span>`;
      b.onclick=()=>automatic&&!target?choose(r):profile(r);
      list.append(b);
    });
    shown+=next.length;
    if(shown<pool.length){
      const b=document.createElement("button");b.textContent="Mostra altri";b.onclick=()=>{b.remove();more()};list.append(b);
    }
  }
  more();
}
function profile(r){
  $("tip").hidden=true;
  const dialog=$("profile");
  $("bio").innerHTML=`<h2>${esc(r.Player)}</h2><p>${esc(r.Team)} · ${esc(r.Position)} · ${count(r["Minutes played"])}′<br>${esc(r.style_cluster_name)}</p>
    <div class="actions"><button id="pin">${pins.includes(r)?"Rimuovi dai preferiti":"Evidenzia"}</button><button id="find">Analisi automatica</button></div>`+
    keys.filter(k=>r[k]!=null).map(k=>`<div class="row"><span>${esc(title(k))}</span><b>${fmt(r[k],k)}</b></div>`).join("");
  $("pin").onclick=()=>{dialog.close();automatic=false;choose(r)};
  $("find").onclick=()=>{dialog.close();automatic=true;choose(r)};
  dialog.showModal();dialog.scrollTop=0;
  dialog.scrollIntoView({block:"center"});
}
function choose(r){
  if(automatic){target=r;turn=0}
  else if(pins.includes(r))pins=pins.filter(p=>p!==r);
  else pins=[r,...pins].slice(0,4);
  $("query").value="";$("suggest").replaceChildren();render();
}
function render(){
  $("suggest").replaceChildren();
  $("manual").setAttribute("aria-pressed",!automatic);$("auto").setAttribute("aria-pressed",automatic);
  $("builder").hidden=automatic;$("automatic").hidden=!automatic;
  $("intro").textContent=automatic?"Scegli un giocatore. Ogni filtro mantiene il suo valore e restringe il campione.":"Ogni punto è un giocatore. I colori distinguono i campionati, il grigio indica gli esclusi. I volumi sono per 90 minuti.";
  $("query").placeholder=automatic?"Cerca un giocatore nel campione":"Cerca ed evidenzia fino a 4 giocatori";
  $("pins").replaceChildren();
  if(automatic){autoView();return}
  pins.forEach(r=>{const b=document.createElement("button");b.textContent=r.Player+" ×";b.onclick=()=>choose(r);$("pins").append(b)});
  $("steps").replaceChildren();rules.forEach(makeStep);
  $("add").disabled=rules.length===keys.length;
  $("clear").disabled=!rules.length;
  update();
}
$("close").onclick=()=>$("profile").close();
$("manual").onclick=()=>{automatic=false;render()};
$("auto").onclick=()=>{automatic=true;target=target||pins[0]||null;render()};
$("clear").onclick=()=>{rules=[];render()};
$("add").onclick=()=>{const k=keys.find(k=>!rules.some(f=>f.k===k));if(k){rules.push(defaults(k));render();$("steps").lastChild.querySelector("select").focus()}};
const normalize=s=>s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"");
function search(){
  const q=normalize($("query").value),list=$("suggest");list.replaceChildren();
  rows.filter(r=>normalize(label(r)).includes(q)).slice(0,30).forEach(r=>{
    const b=document.createElement("button");b.textContent=label(r)+" · "+r.Position;b.onclick=()=>choose(r);list.append(b);
  });
  if(!list.children.length)list.textContent="Nessun giocatore nel campione";
}
$("query").oninput=$("query").onfocus=search;
$("query").onkeydown=e=>{if(e.key==="Enter")$("suggest").querySelector("button")?.click();if(e.key==="Escape")$("suggest").replaceChildren()};
document.addEventListener("click",e=>{if(!e.target.closest(".search"))$("suggest").replaceChildren()});
$("export").onclick=()=>{
  const cols=["Player","Team","League","Position","Age","Minutes played",...keys];
  const csv=[cols,...results.map(r=>cols.map(k=>r[k]))].map(row=>row.map(v=>'"'+String(v??"").replace(/^[=+@-]/,"'$&").replaceAll('"','""')+'"').join(";")).join("\r\n");
  const a=document.createElement("a");a.href=URL.createObjectURL(new Blob(["\uFEFF"+csv],{type:"text/csv"}));a.download="player-finder.csv";a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000);
};
function send(type,extra){parent.postMessage({isStreamlitMessage:true,type:"streamlit:"+type,...extra},"*")}
let lastPayload;
window.addEventListener("message",e=>{
  if(e.source!==parent||e.data?.type!=="streamlit:render")return;
  const data=e.data.args;
  // Streamlit can resend the same arguments after an iframe resize.
  const signature=JSON.stringify(data);
  if(signature===lastPayload)return;
  lastPayload=signature;
  data.rows.sort((a,b)=>b["Minutes played"]-a["Minutes played"]);
  setup(data);
});
new ResizeObserver(()=>send("setFrameHeight",{height:Math.ceil(document.querySelector("main").getBoundingClientRect().height)+4})).observe(document.querySelector("main"));
window.onresize=()=>charts.forEach(draw=>draw());
send("componentReady",{apiVersion:1});

