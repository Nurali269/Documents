<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>График смен</title>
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
.bar{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.wk{display:flex;align-items:center;gap:10px;margin-bottom:14px}
.wk b{flex:1;text-align:center}
.meta{color:var(--muted);font-size:12px}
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
.erow{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:6px 0;border-bottom:1px solid var(--line)}
.toast{position:fixed;left:12px;right:12px;bottom:14px;max-width:520px;margin:0 auto;padding:10px 14px;border-radius:10px;background:var(--text);color:var(--bg);display:none;z-index:9}
.toast.show{display:block}.toast.err{background:#fef3f2;color:#b42318;border:1px solid #b42318}
@media print{.noprint{display:none}body{background:#fff;color:#000}.card{border:0;padding:0}}
</style>
</head>
<body>
<main>
  <h1>График смен</h1>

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
    <div class="meta" style="margin-top:6px">Конец «00:00» означает полночь. Смены, которые идут через полночь, разбейте на две.</div>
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

  <div class="card">
    <h2>Загрузка по часам</h2>
    <div id="heat"></div>
    <div id="gaps"></div>
  </div>

  <div class="card">
    <h2>Часы за неделю</h2>
    <div id="hours"></div>
  </div>

  <div class="card noprint">
    <h2>Сотрудники</h2>
    <div class="grid">
      <label>Имя<input id="eName" maxlength="40" placeholder="Например, Айбек"></label>
      <label>Должность<input id="eRole" maxlength="40" placeholder="Необязательно"></label>
      <button id="addEmp">Добавить</button>
    </div>
    <div id="elist" style="margin-top:8px"></div>
  </div>

  <div class="card noprint">
    <h2>Правила графика</h2>
    <div class="grid">
      <label>Минимум людей в смене<input id="sMin" inputmode="numeric"></label>
      <label>Открытие, час<input id="sOpen" inputmode="numeric"></label>
      <label>Закрытие, час<input id="sClose" inputmode="numeric"></label>
      <label>Лимит часов в неделю<input id="sMax" inputmode="numeric"></label>
      <button id="saveSet">Сохранить</button>
    </div>
    <div class="meta" style="margin-top:6px">Часы с нехваткой людей подсвечиваются красным и попадают в список пробелов.</div>
  </div>
</main>
<div id="toast" class="toast" role="status"></div>

<script>
"use strict";
var KEY = "shifts-v1", DN = ["Пн","Вт","Ср","Чт","Пт","Сб","Вс"];
var DEFSET = {min:1, open:9, close:21, maxh:40};
var st = load(), wk = mondayOf(new Date()), armed = null, armT = null, toastT = null;

function $(i){return document.getElementById(i);}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function pad(n){return n < 10 ? "0" + n : "" + n;}
function ds(d){return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());}
function pd(s){var p = s.split("-"); return new Date(+p[0], +p[1] - 1, +p[2]);}
function addDays(s, n){var d = pd(s); d.setDate(d.getDate() + n); return ds(d);}
function mondayOf(d){var x = new Date(d.getFullYear(), d.getMonth(), d.getDate()); x.setDate(x.getDate() - (x.getDay() + 6) % 7); return ds(x);}
function tm(m){return pad(Math.floor(m / 60)) + ":" + pad(m % 60);}
function parseT(v){
  var m = /^(\d{2}):(\d{2})$/.exec(v || ""); if (!m) return NaN;
  var h = +m[1], mi = +m[2]; return (h > 23 || mi > 59) ? NaN : h * 60 + mi;
}
function toast(t, err){
  var el = $("toast"); el.textContent = t; el.className = "toast show" + (err ? " err" : "");
  clearTimeout(toastT); toastT = setTimeout(function(){el.className = "toast";}, 3500);
}
function findE(id){for (var i = 0; i < st.emps.length; i++) if (st.emps[i].id === id) return st.emps[i]; return null;}
function hue(e){return (e.id * 67) % 360;}
function days(){var a = []; for (var i = 0; i < 7; i++) a.push(addDays(wk, i)); return a;}

/* ---------- Данные ---------- */
function okSet(s){
  return s && Number.isInteger(s.min) && s.min >= 0 && s.min <= 20 && Number.isInteger(s.open) && Number.isInteger(s.close) &&
    s.open >= 0 && s.close <= 24 && s.open < s.close && Number.isInteger(s.maxh) && s.maxh >= 1 && s.maxh <= 168;
}
function clean(r){
  if (!r || !Array.isArray(r.emps) || !Array.isArray(r.shifts)) return null;
  var emps = r.emps.filter(function(e){return e && Number.isInteger(e.id) && e.id > 0 && typeof e.name === "string" && e.name;})
    .map(function(e){return {id:e.id, name:e.name.slice(0, 40), role:typeof e.role === "string" ? e.role.slice(0, 40) : ""};});
  var ids = {}; emps.forEach(function(e){ids[e.id] = 1;});
  var shifts = r.shifts.filter(function(x){
    return x && ids[x.e] && /^\d{4}-\d{2}-\d{2}$/.test(x.d) && Number.isInteger(x.id) && Number.isInteger(x.s) && Number.isInteger(x.f) && x.s >= 0 && x.f <= 1440 && x.s < x.f;
  }).map(function(x){return {id:x.id, e:x.e, d:x.d, s:x.s, f:x.f};});
  var set = Object.assign({}, DEFSET, r.set || {}); if (!okSet(set)) set = Object.assign({}, DEFSET);
  var mx = 0; emps.forEach(function(e){mx = Math.max(mx, e.id);}); shifts.forEach(function(x){mx = Math.max(mx, x.id);});
  return {emps:emps, shifts:shifts, set:set, nid:mx + 1};
}
function sample(){
  var m = mondayOf(new Date()), s = {emps:[{id:1, name:"Айбек", role:"Администратор"}, {id:2, name:"Бермет", role:"Кассир"}, {id:3, name:"Нурлан", role:"Продавец"}], shifts:[], set:Object.assign({}, DEFSET), nid:1};
  var pat = {1:[540, 1020], 2:[720, 1260], 3:[540, 1260]};
  [1, 2, 3].forEach(function(e){for (var i = 0; i < 5; i++){if (e === 3 && i % 2 === 1) continue; s.shifts.push({id:s.nid++, e:e, d:addDays(m, i), s:pat[e][0], f:pat[e][1]});}});
  s.nid += 10; return s;
}
function load(){
  try{var s = clean(JSON.parse(localStorage.getItem(KEY))); if (s) return s;}catch(e){}
  return sample();
}
function save(){try{localStorage.setItem(KEY, JSON.stringify(st));}catch(e){}}

/* ---------- Расчёты ---------- */
function counts(day){
  var c = []; for (var h = 0; h < 24; h++) c.push(0);
  st.shifts.forEach(function(x){if (x.d === day) for (var h = 0; h < 24; h++) if (x.s < (h + 1) * 60 && x.f > h * 60) c[h]++;});
  return c;
}
function weekHours(id){
  var ds7 = days(), t = 0;
  st.shifts.forEach(function(x){if (x.e === id && ds7.indexOf(x.d) >= 0) t += x.f - x.s;});
  return t / 60;
}

/* ---------- Отрисовка ---------- */
function render(){
  var D = days(), td = ds(new Date());
  var a = pd(D[0]), b = pd(D[6]);
  var lab = a.toLocaleDateString("ru-RU", {day:"numeric", month:"long"}) + " — " + b.toLocaleDateString("ru-RU", {day:"numeric", month:"long", year:"numeric"});
  $("wkLabel").textContent = lab; $("printTitle").textContent = lab;

  var selE = $("fEmp").value, selD = $("fDay").value;
  $("fEmp").innerHTML = st.emps.map(function(e){return '<option value="' + e.id + '">' + esc(e.name) + '</option>';}).join("");
  if (selE && findE(+selE)) $("fEmp").value = selE;
  $("fDay").innerHTML = D.map(function(d, i){return '<option value="' + d + '">' + DN[i] + " " + pd(d).getDate() + '</option>';}).join("");
  $("fDay").value = D.indexOf(selD) >= 0 ? selD : (D.indexOf(td) >= 0 ? td : D[0]);

  var h = '<thead><tr><th>Сотрудник</th>' + D.map(function(d, i){return '<th class="' + (d === td ? 'today' : '') + '">' + DN[i] + ' ' + pd(d).getDate() + '</th>';}).join("") + '</tr></thead><tbody>';
  h += st.emps.length ? st.emps.map(function(e){
    var hrs = weekHours(e.id);
    var r = '<tr><td class="nm"><b>' + esc(e.name) + '</b><div class="meta">' + esc(e.role) + '</div><div class="meta' + (hrs > st.set.maxh ? ' over' : '') + '">' + hrs.toFixed(1).replace(".0", "") + ' ч</div></td>';
    D.forEach(function(d){
      var sh = st.shifts.filter(function(x){return x.e === e.id && x.d === d;}).sort(function(p, q){return p.s - q.s;});
      r += '<td class="' + (d === td ? 'today' : '') + '">' + sh.map(function(x){
        return '<button class="chip noprint-btn" style="background:hsl(' + hue(e) + ' 55% 42%)" data-sid="' + x.id + '">' + (armed === "s" + x.id ? "Удалить?" : tm(x.s) + "–" + tm(x.f)) + '</button>';
      }).join("") + '<button class="plus noprint" data-e="' + e.id + '" data-d="' + d + '" aria-label="Добавить смену">+</button></td>';
    });
    return r + '</tr>';
  }).join("") : '<tr><td colspan="8" class="meta">Добавьте сотрудников ниже</td></tr>';
  $("tbl").innerHTML = h + '</tbody>';

  renderHeat(D); renderHours(); renderEmps();
  $("sMin").value = st.set.min; $("sOpen").value = st.set.open; $("sClose").value = st.set.close; $("sMax").value = st.set.maxh;
}
function renderHeat(D){
  var lo = st.set.open, hi = st.set.close;
  st.shifts.forEach(function(x){if (D.indexOf(x.d) >= 0){lo = Math.min(lo, Math.floor(x.s / 60)); hi = Math.max(hi, Math.ceil(x.f / 60));}});
  var n = hi - lo, all = D.map(counts), mx = 1;
  all.forEach(function(c){c.forEach(function(v){mx = Math.max(mx, v);});});
  var h = '<div class="scroll"><div class="hm" style="grid-template-columns:38px repeat(' + n + ',minmax(18px,1fr));min-width:' + (38 + n * 20) + 'px"><div></div>';
  for (var k = lo; k < hi; k++) h += '<div class="hh">' + k + '</div>';
  var gaps = [];
  D.forEach(function(d, i){
    h += '<div class="hd">' + DN[i] + '</div>';
    var run = null;
    for (var k2 = lo; k2 < hi; k2++){
      var v = all[i][k2], open = k2 >= st.set.open && k2 < st.set.close, low = open && v < st.set.min;
      var style = v > 0 && !low ? ' style="background:color-mix(in srgb,var(--accent) ' + Math.round(25 + 65 * v / mx) + '%,transparent)"' : '';
      h += '<div class="hc' + (low ? ' low' : '') + '"' + style + ' title="' + DN[i] + ' ' + k2 + ':00 — людей: ' + v + '">' + (v || "") + '</div>';
      if (low){if (!run) run = {d:i, a:k2, min:v}; run.b = k2 + 1; run.min = Math.min(run.min, v);}
      else if (run){gaps.push(run); run = null;}
    }
    if (run) gaps.push(run);
  });
  $("heat").innerHTML = h + '</div></div><div class="meta" style="margin-top:6px">Число в клетке: сколько человек на смене в этот час. Красная рамка: людей меньше минимума.</div>';
  $("gaps").innerHTML = st.set.min === 0 ? '' : gaps.length ?
    '<div class="warn"><b>Пробелы в графике (' + gaps.length + '):</b><br>' + gaps.map(function(g){return DN[g.d] + ' ' + g.a + ':00–' + g.b + ':00, нужно ' + st.set.min + ', есть ' + g.min;}).join("<br>") + '</div>' :
    '<div class="ok">Пробелов нет: в рабочие часы на неделе всегда хватает людей.</div>';
}
function renderHours(){
  var mx = st.set.maxh;
  st.emps.forEach(function(e){mx = Math.max(mx, weekHours(e.id));});
  $("hours").innerHTML = st.emps.length ? st.emps.map(function(e){
    var hrs = weekHours(e.id), over = hrs > st.set.maxh;
    return '<div class="hb"><span>' + esc(e.name) + '</span><div class="tr"><div class="fl" style="width:' + (hrs / mx * 100) + '%;background:' + (over ? 'var(--bad)' : 'hsl(' + hue(e) + ' 55% 42%)') +
      '"></div><div class="lim" style="left:' + (st.set.maxh / mx * 100) + '%" title="Лимит"></div></div><span class="' + (over ? 'over' : '') + '">' + hrs.toFixed(1).replace(".0", "") + ' ч</span></div>';
  }).join("") + '<div class="meta">Чёрная черта: лимит ' + st.set.maxh + ' ч в неделю.</div>' : '<div class="meta">Нет данных</div>';
}
function renderEmps(){
  $("elist").innerHTML = st.emps.map(function(e){
    return '<div class="erow"><span><b>' + esc(e.name) + '</b> <span class="meta">' + esc(e.role) + '</span></span><button class="ghost" data-de="' + e.id + '">' + (armed === "e" + e.id ? "Точно? Ещё раз" : "Удалить") + '</button></div>';
  }).join("") || '<div class="meta">Пока никого нет</div>';
}
function arm(key){
  armed = key; clearTimeout(armT);
  armT = setTimeout(function(){armed = null; render();}, 3500);
}

/* ---------- Действия ---------- */
function addShift(){
  var e = +$("fEmp").value, d = $("fDay").value, s = parseT($("fS").value), f = parseT($("fF").value);
  if (!findE(e)) return toast("Сначала добавьте сотрудника", true);
  if (isNaN(s) || isNaN(f)) return toast("Укажите время начала и конца", true);
  if (f === 0 && s > 0) f = 1440;
  if (f <= s) return toast("Конец смены должен быть позже начала", true);
  if (f - s > 16 * 60) return toast("Смена длиннее 16 часов", true);
  var clash = st.shifts.filter(function(x){return x.e === e && x.d === d && s < x.f && x.s < f;})[0];
  if (clash) return toast("Пересекается со сменой " + tm(clash.s) + "–" + tm(clash.f), true);
  st.shifts.push({id:st.nid++, e:e, d:d, s:s, f:f}); save(); render(); toast("Смена добавлена");
}
function addEmp(){
  var n = $("eName").value.trim();
  if (!n) return toast("Введите имя", true);
  if (st.emps.length >= 40) return toast("Не больше 40 сотрудников", true);
  st.emps.push({id:st.nid++, name:n.slice(0, 40), role:$("eRole").value.trim().slice(0, 40)});
  $("eName").value = ""; $("eRole").value = ""; save(); render();
}
function saveSet(){
  var s = {min:Number($("sMin").value), open:Number($("sOpen").value), close:Number($("sClose").value), maxh:Number($("sMax").value)};
  if (!okSet(s)) return toast("Проверьте числа: открытие меньше закрытия (0–24), лимит 1–168", true);
  st.set = s; save(); render(); toast("Правила сохранены");
}
function copyPrev(){
  var prev = [0, 1, 2, 3, 4, 5, 6].map(function(i){return addDays(wk, i - 7);}), n = 0, skipped = 0;
  st.shifts.filter(function(x){return prev.indexOf(x.d) >= 0;}).forEach(function(x){
    var d = addDays(x.d, 7);
    var clash = st.shifts.some(function(y){return y.e === x.e && y.d === d && x.s < y.f && y.s < x.f;});
    if (clash) skipped++; else {st.shifts.push({id:st.nid++, e:x.e, d:d, s:x.s, f:x.f}); n++;}
  });
  save(); render(); toast(n ? "Скопировано смен: " + n + (skipped ? ", пропущено: " + skipped : "") : "В прошлой неделе нет смен для копирования", !n);
}
function csvCell(v){
  var s = String(v); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s;
  return /[";\n\r]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
}
function exportCsv(){
  var D = days(), rows = [["Сотрудник", "Должность", "Дата", "Начало", "Конец", "Часы"]];
  st.shifts.filter(function(x){return D.indexOf(x.d) >= 0;}).sort(function(p, q){return p.d < q.d ? -1 : p.d > q.d ? 1 : p.s - q.s;}).forEach(function(x){
    var e = findE(x.e); rows.push([e.name, e.role, pd(x.d).toLocaleDateString("ru-RU"), tm(x.s), tm(x.f), ((x.f - x.s) / 60).toFixed(2).replace(".", ",")]);
  });
  if (rows.length === 1) return toast("На этой неделе нет смен", true);
  try{
    var blob = new Blob(["\uFEFF" + rows.map(function(r){return r.map(csvCell).join(";");}).join("\r\n")], {type:"text/csv;charset=utf-8"});
    var a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = "smeny-" + wk + ".csv";
    document.body.appendChild(a); a.click(); a.remove(); setTimeout(function(){URL.revokeObjectURL(a.href);}, 1000);
    toast("Файл CSV сформирован");
  }catch(e){toast("Скачивание недоступно здесь. Откройте файл в браузере.", true);}
}

/* ---------- События ---------- */
$("prev").addEventListener("click", function(){wk = addDays(wk, -7); render();});
$("next").addEventListener("click", function(){wk = addDays(wk, 7); render();});
$("today").addEventListener("click", function(){wk = mondayOf(new Date()); render();});
$("addShift").addEventListener("click", addShift);
$("addEmp").addEventListener("click", addEmp);
$("saveSet").addEventListener("click", saveSet);
$("copyPrev").addEventListener("click", copyPrev);
$("csv").addEventListener("click", exportCsv);
$("print").addEventListener("click", function(){try{window.print();}catch(e){toast("Печать недоступна здесь", true);}});
$("eName").addEventListener("keydown", function(e){if (e.key === "Enter") addEmp();});
$("tbl").addEventListener("click", function(ev){
  var c = ev.target.closest("button.chip"), p = ev.target.closest("button.plus");
  if (c){
    var id = +c.dataset.sid;
    if (armed === "s" + id){st.shifts = st.shifts.filter(function(x){return x.id !== id;}); armed = null; save(); render();}
    else {arm("s" + id); render();}
  } else if (p){
    $("fEmp").value = p.dataset.e; $("fDay").value = p.dataset.d;
    try{$("formCard").scrollIntoView({behavior:"smooth", block:"start"}); $("fS").focus();}catch(e){}
  }
});
$("elist").addEventListener("click", function(ev){
  var b = ev.target.closest("button[data-de]"); if (!b) return;
  var id = +b.dataset.de;
  if (armed === "e" + id){
    st.emps = st.emps.filter(function(e){return e.id !== id;}); st.shifts = st.shifts.filter(function(x){return x