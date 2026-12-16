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
:root[data-theme="dark"]{
  --bg:#12151b;--card:#1a1f28;--text:#e8ebf0;--muted:#98a2b3;--line:#2c3340;--accent:#7aa5d2;
  --err:#fda29b;--errbg:#3a1a17;color-scheme:dark;
}
html{scroll-padding-top:env(safe-area-inset-top,0px)}
*,*::before,*::after{box-sizing:inherit}
body{margin:0;background:var(--bg);color:var(--text);font:15px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
main{max-width:920px;margin:0 auto;padding:20px 16px 40px}
h1{font-size:24px;margin:0 0 4px}
h2{font-size:16px;margin:0 0 12px}
.sub{color:var(--muted);margin:0 0 20px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;margin-bottom:16px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-bottom:16px}
.stat{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.stat small{color:var(--muted);display:block}
.stat b{font-size:22px}
.form{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;align-items:end}
label{display:flex;flex-direction:column;font-size:13px;color:var(--muted);gap:4px}
input,select,button{font:inherit;padding:9px 10px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--text);min-width:0}
button{cursor:pointer;background:var(--accent);color:#fff;border-color:transparent;font-weight:600}
button.del{background:transparent;color:var(--muted);border:1px solid var(--line);padding:4px 9px}
.err{display:none;margin-top:10px;padding:9px 12px;border-radius:8px;background:var(--errbg);color:var(--err)}
.err.show{display:block}
.scroll{overflow-x:auto}
table{width:100%;border-collapse:collapse}
td small{display:block;color:var(--muted);font-size:12px}
th,td{text-align:left;padding:9px 8px;border-bottom:1px solid var(--line)}
th{font-size:12px;color:var(--muted);font-weight:600;text-transform:uppercase;letter-spacing:.03em}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
tfoot td{font-weight:700;border-bottom:0}
.top td{background:color-mix(in srgb,var(--accent) 10%,transparent)}
.row{display:grid;grid-template-columns:130px 1fr;gap:12px;align-items:center;margin:10px 0}
.who b{display:block}.who span{font-size:12px;color:var(--muted)}
.bar{display:flex;align-items:center;gap:10px}
.track{display:flex;height:28px;border-radius:6px;overflow:hidden}
.seg{height:100%}
.val{white-space:nowrap;font-variant-numeric:tabular-nums;font-size:13px}
.legend{display:flex;flex-wrap:wrap;gap:14px;margin-top:14px;font-size:13px;color:var(--muted)}
.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}
.empty{color:var(--muted);padding:12px 0}
@media (max-width:520px){
  .row{grid-template-columns:1fr;gap:4px}
  .card{padding:12px}
  th,td{padding:8px 4px;font-size:13px}
  th{font-size:11px}
  td small{font-size:11px}
}
</style>
</head>
<body>
<main>
  <h1>Расчёт зарплаты</h1>
  <p class="sub">Три вида оплаты труда: оклад, часы со сверхурочными (свыше 160 ч — ×1,5) и оклад + 5 % от продаж.</p>

  <div class="stats">
    <div class="stat"><small>Общий фонд зарплаты</small><b id="total">—</b></div>
    <div class="stat"><small>Наибольшая зарплата</small><b id="top">—</b></div>
  </div>

  <section class="card">
    <h2>Добавить сотрудника</h2>
    <div class="form" id="form">
      <label>Имя<input id="name" placeholder="Например, Айбек"></label>
      <label>Тип
        <select id="kind">
          <option value="office">Офис (оклад)</option>
          <option value="hourly">Почасовик</option>
          <option value="sales">Продажи</option>
        </select>
      </label>
      <label><span id="rateLbl">Оклад, сом</span><input id="rate" inputmode="decimal" placeholder="35000"></label>
      <label id="extraWrap" hidden><span id="extraLbl"></span><input id="extra" inputmode="decimal"></label>
      <button type="button" id="add">Добавить</button>
    </div>
    <div class="err" id="err" role="alert"></div>
  </section>

  <section class="card">
    <h2>Ведомость</h2>
    <div class="scroll"><table>
      <thead><tr><th>Сотрудник</th><th class="n">Ставка / оклад</th><th>Параметр</th><th class="n">Зарплата, сом</th><th></th></tr></thead>
      <tbody id="body"></tbody>
      <tfoot id="foot"></tfoot>
    </table></div>
  </section>

  <section class="card">
    <h2>Диаграмма: из чего складывается зарплата</h2>
    <div id="chart"></div>
    <div class="legend" id="legend"></div>
  </section>
</main>

<script>
"use strict";
var NORM_HOURS = 160, OVERTIME_K = 1.5, PERCENT = 5;
var STORAGE_KEY = "salary-staff-v1";
var TITLES = {office:"Офис", hourly:"Почасовик", sales:"Продажи"};
var COLORS = {"Оклад":"var(--c-base)","Часы по ставке":"var(--c-hours)","Сверхурочные":"var(--c-over)","Бонус с продаж":"var(--c-bonus)"};
var DEFAULT_STAFF = [
  {id:1,name:"Айбек",kind:"office",rate:35000},
  {id:2,name:"Бермет",kind:"hourly",rate:200,extra:180},
  {id:3,name:"Нурлан",kind:"sales",rate:20000,extra:300000}
];
var staff = [];
var nextId = 1;

function $(id){return document.getElementById(id);}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function money(t){return (t/100).toLocaleString("ru-RU",{minimumFractionDigits:2,maximumFractionDigits:2});}

/* Сохранение. Если хранилище недоступно (приватный режим, встроенный просмотр),
   приложение продолжает работать, просто без сохранения. */
function validEmployee(e){
  return e && typeof e.name === "string" && TITLES[e.kind] &&
    isFinite(e.rate) && e.rate > 0 &&
    (e.kind === "office" || (isFinite(e.extra) && e.extra >= 0));
}
function loadStaff(){
  try{
    var raw = localStorage.getItem(STORAGE_KEY);
    if (raw === null) return DEFAULT_STAFF.slice();
    var data = JSON.parse(raw);
    if (!Array.isArray(data)) return DEFAULT_STAFF.slice();
    return data.filter(validEmployee);
  }catch(err){
    return DEFAULT_STAFF.slice();
  }
}
function saveStaff(){
  try{
    localStorage.setItem(STORAGE_KEY, JSON.stringify(staff));
  }catch(err){
    /* хранилище недоступно: работаем без сохранения */
  }
}

/* Деньги считаем в целых тыйынах, чтобы не получить ошибок округления float. */
function parseNum(raw, field, positive){
  var s = String(raw).trim().replace(",", ".").replace(/\s/g, "");
  if (s === "") throw new Error(field + ": введите число");
  var n = Number(s);
  if (!isFinite(n)) throw new Error(field + ": нужно конечное число");
  if (positive && n <= 0) throw new Error(field + ": должно быть больше 0");
  if (!positive && n < 0) throw new Error(field + ": не может быть отрицательным");
  if (n > 1e9) throw new Error(field + ": слишком большое значение");
  return n;
}
function roundDiv(num, den){return Math.floor((num + den / 2) / den);}

function parts(e){
  var r = Math.round(e.rate * 100);
  if (e.kind === "office") return [["Оклад", r]];
  if (e.kind === "hourly"){
    var h = Math.round(e.extra * 100);            // сотые доли часа
    var reg = Math.min(h, NORM_HOURS * 100), ot = Math.max(h - NORM_HOURS * 100, 0);
    return [["Часы по ставке", roundDiv(r * reg, 100)],
            ["Сверхурочные", roundDiv(r * ot * 3, 200)]];
  }
  var s = Math.round(e.extra * 100);
  return [["Оклад", r], ["Бонус с продаж", roundDiv(s * PERCENT, 100)]];
}
function salary(e){return parts(e).reduce(function(a,p){return a + p[1];}, 0);}

function render(){
  var rows = staff.map(function(e){return {e:e, s:salary(e)};});
  var total = rows.reduce(function(a,x){return a + x.s;}, 0);
  var best = rows.length ? Math.max.apply(null, rows.map(function(x){return x.s;})) : 0;
  var tops = rows.filter(function(x){return x.s === best;}).map(function(x){return x.e.name;});

  $("total").textContent = rows.length ? money(total) + " сом" : "—";
  $("top").textContent = rows.length ? tops.join(", ") + " · " + money(best) : "—";

  $("body").innerHTML = rows.length ? rows.map(function(x){
    var e = x.e, p = e.kind === "hourly" ? e.extra + " ч" :
      e.kind === "sales" ? "продажи " + e.extra.toLocaleString("ru-RU") : "фикс. оклад";
    return '<tr class="' + (x.s === best ? "top" : "") + '"><td>' + esc(e.name) + (x.s === best ? " ★" : "") +
      '<small>' + TITLES[e.kind] + '</small></td><td class="n">' + money(Math.round(e.rate*100)) +
      '</td><td>' + esc(p) + '</td><td class="n">' + money(x.s) +
      '</td><td><button class="del" data-id="' + e.id + '" aria-label="Удалить ' + esc(e.name) + '">✕</button></td></tr>';
  }).join("") : '<tr><td colspan="5" class="empty">Ведомость пуста</td></tr>';
  $("foot").innerHTML = rows.length ? '<tr><td colspan="3">Общий фонд</td><td class="n">' + money(total) + '</td><td></td></tr>' : "";

  var sorted = rows.slice().sort(function(a,b){return b.s - a.s;}), used = {};
  $("chart").innerHTML = sorted.length ? sorted.map(function(x){
    var segs = parts(x.e).filter(function(p){return p[1] > 0;}).map(function(p){
      used[p[0]] = 1;
      return '<div class="seg" title="' + p[0] + ': ' + money(p[1]) + '" style="width:' + (p[1] / x.s * 100) + '%;background:' + COLORS[p[0]] + '"></div>';
    }).join("");
    return '<div class="row"><div class="who"><b>' + esc(x.e.name) + '</b><span>' + TITLES[x.e.kind] + '</span></div>' +
      '<div class="bar"><div class="track" style="flex:1 1 0">' + '<div style="display:flex;width:' + (x.s / best * 100) + '%">' + segs + '</div></div>' +
      '<span class="val">' + money(x.s) + (x.s === best ? " ★" : "") + '</span></div></div>';
  }).join("") : '<div class="empty">Нет данных</div>';
  $("legend").innerHTML = Object.keys(COLORS).filter(function(k){return used[k];}).map(function(k){
    return '<span><i style="background:' + COLORS[k] + '"></i>' + k + '</span>';
  }).join("");
}

function syncForm(){
  var k = $("kind").value;
  $("rateLbl").textContent = k === "hourly" ? "Ставка за час, сом" : "Оклад, сом";
  $("extraWrap").hidden = k === "office";
  $("extraLbl").textContent = k === "hourly" ? "Отработано часов" : "Продажи за месяц, сом";
}
function showErr(msg){var el = $("err"); el.textContent = msg || ""; el.classList.toggle("show", !!msg);}

$("kind").addEventListener("change", syncForm);
function addEmployee(){
  try{
    var name = $("name").value.trim();
    if (!name) throw new Error("Имя: не может быть пустым");
    var kind = $("kind").value;
    var e = {id:nextId, name:name.slice(0, 40), kind:kind, rate:parseNum($("rate").value, kind === "hourly" ? "Ставка" : "Оклад", true)};
    if (kind === "hourly") e.extra = parseNum($("extra").value, "Часы", false);
    if (kind === "sales") e.extra = parseNum($("extra").value, "Продажи", false);
    nextId++; staff.push(e); showErr("");
    $("name").value = ""; $("rate").value = ""; $("extra").value = "";
    saveStaff();
    render();
  }catch(err){showErr(err.message);}
}
$("add").addEventListener("click", addEmployee);
$("form").addEventListener("keydown", function(ev){
  if (ev.key === "Enter" && ev.target.tagName === "INPUT"){ev.preventDefault(); addEmployee();}
});
$("body").addEventListener("click", function(ev){
  var b = ev.target.closest("button[data-id]");
  if (!b) return;
  staff = staff.filter(function(e){return String(e.id) !== b.dataset.id;});
  saveStaff();
  render();
});

staff = loadStaff();
nextId = staff.reduce(function(m, e){return Math.max(m, Number(e.id) || 0);}, 0) + 1;
syncForm(); render();
</script>
</body>
</html>