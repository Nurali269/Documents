<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Зарплата и смены</title>
<style>
:root{--bg:#f6f7f9;--card:#fff;--text:#1d2330;--muted:#667085;--line:#e4e7ec;--accent:#4C78A8;--bad:#E45756}
@media (prefers-color-scheme:dark){:root{--bg:#12151b;--card:#1a1f28;--text:#e8ebf0;--muted:#98a2b3;--line:#2c3340;--accent:#7aa5d2}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:15px/1.5 system-ui,Arial,sans-serif}
main{max-width:980px;margin:0 auto;padding:16px 16px 80px}
h1{font-size:24px;margin:0 0 12px}
h2{font-size:16px;margin:0 0 10px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px;margin-bottom:14px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px;align-items:end}
label{display:flex;flex-direction:column;font-size:13px;color:var(--muted);gap:4px}
input,select,button{font:inherit;padding:9px 10px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--text);min-width:0}
button{cursor:pointer;background:var(--accent);color:#fff;border-color:transparent;font-weight:600}
button.ghost{background:transparent;color:var(--text);border:1px solid var(--line);font-weight:500}
.tabs{display:flex;gap:6px;margin-bottom:14px}
.tabs button{flex:1;background:transparent;color:var(--text);border:1px solid var(--line)}
.tabs button.on{background:var(--accent);color:#fff;border-color:transparent}
.tab{display:none}.tab.on{display:block}
.bar{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.wk{display:flex;align-items:center;gap:10px;margin-bottom:14px}
.wk b{flex:1;text-align:center;text-transform:capitalize}
.meta{color:var(--muted);font-size:12px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px;margin-bottom:14px}
.stat{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 12px}
.stat small{color:var(--muted);display:block}
.stat b{font-size:17px}
.emp{border:1px solid var(--line);border-radius:10px;padding:10px;margin-bottom:10px}
.eh{display:flex;justify-content:space-between;gap:10px}
.eb{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:8px}
.eb input{width:110px}
.dwrap{display:flex;flex-wrap:wrap;gap:18px;align-items:center}
.dn{width:140px;height:140px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none}
.dn div{width:92px;height:92px;border-radius:50%;background:var(--card);display:flex;align-items:center;justify-content:center;text-align:center;font-size:12px;font-weight:600;padding:4px}
.dl div{margin:5px 0;font-size:13px}
.dl i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:8px}
.scroll{overflow-x:auto}
table{width:100%;border-collapse:collapse;min-width:680px}
th,td{border:1px solid var(--line);padding:6px;vertical-align:top;text-align:left}
th{font-size:12px;color:var(--muted);font-weight:600}
th.today,td.today{background:color-mix(in srgb,var(--accent) 8%,transparent)}
td.nm{min-width:130px}
.chip{display:block;width:100%;margin:0 0 4px;padding:3px 6px;font-size:12px;border-radius:6px;color:#fff;border:0;text-align:center;font-weight:600}
.plus{background:transparent;color:var(--muted);border:1px dashed var(--line);padding:1px 8px;font-size:13px;border-radius:6px}
.over{color:var(--bad);font-weight:700}
.hm{display:grid;gap:2px;font-size:10px}
.hc{height:26px;border-radius:4px;display:flex;align-items:center;justify-content:center;background:var(--line)}
.hc.low{outline:2px solid var(--bad);background:rgba(228,87,86,.22)}
.hh{text-align:center;color:var(--muted)}
.hd{display:flex;align-items:center;color:var(--muted);font-size:12px}
.warn{margin-top:10px;padding:8px 10px;border-radius:8px;background:rgba(228,87,86,.12);font-size:13px}
.ok{margin-top:10px;font-size:13px;color:var(--muted)}
.hb{display:grid;grid-template-columns:110px 1fr 70px;gap:8px;align-items:center;margin:8px 0;font-size:13px}
.tr{position:relative;height:18px;background:var(--line);border-radius:6px}
.fl{height:100%;border-radius:6px}
.lim{position:absolute;top:-3px;bottom:-3px;width:2px;background:var(--text);opacity:.6}
.erow{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:6px 0;border-bottom:1px solid var(--line);flex-wrap:wrap}
.toast{position:fixed;left:12px;right:12px;bottom:14px;max-width:520px;margin:0 auto;padding:10px 14px;border-radius:10px;background:var(--text);color:var(--bg);display:none;z-index:9}
.toast.show{display:block}.toast.err{background:#fef3f2;color:#b42318;border:1px solid #b42318}
#lock{position:fixed;inset:0;background:var(--bg);z-index:20;display:none;align-items:center;justify-content:center;padding:20px}
#lock.on{display:flex}
#lock div{max-width:300px;width:100%;text-align:center}
#lock input{width:100%;text-align:center;font-size:22px;margin:10px 0}
@media print{.noprint{display:none!important}body{background:#fff;color:#000}.card{border:0;padding:0}}
</style>
</head>
<body>
<main>
  <h1 class="noprint">Зарплата и смены</h1>
  <div class="tabs noprint">
    <button data-tab="pay" class="on">Зарплата</button>
    <button data-tab="sh">Смены</button>
    <button data-tab="set">Сотрудники</button>
  </div>

  <!-- ===== ЗАРПЛАТА ===== -->
  <section class="tab on" id="t-pay">
    <div class="wk">
      <button class="ghost" id="pPrev" aria-label="Предыдущий месяц">‹</button>
      <b id="pLabel"></b>
      <button class="ghost" id="pNext" aria-label="Следующий месяц">›</button>
    </div>
    <div class="stats">
      <div class="stat"><small>Начислено</small><b id="sG">—</b></div>
      <div class="stat"><small>К выдаче</small><b id="sN">—</b></div>
      <div class="stat"><small>Налог и взнос</small><b id="sT">—</b></div>
      <div class="stat"><small>Взносы работодателя</small><b id="sE">—</b></div>
    </div>
    <div class="card">
      <h2>Ведомость</h2>
      <div id="plist"></div>
      <div class="bar">
        <button class="ghost" id="pCsv">Скачать CSV для Excel</button>
        <button class="ghost" id="toShifts">Смотреть смены этого месяца</button>
      </div>
      <div class="meta" style="margin-top:8px">Часы почасовиков берутся из вкладки «Смены» за выбранный месяц. При необходимости добавьте корректировку.</div>
    </div>
    <div class="card"><h2>Структура расходов</h2><div id="donut" class="dwrap"></div></div>
  </section>

  <!-- ===== СМЕНЫ ===== -->
  <section class="tab" id="t-sh">
    <div class="wk noprint">
      <button class="ghost" id="prev" aria-label="Предыдущая неделя">‹</button>
      <b id="wkLabel"></b>
      <button class="ghost" id="next" aria-label="Следующая неделя">›</button>
      <button class="ghost" id="today">Сегодня</button>
    </div>
    <div class="meta" id="printTitle" style="display:none"></div>

    <div class="card noprint" id="formCard">
      <h2>Добавить смену</h2>
      <div class="grid">
        <label>Сотрудник<select id="fEmp"></select></label>
        <label>День<select id="fDay"></select></label>
        <label>Начало<input id="fS" type="time" value="09:00"></label>
        <label>Конец<input id="fF" type="time" value="18:00"></label>
        <button id="addShift">Добавить смену</button>
      </div>
      <div class="meta" style="margin-top:6px">Конец «00:00» означает полночь. Смены через полночь разбейте на две.</div>
    </div>

    <div class="card">
      <h2>График недели</h2>
      <div class="scroll"><table id="tbl"></table></div>
      <div class="bar noprint">
        <button class="ghost" id="copyPrev">Скопировать прошлую неделю</button>
        <button class="ghost" id="csv">Скачать CSV</button>
        <button class="ghost" id="print">Печать</button>
      </div>
    </div>

    <div class="card"><h2>Загрузка по часам</h2><div id="heat"></div><div id="gaps"></div></div>
    <div class="card"><h2>Часы за неделю</h2><div id="hours"></div></div>
  </section>

  <!-- ===== СОТРУДНИКИ И НАСТРОЙКИ ===== -->
  <section class="tab" id="t-set">
    <div class="card">
      <h2 id="eTitle">Добавить сотрудника</h2>
      <div class="grid">
        <label>Имя<input id="eName" maxlength="40" placeholder="Например, Айбек"></label>
        <label>Должность<input id="eRole" maxlength="40" placeholder="Необязательно"></label>
        <label>Тип оплаты
          <select id="eKind">
            <option value="office">Офис (оклад)</option>
            <option value="hourly">Почасовик (по сменам)</option>
            <option value="sales">Продажи (оклад + %)</option>
          </select>
        </label>
        <label><span id="eRl">Оклад, сом</span><input id="eRate" inputmode="decimal" placeholder="35000"></label>
        <button id="eAdd">Добавить</button>
        <button id="eCancel" class="ghost" style="display:none">Отмена</button>
      </div>
      <div id="elist" style="margin-top:8px"></div>
    </div>

    <div class="card">
      <h2>Настройки расчёта и графика</h2>
      <div class="grid">
        <label>Подоходный налог, %<input id="s_tax" inputmode="decimal"></label>
        <label>Взнос работника, %<input id="s_emp" inputmode="decimal"></label>
        <label>Взнос работодателя, %<input id="s_er" inputmode="decimal"></label>
        <label>Норма часов в месяц<input id="s_norm" inputmode="decimal"></label>
        <label>Коэф. сверхурочных<input id="s_otk" inputmode="decimal"></label>
        <label>Бонус с продаж, %<input id="s_pct" inputmode="decimal"></label>
        <label>Минимум людей в смене<input id="s_min" inputmode="numeric"></label>
        <label>Открытие, час<input id="s_open" inputmode="numeric"></label>
        <label>Закрытие, час<input id="s_close" inputmode="numeric"></label>
        <label>Лимит часов в неделю<input id="s_max" inputmode="numeric"></label>
        <button id="saveSet">Сохранить</button>
      </div>
      <div class="meta" style="margin-top:6px">Ставки налогов и взносов ориентировочные. Сверьте их с бухгалтером.</div>
    </div>

    <div class="card">
      <h2>PIN-код</h2>
      <div class="grid">
        <label>PIN (4–8 цифр)<input id="pin" type="password" inputmode="numeric" maxlength="8"></label>
        <button id="pinSet">Установить PIN</button>
        <button id="pinOff" class="ghost">Снять PIN</button>
      </div>
      <div class="meta" style="margin-top:6px">Чтобы снять PIN, введите текущий в поле и нажмите «Снять PIN».</div>
    </div>
  </section>
</main>

<div id="lock"><div>
  <h2>Введите PIN</h2>
  <input id="lockPin" type="password" inputmode="numeric" maxlength="8">
  <button id="lockBtn">Войти</button>
  <p id="lockMsg" class="meta"></p>
</div></div>
<div id="toast" class="toast" role="status"></div>

<script>
"use strict";
var KEY = "office-v1", PKEY = "office-pin-v1", DN = ["Пн","Вт","Ср","Чт","Пт","Сб","Вс"];
var TYPES = {office:"Офис", hourly:"Почасовик", sales:"Продажи"};
var DEF = {tax:10, emp:10, er:17.25, norm:160, otk:1.5, pct:5, min:1, open:9, close:21, maxh:40};
var st = load(), wk = mondayOf(new Date()), pm = ds(new Date()).slice(0, 7);
var editId = null, armed = null, armT = null, toastT = null;

function $(i){return document.getElementById(i);}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function pad(n){return n < 10 ? "0" + n : "" + n;}
function ds(d){return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());}
function pd(s){var p = s.split("-"); return new Date(+p[0], +p[1] - 1, +p[2]);}
function addDays(s, n){var d = pd(s); d.setDate(d.getDate() + n); return ds(d);}
function mondayOf(d){var x = new Date(d.getFullYear(), d.getMonth(), d.getDate()); x.setDate(x.getDate() - (x.getDay() + 6) % 7); return ds(x);}
function shiftMonth(k, n){var p = k.split("-"), d = new Date(+p[0], +p[1] - 1 + n, 1); return d.getFullYear() + "-" + pad(d.getMonth() + 1);}
function monthLabel(k){var p = k.split("-"); return new Date(+p[0], +p[1] - 1, 1).toLocaleDateString("ru-RU", {month:"long", year:"numeric"});}
function tm(m){return pad(Math.floor(m / 60)) + ":" + pad(m % 60);}
function parseT(v){var m = /^(\d{2}):(\d{2})$/.exec(v || ""); if (!m) return NaN; var h = +m[1], mi = +m[2]; return (h > 23 || mi > 59) ? NaN : h * 60 + mi;}
function num(x){var n = Number(String(x).trim().replace(",", ".").replace(/\s/g, "")); return String(x).trim() === "" ? NaN : (isFinite(n) ? n : NaN);}
function money(t){return (t / 100).toLocaleString("ru-RU", {minimumFractionDigits:2, maximumFractionDigits:2});}
function hfmt(h){return (Math.round(h * 100) / 100).toString().replace(".", ",");}
function rd(a, b){return Math.floor((a + b / 2) / b);}
function pc(v, p){return rd(v * Math.round(p * 100), 10000);}
function toast(t, err){
  var el = $("toast"); el.textContent = t; el.className = "toast show" + (err ? " err" : "");
  clearTimeout(toastT); toastT = setTimeout(function(){el.className = "toast";}, 3500);
}
function findE(id){for (var i = 0; i < st.staff.length; i++) if (st.staff[i].id === id) return st.staff[i]; return null;}
function hue(e){return (e.id * 67) % 360;}
function days(){var a = []; for (var i = 0; i < 7; i++) a.push(addDays(wk, i)); return a;}
function maxRate(kind){return kind === "hourly" ? 1e5 : 1e7;}

/* ---------- Данные ---------- */
function okSet(s){
  function r(x, lo, hi){return typeof x === "number" && isFinite(x) && x >= lo && x <= hi;}
  function i(x, lo, hi){return Number.isInteger(x) && x >= lo && x <= hi;}
  return s && r(s.tax, 0, 100) && r(s.emp, 0, 100) && r(s.er, 0, 100) && r(s.pct, 0, 100) && s.tax + s.emp <= 100 &&
    r(s.norm, 1, 744) && r(s.otk, 1, 5) && i(s.min, 0, 20) && i(s.open, 0, 24) && i(s.close, 0, 24) && s.open < s.close && i(s.maxh, 1, 168);
}
function clean(r){
  if (!r || !Array.isArray(r.staff) || !Array.isArray(r.shifts)) return null;
  var ids = {}, staff = [];
  r.staff.forEach(function(e){
    if (!e || !Number.isInteger(e.id) || e.id < 1 || ids[e.id] || typeof e.name !== "string" || !e.name || !TYPES[e.kind]) return;
    if (typeof e.rate !== "number" || !isFinite(e.rate) || e.rate <= 0 || e.rate > maxRate(e.kind)) return;
    ids[e.id] = 1; staff.push({id:e.id, name:e.name.slice(0, 40), role:typeof e.role === "string" ? e.role.slice(0, 40) : "", kind:e.kind, rate:e.rate});
  });
  var shifts = r.shifts.filter(function(x){
    return x && ids[x.e] && /^\d{4}-\d{2}-\d{2}$/.test(x.d) && Number.isInteger(x.id) && Number.isInteger(x.s) && Number.isInteger(x.f) && x.s >= 0 && x.f <= 1440 && x.s < x.f;
  }).map(function(x){return {id:x.id, e:x.e, d:x.d, s:x.s, f:x.f};});
  var months = {};
  if (r.months && typeof r.months === "object") Object.keys(r.months).forEach(function(k){
    if (!/^\d{4}-(0[1-9]|1[0-2])$/.test(k)) return;
    var m = r.months[k] || {}, o = {sales:{}, adj:{}};
    staff.forEach(function(e){
      var a = m.sales && typeof m.sales === "object" ? m.sales[e.id] : undefined, b = m.adj && typeof m.adj === "object" ? m.adj[e.id] : undefined;
      if (e.kind === "sales" && typeof a === "number" && isFinite(a) && a >= 0 && a <= 1e9) o.sales[e.id] = a;
      if (e.kind === "hourly" && typeof b === "number" && isFinite(b) && b >= -744 && b <= 744) o.adj[e.id] = b;
    });
    months[k] = o;
  });
  var set = Object.assign({}, DEF, r.set || {}); if (!okSet(set)) set = Object.assign({}, DEF);
  var mx = 0; staff.forEach(function(e){mx = Math.max(mx, e.id);}); shifts.forEach(function(x){mx = Math.max(mx, x.id);});
  return {staff:staff, shifts:shifts, months:months, set:set, nid:mx + 1};
}
function sample(){
  var now = new Date(), y = now.getFullYear(), mo = now.getMonth(), n = new Date(y, mo + 1, 0).getDate(), k = ds(now).slice(0, 7);
  var s = {staff:[
    {id:1, name:"Айбек", role:"Администратор", kind:"office", rate:35000},
    {id:2, name:"Бермет", role:"Кассир", kind:"hourly", rate:200},
    {id:3, name:"Нурлан", role:"Продавец", kind:"sales", rate:20000}], shifts:[], months:{}, set:Object.assign({}, DEF), nid:100};
  for (var d = 1; d <= n; d++){
    var dt = new Date(y, mo, d), wd = (dt.getDay() + 6) % 7, date = ds(dt);
    if (wd < 5){
      s.shifts.push({id:s.nid++, e:1, d:date, s:540, f:1020});
      s.shifts.push({id:s.nid++, e:2, d:date, s:720, f:1260});
      if (wd % 2 === 0) s.shifts.push({id:s.nid++, e:3, d:date, s:540, f:1260});
    }
  }
  s.months[k] = {sales:{3:300000}, adj:{}};
  return s;
}
function load(){
  try{var s = clean(JSON.parse(localStorage.getItem(KEY))); if (s) return s;}catch(e){}
  return sample();
}
function save(){try{localStorage.setItem(KEY, JSON.stringify(st));}catch(e){}}
function mo(k){if (!st.months[k]) st.months[k] = {sales:{}, adj:{}}; return st.months[k];}

/* ---------- Расчёт зарплаты ---------- */
function shiftMin(id, k){var t = 0; st.shifts.forEach(function(x){if (x.e === id && x.d.slice(0, 7) === k) t += x.f - x.s;}); return t;}
function shiftCnt(id, k){return st.shifts.filter(function(x){return x.e === id && x.d.slice(0, 7) === k;}).length;}
function adjOf(e, k){var m = st.months[k]; return (m && m.adj && m.adj[e.id]) || 0;}
function hoursTotal(e, k){return Math.max(0, shiftMin(e.id, k) / 60 + adjOf(e, k));}
function salesOf(e, k){var m = st.months[k]; return (m && m.sales && m.sales[e.id]) || 0;}
function calc(e, k){
  var S = st.set, r = Math.round(e.rate * 100), g;
  if (e.kind === "office") g = r;
  else if (e.kind === "hourly"){
    var v = Math.round(hoursTotal(e, k) * 100), nh = Math.round(S.norm * 100), reg = Math.min(v, nh), ot = Math.max(v - nh, 0);
    g = rd(r * reg, 100) + rd(r * ot * Math.round(S.otk * 1000), 100000);
  } else g = r + pc(Math.round(salesOf(e, k) * 100), S.pct);
  var t = pc(g, S.tax), m = pc(g, S.emp);
  return {g:g, t:t, m:m, n:g - t - m, er:pc(g, S.er)};
}

/* ---------- Вкладка «Зарплата» ---------- */
function renderPay(){
  $("pLabel").textContent = monthLabel(pm);
  var T = {g:0, t:0, m:0, n:0, er:0};
  $("plist").innerHTML = st.staff.length ? st.staff.map(function(e){
    var c = calc(e, pm); T.g += c.g; T.t += c.t; T.m += c.m; T.n += c.n; T.er += c.er;
    var inp;
    if (e.kind === "office") inp = '<span class="meta">Фиксированный оклад</span>';
    else if (e.kind === "hourly") inp = '<span class="meta">Из смен: ' + hfmt(shiftMin(e.id, pm) / 60) + ' ч (' + shiftCnt(e.id, pm) + ' смен)</span>' +
      '<label>Корректировка, ч<input class="adj" data-id="' + e.id + '" inputmode="decimal" value="' + esc(adjOf(e, pm)) + '"></label>' +
      '<span class="meta">Итого: ' + hfmt(hoursTotal(e, pm)) + ' ч</span>';
    else inp = '<label>Продажи, сом<input class="sal" data-id="' + e.id + '" inputmode="decimal" value="' + esc(salesOf(e, pm)) + '"></label>';
    return '<div class="emp"><div class="eh"><div><b>' + esc(e.name) + '</b><div class="meta">' + esc(e.role) + (e.role ? " · " : "") + TYPES[e.kind] + ' · ' +
      money(Math.round(e.rate * 100)) + (e.kind === "hourly" ? " сом/ч" : " сом") + '</div></div>' +
      '<div style="text-align:right"><div class="meta">К выдаче</div><b>' + money(c.n) + '</b></div></div>' +
      '<div class="eb">' + inp + '<span class="meta">Начислено ' + money(c.g) + ' · Налог и взнос ' + money(c.t + c.m) + '</span></div></div>';
  }).join("") : '<div class="meta">Добавьте сотрудников на вкладке «Сотрудники»</div>';
  var any = st.staff.length > 0;
  $("sG").textContent = any ? money(T.g) : "—"; $("sN").textContent = any ? money(T.n) : "—";
  $("sT").textContent = any ? money(T.t + T.m) : "—"; $("sE").textContent = any ? money(T.er) : "—";
  var total = T.n + T.t + T.m + T.er;
  if (total <= 0){$("donut").innerHTML = '<div class="meta">Нет данных</div>'; return;}
  var items = [["К выдаче", T.n, "#54A24B"], ["Подоходный налог", T.t, "#E45756"], ["Взнос работника", T.m, "#F58518"], ["Взносы работодателя", T.er, "#B279A2"]];
  var acc = 0, stops = items.map(function(it){var a = acc / total * 100; acc += it[1]; return it[2] + " " + a + "% " + (acc / total * 100) + "%";});
  $("donut").innerHTML = '<div class="dn" style="background:conic