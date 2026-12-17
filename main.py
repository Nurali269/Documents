<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Расчёт зарплаты</title>
<style>
:root{--bg:#f6f7f9;--card:#fff;--text:#1d2330;--muted:#667085;--line:#e4e7ec;--accent:#4C78A8}
@media (prefers-color-scheme:dark){:root{--bg:#12151b;--card:#1a1f28;--text:#e8ebf0;--muted:#98a2b3;--line:#2c3340;--accent:#7aa5d2}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:15px/1.5 system-ui,Arial,sans-serif}
main{max-width:800px;margin:0 auto;padding:16px}
h1{font-size:24px;margin:0 0 12px}
h2{font-size:16px;margin:0 0 10px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px;margin-bottom:14px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px;margin-bottom:14px}
.stat{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 12px}
.stat small{color:var(--muted);display:block}
.stat b{font-size:17px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px;align-items:end}
label{display:flex;flex-direction:column;font-size:13px;color:var(--muted);gap:4px}
input,select,button{font:inherit;padding:9px 10px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--text);min-width:0}
button{cursor:pointer;background:var(--accent);color:#fff;border-color:transparent;font-weight:600}
button.ghost{background:transparent;color:var(--text);border:1px solid var(--line);font-weight:500}
.emp{border:1px solid var(--line);border-radius:10px;padding:10px;margin-bottom:10px}
.eh{display:flex;justify-content:space-between;gap:10px}
.meta{color:var(--muted);font-size:12px}
.eb{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:8px}
.eb input{width:120px}
.dwrap{display:flex;flex-wrap:wrap;gap:18px;align-items:center}
.dn{width:140px;height:140px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none}
.dn div{width:92px;height:92px;border-radius:50%;background:var(--card);display:flex;align-items:center;justify-content:center;text-align:center;font-size:12px;font-weight:600;padding:4px}
.dl div{margin:5px 0;font-size:13px}
.dl i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:8px}
#msg{color:#b42318;font-size:13px;min-height:18px;margin-top:8px}
#lock{position:fixed;inset:0;background:var(--bg);z-index:9;display:none;align-items:center;justify-content:center;padding:20px}
#lock.on{display:flex}
#lock div{max-width:300px;width:100%;text-align:center}
#lock input{width:100%;text-align:center;font-size:22px;margin:10px 0}
</style>
</head>
<body>
<main>
  <h1>Расчёт зарплаты</h1>

  <div class="stats">
    <div class="stat"><small>Начислено</small><b id="sG">—</b></div>
    <div class="stat"><small>К выдаче</small><b id="sN">—</b></div>
    <div class="stat"><small>Налог и взнос</small><b id="sT">—</b></div>
    <div class="stat"><small>Взносы работодателя</small><b id="sE">—</b></div>
  </div>

  <div class="card">
    <h2>Добавить сотрудника</h2>
    <div class="grid">
      <label>Имя<input id="name" placeholder="Например, Айбек"></label>
      <label>Тип
        <select id="kind">
          <option value="office">Офис (оклад)</option>
          <option value="hourly">Почасовик</option>
          <option value="sales">Продажи</option>
        </select>
      </label>
      <label><span id="rl">Оклад, сом</span><input id="rate" inputmode="decimal" placeholder="35000"></label>
      <button id="add">Добавить</button>
    </div>
    <div id="msg"></div>
  </div>

  <div class="card"><h2>Ведомость</h2><div id="list"></div></div>

  <div class="card"><h2>Структура расходов</h2><div id="donut" class="dwrap"></div></div>

  <div class="card">
    <h2>Настройки</h2>
    <div class="grid">
      <label>Подоходный налог, %<input id="s_tax" inputmode="decimal"></label>
      <label>Взнос работника, %<input id="s_emp" inputmode="decimal"></label>
      <label>Взнос работодателя, %<input id="s_er" inputmode="decimal"></label>
      <label>Норма часов<input id="s_norm" inputmode="decimal"></label>
      <label>Коэф. сверхурочных<input id="s_otk" inputmode="decimal"></label>
      <label>Бонус с продаж, %<input id="s_pct" inputmode="decimal"></label>
      <button id="saveSet">Сохранить</button>
    </div>
    <p class="meta">Ставки ориентировочные. Сверьте их с бухгалтером.</p>
  </div>

  <div class="card">
    <h2>PIN-код</h2>
    <div class="grid">
      <label>Новый PIN (4–8 цифр)<input id="pin" type="password" inputmode="numeric" maxlength="8"></label>
      <button id="pinSet">Установить PIN</button>
      <button id="pinOff" class="ghost">Снять PIN</button>
    </div>
  </div>
</main>

<div id="lock"><div>
  <h2>Введите PIN</h2>
  <input id="lockPin" type="password" inputmode="numeric" maxlength="8">
  <button id="lockBtn">Войти</button>
  <p id="lockMsg" class="meta"></p>
</div></div>

<script>
"use strict";
var SKEY = "pay-simple-v1", PKEY = "pay-simple-pin";
var TYPES = {office:"Офис", hourly:"Почасовик", sales:"Продажи"};
var DEF = {tax:10, emp:10, er:17.25, norm:160, otk:1.5, pct:5};
var st = load();

function $(i){return document.getElementById(i);}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function money(t){return (t/100).toLocaleString("ru-RU",{minimumFractionDigits:2,maximumFractionDigits:2});}
function rd(a,b){return Math.floor((a + b/2)/b);}
function pc(v,p){return rd(v * Math.round(p*100), 10000);}
function num(x){var n = Number(String(x).trim().replace(",",".").replace(/\s/g,"")); return isFinite(n) ? n : NaN;}

function load(){
  try{
    var r = JSON.parse(localStorage.getItem(SKEY));
    if (r && Array.isArray(r.staff) && r.set){
      r.staff = r.staff.filter(function(e){return e && TYPES[e.kind] && typeof e.name === "string" && isFinite(e.rate) && e.rate > 0;});
      r.nid = r.staff.reduce(function(m,e){return Math.max(m, e.id || 0);}, 0) + 1;
      r.set = Object.assign({}, DEF, r.set);
      return r;
    }
  }catch(e){}
  return {set:Object.assign({}, DEF), nid:4, staff:[
    {id:1,name:"Айбек",kind:"office",rate:35000,val:0},
    {id:2,name:"Бермет",kind:"hourly",rate:200,val:180},
    {id:3,name:"Нурлан",kind:"sales",rate:20000,val:300000}]};
}
function save(){try{localStorage.setItem(SKEY, JSON.stringify(st));}catch(e){}}

function calc(e){
  var S = st.set, r = Math.round(e.rate*100), v = Math.round((e.val||0)*100), g;
  if (e.kind === "office") g = r;
  else if (e.kind === "hourly"){
    var nh = Math.round(S.norm*100), reg = Math.min(v,nh), ot = Math.max(v-nh,0);
    g = rd(r*reg,100) + rd(r*ot*Math.round(S.otk*1000),100000);
  } else g = r + pc(v,S.pct);
  var t = pc(g,S.tax), m = pc(g,S.emp);
  return {g:g, t:t, m:m, n:g-t-m, er:pc(g,S.er)};
}

function render(){
  var T = {g:0,t:0,m:0,n:0,er:0};
  $("list").innerHTML = st.staff.length ? st.staff.map(function(e,i){
    var c = calc(e);
    T.g += c.g; T.t += c.t; T.m += c.m; T.n += c.n; T.er += c.er;
    var inp = e.kind === "office" ? '<span class="meta">Фиксированный оклад</span>' :
      '<label>' + (e.kind === "hourly" ? "Часы" : "Продажи, сом") + '<input class="val" data-i="' + i + '" inputmode="decimal" value="' + esc(e.val||0) + '"></label>';
    return '<div class="emp"><div class="eh"><div><b>' + esc(e.name) + '</b><div class="meta">' + TYPES[e.kind] + ' · ' + money(Math.round(e.rate*100)) + '</div></div>' +
      '<div style="text-align:right"><div class="meta">К выдаче</div><b>' + money(c.n) + '</b></div></div>' +
      '<div class="eb">' + inp + '<span class="meta">Начислено ' + money(c.g) + ' · Налог и взнос ' + money(c.t + c.m) + '</span>' +
      '<button class="ghost" data-del="' + i + '">Удалить</button></div></div>';
  }).join("") : '<div class="meta">Ведомость пуста</div>';
  $("sG").textContent = st.staff.length ? money(T.g) : "—";
  $("sN").textContent = st.staff.length ? money(T.n) : "—";
  $("sT").textContent = st.staff.length ? money(T.t + T.m) : "—";
  $("sE").textContent = st.staff.length ? money(T.er) : "—";

  var total = T.n + T.t + T.m + T.er;
  if (total <= 0){$("donut").innerHTML = '<div class="meta">Нет данных</div>'; return;}
  var items = [["К выдаче",T.n,"#54A24B"],["Подоходный налог",T.t,"#E45756"],["Взнос работника",T.m,"#F58518"],["Взносы работодателя",T.er,"#B279A2"]];
  var acc = 0, stops = items.map(function(it){var a = acc/total*100; acc += it[1]; return it[2] + " " + a + "% " + (acc/total*100) + "%";});
  $("donut").innerHTML = '<div class="dn" style="background:conic-gradient(' + stops.join(",") + ')"><div>' + money(total) + '</div></div><div class="dl">' +
    items.map(function(it){return '<div><i style="background:' + it[2] + '"></i>' + it[0] + ': ' + money(it[1]) + ' (' + (it[1]/total*100).toFixed(1).replace(".",",") + ' %)</div>';}).join("") + '</div>';
}

function msg(t){$("msg").textContent = t || "";}
function addEmp(){
  var name = $("name").value.trim(), kind = $("kind").value, rate = num($("rate").value);
  if (!name){msg("Введите имя"); return;}
  if (!(rate > 0) || rate > 1e7){msg("Оклад или ставка: введите число больше 0"); return;}
  st.staff.push({id:st.nid++, name:name.slice(0,40), kind:kind, rate:rate, val:0});
  $("name").value = ""; $("rate").value = ""; msg(""); save(); render();
}
function saveSet(){
  var s = {tax:num($("s_tax").value), emp:num($("s_emp").value), er:num($("s_er").value),
           norm:num($("s_norm").value), otk:num($("s_otk").value), pct:num($("s_pct").value)};
  var bad = Object.keys(s).some(function(k){return !isFinite(s[k]) || s[k] < 0 || s[k] > 1000;});
  if (bad || s.tax + s.emp > 100 || s.norm < 1 || s.otk < 1){msg("Проверьте числа в настройках"); return;}
  st.set = s; msg(""); save(); render();
}
function fillSet(){
  var S = st.set;
  $("s_tax").value = S.tax; $("s_emp").value = S.emp; $("s_er").value = S.er;
  $("s_norm").value = S.norm; $("s_otk").value = S.otk; $("s_pct").value = S.pct;
}

/* PIN */
function h53(s){
  var a = 0xdeadbeef, b = 0x41c6ce57;
  for (var i = 0; i < s.length; i++){var c = s.charCodeAt(i); a = Math.imul(a ^ c, 2654435761); b = Math.imul(b ^ c, 1597334677);}
  a = Math.imul(a ^ (a>>>16), 2246822507) ^ Math.imul(b ^ (b>>>13), 3266489909);
  b = Math.imul(b ^ (b>>>16), 2246822507) ^ Math.imul(a ^ (a>>>13), 3266489909);
  return (4294967296 * (2097151 & b) + (a>>>0)).toString(16);
}
function getPin(){try{return localStorage.getItem(PKEY);}catch(e){return null;}}
function lockNow(){if (getPin()){$("lock").className = "on"; $("lockPin").value = ""; $("lockMsg").textContent = "";}}
function setPin(){
  var p = $("pin").value.trim();
  if (!/^\d{4,8}$/.test(p)){msg("PIN: от 4 до 8 цифр"); return;}
  try{localStorage.setItem(PKEY, h53("salt:" + p)); $("pin").value = ""; msg("PIN установлен. Страница заблокируется при следующем открытии.");}
  catch(e){msg("Не удалось сохранить PIN в этом браузере");}
}
function offPin(){
  var p = $("pin").value.trim();
  if (getPin() && h53("salt:" + p) !== getPin()){msg("Для снятия введите текущий PIN в поле выше"); return;}
  try{localStorage.removeItem(PKEY);}catch(e){}
  $("pin").value = ""; msg("PIN снят");
}
function tryUnlock(){
  if (h53("salt:" + $("lockPin").value) === getPin()) $("lock").className = "";
  else {$("lockMsg").textContent = "Неверный PIN"; $("lockPin").value = "";}
}

$("kind").addEventListener("change", function(){$("rl").textContent = this.value === "hourly" ? "Ставка за час, сом" : "Оклад, сом";});
$("add").addEventListener("click", addEmp);
$("saveSet").addEventListener("click", saveSet);
$("pinSet").addEventListener("click", setPin);
$("pinOff").addEventListener("click", offPin);
$("lockBtn").addEventListener("click", tryUnlock);
$("lockPin").addEventListener("keydown", function(e){if (e.key === "Enter") tryUnlock();});
$("list").addEventListener("change", function(e){
  if (!e.target.classList.contains("val")) return;
  var i = Number(e.target.dataset.i), v = num(e.target.value || "0");
  if (st.staff[i] && v >= 0 && v <= 1e9) {st.staff[i].val = v; save();}
  render();
});
$("list").addEventListener("click", function(e){
  var b = e.target.closest("button[data-del]"); if (!b) return;
  if (b.dataset.arm !== "1"){b.dataset.arm = "1"; b.textContent = "Точно? Ещё раз"; return;}
  st.staff.splice(Number(b.dataset.del), 1); save(); render();
});

fillSet(); render(); lockNow();
</script>
</body>
</html>
