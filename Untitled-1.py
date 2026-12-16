<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Расчёт зарплаты</title>
<style>
:root{
  box-sizing:border-box;
  padding-top:env(safe-area-inset-top,0px);
  padding-bottom:env(safe-area-inset-bottom,0px);
  --bg:#f6f7f9;--card:#fff;--text:#1d2330;--muted:#667085;--line:#e4e7ec;--accent:#4C78A8;
  --c-base:#4C78A8;--c-hours:#72B7B2;--c-over:#F58518;--c-bonus:#54A24B;--err:#b42318;--errbg:#fef3f2;
  color-scheme:light;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --bg:#12151b;--card:#1a1f28;--text:#e8ebf0;--muted:#98a2b3;--line:#2c3340;--accent:#7aa5d2;
    --err:#fda29b;--errbg:#3a1a17;color-scheme:dark;
  }
}
html{scroll-padding-top:env(safe-area-inset-top,0px)}
*,*::before,*::after{box-sizing:inherit}
body{margin:0;background:var(--bg);color:var(--text);font:15px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
main{max-width:920px;margin:0 auto;padding:20px 16px 90px}
h1{font-size:24px;margin:0 0 4px}
h2{font-size:16px;margin:0 0 12px}
.sub{color:var(--muted);margin:0 0 16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;margin-bottom:16px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-bottom:16px}
.stat{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;min-width:0}
.stat small{color:var(--muted);display:block}
.stat b{font-size:18px;overflow-wrap:anywhere}
.form,.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;align-items:end}
label{display:flex;flex-direction:column;font-size:13px;color:var(--muted);gap:4px}
input,select,button{font:inherit;padding:9px 10px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--text);min-width:0}
button{cursor:pointer;background:var(--accent);color:#fff;border-color:transparent;font-weight:600}
button.ghost{background:transparent;color:var(--text);border:1px solid var(--line);font-weight:500}
button.small{padding:5px 10px;font-size:13px}
.bar2{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.period{display:flex;align-items:center;gap:10px}
.period .pmid{flex:1;text-align:center;display:flex;flex-direction:column;gap:6px;align-items:center}
.period input{max-width:200px;text-align:center}
#monthName{text-transform:capitalize}
.emp{border:1px solid var(--line);border-radius:10px;padding:12px;margin-bottom:10px}
.emp.top{background:color-mix(in srgb,var(--accent) 10%,transparent)}
.eh{display:flex;justify-content:space-between;gap:10px;align-items:flex-start}
.eh small,.meta{color:var(--muted);font-size:12px;display:block}
.net{text-align:right}.net b{font-size:18px;font-variant-numeric:tabular-nums}
.eb{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:10px 0}
.eb label{flex-direction:row;align-items:center;gap:8px}
.eb input{width:120px}
.ea{display:flex;flex-wrap:wrap;gap:8px}
.row{display:grid;grid-template-columns:130px 1fr;gap:12px;align-items:center;margin:10px 0}
.who b{display:block}.who span{font-size:12px;color:var(--muted)}
.bar{display:flex;align-items:center;gap:10px}
.track{display:flex;height:28px;border-radius:6px;overflow:hidden}
.seg{height:100%}
.val2{white-space:nowrap;font-variant-numeric:tabular-nums;font-size:13px}
.legend{display:flex;flex-wrap:wrap;gap:14px;margin-top:14px;font-size:13px;color:var(--muted)}
.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}
.empty{color:var(--muted);padding:12px 0}
.note{color:var(--muted);font-size:13px;margin:10px 0 0}
details summary{cursor:pointer;font-weight:600}
.toast{position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom,0px));max-width:560px;margin:0 auto;padding:10px 14px;border-radius:10px;background:var(--text);color:var(--bg);display:none;z-index:20}
.toast.show{display:block}.toast.err{background:var(--errbg);color:var(--err);border:1px solid var(--err)}
.slip-wrap{position:fixed;inset:0;background:rgba(0,0,0,.5);display:flex;align-items:flex-start;justify-content:center;padding:16px;overflow:auto;z-index:10}
.slip-wrap[hidden]{display:none}
.slip{background:var(--card);color:var(--text);border-radius:12px;padding:20px;width:100%;max-width:520px}
.slip table{width:100%;border-collapse:collapse;margin:10px 0}
.slip td{padding:6px 0;border-bottom:1px solid var(--line)}
.slip td.n{text-align:right;font-variant-numeric:tabular-nums}
.slip tr.b td{font-weight:700}
.sign{margin-top:28px;display:flex;justify-content:space-between;gap:20px;font-size:13px;color:var(--muted)}
.sign span{flex:1;border-top:1px solid var(--muted);padding-top:4px}
@media (max-width:520px){
  .row{grid-template-columns:1fr;gap:4px}
  .card{padding:12px}
}
@media print{
  :root:not([data-theme="light"]){--bg:#fff;--card:#fff;--text:#000;--muted:#444;--line:#999}
  body.has-slip main,body.has-slip .toast{display:none}
  .slip-wrap{position:static;background:none;padding:0;display:block}
  .slip{border-radius:0;max-width:none;padding:0}
  .noprint{display:none}
}
</style>
</head>
<body>
<main>
  <h1>Расчёт зарплаты</h1>
  <p class="sub">Оклад, почасовая оплата со сверхурочными и оклад + процент от продаж. Налоги и взносы настраиваются ниже.</p>

  <section class="card period">
    <button id="prev" class="ghost" aria-label="Предыдущий месяц">‹</button>
    <div class="pmid"><b id="monthName"></b><input type="month" id="period" aria-label="Выбрать месяц"></div>
    <button id="next" class="ghost" aria-label="Следующий месяц">›</button>
  </section>

  <div class="stats">
    <div class="stat"><small>Начислено</small><b id="sGross">—</b></div>
    <div class="stat"><small>К выдаче</small><b id="sNet">—</b></div>
    <div class="stat"><small>Удержано (налог и взнос)</small><b id="sWith">—</b></div>
    <div class="stat"><small>Взносы работодателя</small><b id="sEr">—</b></div>
    <div class="stat"><small>Наибольшее начисление</small><b id="sTop">—</b></div>
  </div>

  <section class="card" id="formCard">
    <h2 id="formTitle">Добавить сотрудника</h2>
    <div class="form" id="form">
      <label>Имя<input id="name" placeholder="Например, Айбек" maxlength="40"></label>
      <label>Тип
        <select id="kind">
          <option value="office">Офис (оклад)</option>
          <option value="hourly">Почасовик</option>
          <option value="sales">Продажи</option>
        </select>
      </label>
      <label><span id="rateLbl">Оклад, сом</span><input id="rate" inputmode="decimal" placeholder="35000"></label>
      <button type="button" id="add">Добавить</button>
      <button type="button" id="cancel" class="ghost" hidden>Отмена</button>
    </div>
    <p class="note">Часы и продажи за месяц вводятся в карточке сотрудника ниже.</p>
  </section>

  <section class="card">
    <h2>Ведомость</h2>
    <div id="list"></div>
    <div class="bar2">
      <button type="button" id="closeBtn" class="ghost"></button>
      <button type="button" id="csvBtn" class="ghost">Скачать CSV для Excel</button>
    </div>
    <p class="note">Закрытый месяц фиксируется: ставки и настройки на момент закрытия больше не меняют его суммы.</p>
  </section>

  <section class="card">
    <h2>Диаграмма: из чего складывается начисление</h2>
    <div id="chart"></div>
    <div class="legend" id="legend"></div>
  </section>

  <section class="card">
    <details id="settings">
      <summary>Настройки расчёта</summary>
      <div class="grid" style="margin-top:12px">
        <label>Название организации (для листка)<input id="s_org" maxlength="60"></label>
        <label>Подоходный налог, %<input id="s_tax" inputmode="decimal"></label>
        <label>Взнос работника в Соцфонд, %<input id="s_emp" inputmode="decimal"></label>
        <label>Взнос работодателя, %<input id="s_er" inputmode="decimal"></label>
        <label>Норма часов в месяц<input id="s_norm" inputmode="decimal"></label>
        <label>Коэффициент сверхурочных<input id="s_otk" inputmode="decimal"></label>
        <label>Бонус с продаж, %<input id="s_pct" inputmode="decimal"></label>
        <button type="button" id="saveSet">Сохранить настройки</button>
      </div>
      <p class="note">Значения по умолчанию ориентировочные. Ставки налогов и взносов в Кыргызстане меняются, сверьте их с бухгалтером или на сайте налоговой службы. Настройки влияют на открытые месяцы. Подоходный налог и взносы считаются от всего начисления.</p>
    </details>
  </section>

  <section class="card">
    <h2>Резервная копия</h2>
    <div class="bar2" style="margin-top:0">
      <button type="button" id="backupBtn" class="ghost">Сохранить копию данных</button>
      <button type="button" id="restoreBtn" class="ghost">Загрузить копию</button>
      <input type="file" id="file" accept=".json,application/json" hidden>
    </div>
    <p class="note">Данные хранятся только в этом браузере на этом устройстве. Делайте копию регулярно. Загрузка копии заменяет текущие данные.</p>
  </section>
</main>

<div id="slipWrap" class="slip-wrap" hidden>
  <div class="slip" role="dialog" aria-label="Расчётный листок">
    <div id="slipBody"></div>
    <div class="bar2 noprint">
      <button type="button" id="slipPrint">Печать</button>
      <button type="button" id="slipClose" class="ghost">Закрыть</button>
    </div>
  </div>
</div>
<div id="toast" class="toast" role="status" aria-live="polite"></div>

<script>
"use strict";
var KEY = "payroll-v2", OLD_KEY = "salary-staff-v1";
var TITLES = {office:"Офис", hourly:"Почасовик", sales:"Продажи"};
var COLORS = {"Оклад":"var(--c-base)","Часы по ставке":"var(--c-hours)","Сверхурочные":"var(--c-over)","Бонус с продаж":"var(--c-bonus)"};
var DEF_SETTINGS = {org:"", tax:10, emp:10, er:17.25, norm:160, otk:1.5, pct:5};
var MAX_SALARY = 1e7, MAX_HOURLY = 1e5, MAX_HOURS = 744, MAX_SALES = 1e9;

var state = null, ym = curYm(), editId = null;
var armedKey = null, armedTimer = null, toastTimer = null;

function $(id){return document.getElementById(id);}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function money(t){return (t/100).toLocaleString("ru-RU",{minimumFractionDigits:2,maximumFractionDigits:2});}
function pad2(n){return n < 10 ? "0" + n : "" + n;}
function curYm(){var d = new Date(); return d.getFullYear() + "-" + pad2(d.getMonth() + 1);}
function isYm(s){
  if (typeof s !== "string" || !/^\d{4}-(0[1-9]|1[0-2])$/.test(s)) return false;
  var y = Number(s.slice(0, 4)); return y >= 2000 && y <= 2100;
}
function shiftYm(s, d){
  var p = s.split("-"), dt = new Date(Number(p[0]), Number(p[1]) - 1 + d, 1);
  return dt.getFullYear() + "-" + pad2(dt.getMonth() + 1);
}
function monthLabel(s){
  var p = s.split("-");
  return new Date(Number(p[0]), Number(p[1]) - 1, 1).toLocaleDateString("ru-RU", {month:"long", year:"numeric"});
}
function toast(msg, isErr){
  var el = $("toast"); el.textContent = msg;
  el.className = "toast show" + (isErr ? " err" : "");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(function(){el.className = "toast";}, 4500);
}

/* ---------- Деньги: считаем в целых тыйынах ---------- */
function parseNum(raw, field, lo, hi, loExclusive){
  var s = String(raw).trim().replace(",", ".").replace(/\s/g, "");
  if (s === "") throw new Error(field + ": введите число");
  var n = Number(s);
  if (!isFinite(n)) throw new Error(field + ": нужно число");
  if (loExclusive ? n <= lo : n < lo) throw new Error(field + (loExclusive ? ": должно быть больше " : ": не меньше ") + lo);
  if (n > hi) throw new Error(field + ": не больше " + hi.toLocaleString("ru-RU"));
  return n;
}
function roundDiv(num, den){return Math.floor((num + den / 2) / den);}
function pct(v, p){return roundDiv(v * Math.round(p * 100), 10000);}

function parts(e, val, S){
  var r = Math.round(e.rate * 100);
  if (e.kind === "office") return [["Оклад", r]];
  if (e.kind === "hourly"){
    var h = Math.round((val || 0) * 100), nh = Math.round(S.norm * 100), k = Math.round(S.otk * 1000);
    var reg = Math.min(h, nh), ot = Math.max(h - nh, 0);
    return [["Часы по ставке", roundDiv(r * reg, 100)], ["Сверхурочные", roundDiv(r * ot * k, 100000)]];
  }
  var s = Math.round((val || 0) * 100);
  return [["Оклад", r], ["Бонус с продаж", pct(s, S.pct)]];
}
function calc(e, val, S){
  var p = parts(e, val, S), g = p.reduce(function(a, x){return a + x[1];}, 0);
  var t = pct(g, S.tax), c = pct(g, S.emp);
  return {parts:p, gross:g, tax:t, emp:c, net:g - t - c, er:pct(g, S.er)};
}

/* ---------- Данные: проверка, загрузка, сохранение ---------- */
function isNum(x, lo, hi){return typeof x === "number" && isFinite(x) && x >= lo && x <= hi;}
function cleanSettings(s){
  s = (s && typeof s === "object") ? s : {};
  var d = DEF_SETTINGS, o = {};
  o.org = typeof s.org === "string" ? s.org.slice(0, 60) : "";
  ["tax", "emp", "er", "pct"].forEach(function(k){o[k] = isNum(s[k], 0, 100) ? s[k] : d[k];});
  o.norm = isNum(s.norm, 1, MAX_HOURS) ? s.norm : d.norm;
  o.otk = isNum(s.otk, 1, 5) ? s.otk : d.otk;
  if (o.tax + o.emp > 100){o.tax = d.tax; o.emp = d.emp;}
  return o;
}
function cleanStaff(list){
  var out = [], seen = {};
  if (!Array.isArray(list)) return out;
  list.forEach(function(e){
    if (!e || typeof e !== "object" || !TITLES[e.kind] || typeof e.name !== "string") return;
    if (!isNum(e.id, 1, 1e9) || e.id % 1 !== 0 || seen[e.id]) return;
    var maxRate = e.kind === "hourly" ? MAX_HOURLY : MAX_SALARY;
    if (!isNum(e.rate, 0, maxRate) || e.rate <= 0) return;
    seen[e.id] = 1;
    out.push({id:e.id, name:e.name.slice(0, 40), kind:e.kind, rate:e.rate});
  });
  return out;
}
function cleanVals(v, staff){
  var out = {};
  if (!v || typeof v !== "object") return out;
  staff.forEach(function(e){
    if (e.kind === "office") return;
    var x = v[e.id];
    if (isNum(x, 0, e.kind === "hourly" ? MAX_HOURS : MAX_SALES)) out[e.id] = x;
  });
  return out;
}
function cleanState(raw){
  if (!raw || typeof raw !== "object") return null;
  var staff = cleanStaff(raw.staff);
  var st = {settings:cleanSettings(raw.settings), staff:staff, months:{}, nextId:1};
  var m = (raw.months && typeof raw.months === "object") ? raw.months : {};
  Object.keys(m).forEach(function(k){
    if (!isYm(k) || !m[k] || typeof m[k] !== "object") return;
    var mo = {vals:cleanVals(m[k].vals, staff), closed:false, snap:null};
    if (m[k].closed === true && m[k].snap && typeof m[k].snap === "object"){
      var ss = cleanStaff(m[k].snap.staff);
      mo.closed = true;
      mo.snap = {staff:ss, vals:cleanVals(m[k].snap.vals, ss), settings:cleanSettings(m[k].snap.settings)};
    }
    st.months[k] = mo;
  });
  st.nextId = staff.reduce(function(a, e){return Math.max(a, e.id);}, 0) + 1;
  return st;
}
function defaultState(){
  var months = {}; months[curYm()] = {vals:{2:180, 3:300000}, closed:false, snap:null};
  return cleanState({
    settings:DEF_SETTINGS,
    staff:[{id:1, name:"Айбек", kind:"office", rate:35000},
           {id:2, name:"Бермет", kind:"hourly", rate:200},
           {id:3, name:"Нурлан", kind:"sales", rate:20000}],
    months:months
  });
}
function migrate(arr){
  if (!Array.isArray(arr)) return defaultState();
  var vals = {};
  arr.forEach(function(e){if (e && typeof e.extra === "number") vals[e.id] = e.extra;});
  var months = {}; months[curYm()] = {vals:vals};
  return cleanState({staff:arr, months:months});
}
function load(){
  try{
    var raw = localStorage.getItem(KEY);
    if (raw !== null){var s = cleanState(JSON.parse(raw)); if (s) return s;}
    var old = localStorage.getItem(OLD_KEY);
    if (old !== null) return migrate(JSON.parse(old));
  }catch(err){}
  return defaultState();
}
function save(){
  try{localStorage.setItem(KEY, JSON.stringify(state));}catch(err){}
}
function ensureMonth(k){
  if (!state.months[k]) state.months[k] = {vals:{}, closed:false, snap:null};
  return state.months[k];
}
function ctx(){
  var mo = state.months[ym];
  if (mo && mo.closed && mo.snap) return {closed:true, staff:mo.snap.staff, vals:mo.snap.vals, S:mo.snap.settings};
  return {closed:false, staff:state.staff, vals:mo ? mo.vals : {}, S:state.settings};
}
function rowsOf(c){
  return c.staff.map(function(e){var v = c.vals[e.id] || 0; return {e:e, v:v, c:calc(e, v, c.S)};});
}

/* ---------- Подтверждение двойным нажатием ---------- */
function twoStep(key, btn, fn){
  if (armedKey === key){clearTimeout(armedTimer); armedKey = null; fn(); return;}
  armedKey = key; btn.textContent = "Точно? Ещё раз";
  clearTimeout(armedTimer);
  armedTimer = setTimeout(function(){armedKey = null; render();}, 4000);
}

/* ---------- Отрисовка ---------- */
function render(){
  var c = ctx(), rows = rowsOf(c);
  var gross = 0, net = 0, withh = 0, er = 0, best = 0;
  rows.forEach(function(r){
    gross += r.c.gross; net += r.c.net; withh += r.c.tax + r.c.emp; er += r.c.er;
    if (r.c.gross > best) best = r.c.gross;
  });
  var tops = rows.filter(function(r){return best > 0 && r.c.gross === best;}).map(function(r){return r.e.name;});

  $("period").value = ym;
  $("monthName").textContent = monthLabel(ym) + (c.closed ? " · закрыт" : "");
  $("sGross").textContent = rows.length ? money(gross) : "—";
  $("sNet").textContent = rows.length ? money(net) : "—";
  $("sWith").textContent = rows.length ? money(withh) : "—";
  $("sEr").textContent = rows.length ? money(er) : "—";
  $("sTop").textContent = tops.length ? tops.join(", ") + " · " + money(best) : "—";
  $("closeBtn").textContent = c.closed ? "Открыть месяц заново" : "Закрыть месяц";

  $("list").innerHTML = rows.length ? rows.map(function(r){
    var e = r.e, isTop = best > 0 && r.c.gross === best, rateTxt = money(Math.round(e.rate * 100)) + (e.kind === "hourly" ? " сом/ч" : " сом");
    var input;
    if (e.kind === "office") input = '<span class="meta">Фиксированный оклад</span>';
    else if (c.closed) input = '<span>' + (e.kind === "hourly" ? r.v + " ч" : "продажи " + r.v.toLocaleString("ru-RU")) + '</span>';
    else input = '<label>' + (e.kind === "hourly" ? "Часы" : "Продажи, сом") +
      '<input class="val" data-id="' + e.id + '" inputmode="decimal" value="' + esc(String(r.v)) + '"></label>';
    return '<div class="emp' + (isTop ? ' top' : '') + '"><div class="eh"><div><b>' + esc(e.name) + (isTop ? " ★" : "") +
      '</b><small>' + TITLES[e.kind] + ' · ' + rateTxt + '</small></div>' +
      '<div class="net"><small>К выдаче</small><b>' + money(r.c.net) + '</b></div></div>' +
      '<div class="eb">' + input + '<span class="meta">Начислено ' + money(r.c.gross) + ' · Удержано ' + money(r.c.tax + r.c.emp) + '</span></div>' +
      '<div class="ea"><button class="ghost small" data-act="slip" data-id="' + e.id + '">Листок</button>' +
      (c.closed ? '' : '<button class="ghost small" data-act="edit" data-id="' + e.id + '">Изменить</button>' +
        '<button class="ghost small" data-act="del" data-id="' + e.id + '">Удалить</button>') + '</div></div>';
  }).join("") : '<div class="empty">Ведомость пуста</div>';

  var sorted = rows.slice().sort(function(a, b){return b.c.gross - a.c.gross;}), used = {};
  $("chart").innerHTML = sorted.length && best > 0 ? sorted.map(function(r){
    var segs = r.c.parts.filter(function(p){return p[1] > 0;}).map(function(p){
      used[p[0]] = 1;
      return '<div class="seg" title="' + p[0] + ': ' + money(p[1]) + '" style="width:' + (p[1] / r.c.gross * 100) + '%;background:' + COLORS[p[0]] + '"></div>';
    }).join("");
    return '<div class="row"><div class="who"><b>' + esc(r.e.name) + '</b><span>' + TITLES[r.e.kind] + '</span></div>' +
      '<div class="bar"><div class="track" style="flex:1 1 0"><div style="display:flex;width:' + (r.c.gross / best * 100) + '%">' + segs + '</div></div>' +
      '<span class="val2">' + money(r.c.gross) + '</span></div></div>';
  }).join("") : '<div class="empty">Нет данных</div>';
  $("legend").innerHTML = Object.