<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#4C78A8">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Зарплата">
<link rel="icon" id="icon" href="data:,">
<link rel="apple-touch-icon" id="touchIcon" href="data:,">
<title>Расчёт зарплаты</title>
<style>
:root{
  box-sizing:border-box;
  padding-top:env(safe-area-inset-top,0px);
  padding-bottom:env(safe-area-inset-bottom,0px);
  --bg:#f6f7f9;--card:#fff;--text:#1d2330;--muted:#667085;--line:#e4e7ec;--accent:#4C78A8;
  --c-base:#4C78A8;--c-hours:#72B7B2;--c-over:#F58518;--c-bonus:#54A24B;--err:#b42318;--errbg:#fef3f2;
  --d-net:#54A24B;--d-tax:#E45756;--d-emp:#F58518;--d-er:#B279A2;--c-prem:#B279A2;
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
.brand{display:flex;gap:12px;align-items:center;margin-bottom:12px}
.brand img{max-height:52px;max-width:120px;object-fit:contain;border-radius:8px}
.brand .sub{margin:0}
.av{display:inline-flex;width:36px;height:36px;border-radius:50%;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:13px;flex:none}
.who2{display:flex;gap:10px;align-items:center;min-width:0}
.dwrap{display:flex;flex-wrap:wrap;gap:20px;align-items:center}
.dn{width:150px;height:150px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none}
.dn-in{width:100px;height:100px;border-radius:50%;background:var(--card);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:4px}
.dn-in b{font-size:13px;overflow-wrap:anywhere}.dn-in small{font-size:10px;color:var(--muted)}
.dl{flex:1;min-width:200px}
.dl div{display:flex;gap:8px;align-items:baseline;margin:6px 0;font-size:13px;flex-wrap:wrap}
.dl i{width:12px;height:12px;border-radius:3px;display:inline-block;flex:none}
.dl span{color:var(--muted)}
.tr{display:flex;gap:6px;align-items:flex-end}
.tc{background:none;border:0;color:var(--text);padding:4px 2px;flex:1;display:flex;flex-direction:column;align-items:center;gap:4px;min-width:0;font-weight:500;border-radius:8px}
.tc.cur{background:color-mix(in srgb,var(--accent) 12%,transparent)}
.tv{font-size:10px;color:var(--muted);white-space:nowrap}
.tbw{height:110px;display:flex;align-items:flex-end;width:100%}
.tb{width:100%;background:color-mix(in srgb,var(--accent) 30%,transparent);border-radius:6px 6px 0 0;display:flex;align-items:flex-end}
.tn{width:100%;background:var(--accent);border-radius:6px 6px 0 0}
.tl{font-size:12px;text-transform:capitalize}
.slogo{max-height:56px;max-width:160px;object-fit:contain;display:block;margin-bottom:8px}
.slip.wide{max-width:820px}
.tscroll{overflow-x:auto}
.reg{width:100%;border-collapse:collapse;font-size:13px;margin:10px 0}
.reg th,.reg td{padding:6px 4px;border-bottom:1px solid var(--line);text-align:left}
.reg .n{text-align:right;font-variant-numeric:tabular-nums}
.reg tr.b td{font-weight:700}
.reg td.sg{min-width:90px}
#logoPrev{max-height:48px;max-width:120px;object-fit:contain;border-radius:6px}
[hidden]{display:none!important}
.lock{position:fixed;inset:0;background:var(--bg);z-index:50;display:flex;align-items:center;justify-content:center;padding:20px}
.lockbox{width:100%;max-width:320px;text-align:center}
.lockbox input{width:100%;text-align:center;font-size:22px;letter-spacing:.3em;margin:12px 0}
body.locked main,body.locked .slip-wrap{display:none}
.banner{display:flex;gap:10px;align-items:center;justify-content:space-between;flex-wrap:wrap;background:var(--errbg);color:var(--err);border:1px solid var(--err);border-radius:12px;padding:10px 14px;margin-bottom:16px}
.adj{margin:0 0 8px}
.adj .grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:8px}
.adj .grid3 input{width:100%}
.log{max-height:260px;overflow:auto;font-size:13px}
.log div{padding:6px 0;border-bottom:1px solid var(--line)}
.log time{color:var(--muted);display:block;font-size:11px}
.neg{color:var(--err)}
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
  .tscroll{overflow:visible}
}
</style>
</head>
<body>
<main>
  <div class="brand">
    <img id="brandLogo" alt="" hidden>
    <div>
      <h1 id="title">Расчёт зарплаты</h1>
      <p class="sub">Оклад, почасовая оплата со сверхурочными и оклад + процент от продаж. Налоги и взносы настраиваются ниже.</p>
    </div>
  </div>

  <div class="banner" id="bkBanner" hidden>
    <span id="bkText"></span>
    <button type="button" id="bkGo" class="small">Сделать копию</button>
  </div>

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
      <button type="button" id="regBtn" class="ghost">Печать ведомости</button>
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
    <h2>Структура расходов на зарплату</h2>
    <div id="donut" class="dwrap"></div>
  </section>

  <section class="card">
    <h2>Динамика по месяцам</h2>
    <div id="trend"></div>
    <p class="note">Светлый столбец: начислено, тёмная часть: к выдаче. Показаны месяцы, в которых вы работали. Нажмите на месяц, чтобы открыть его.</p>
  </section>

  <section class="card">
    <details id="settings">
      <summary>Настройки расчёта</summary>
      <div class="grid" style="margin-top:12px">
        <label>Название организации (для листка)<input id="s_org" maxlength="60"></label>
        <label>Пометка на документах<input id="s_note" maxlength="120" placeholder="Например: ставки проверены бухгалтером, дата"></label>
        <label>Подоходный налог, %<input id="s_tax" inputmode="decimal"></label>
        <label>Взнос работника в Соцфонд, %<input id="s_emp" inputmode="decimal"></label>
        <label>Взнос работодателя, %<input id="s_er" inputmode="decimal"></label>
        <label>Норма часов в месяц<input id="s_norm" inputmode="decimal"></label>
        <label>Коэффициент сверхурочных<input id="s_otk" inputmode="decimal"></label>
        <label>Бонус с продаж, %<input id="s_pct" inputmode="decimal"></label>
        <div style="grid-column:1/-1">
          <span class="meta" style="margin-bottom:6px">Логотип организации (для шапки и листков)</span>
          <div class="bar2" style="margin:0;align-items:center">
            <img id="logoPrev" alt="" hidden>
            <button type="button" id="logoBtn" class="ghost small">Загрузить логотип</button>
            <button type="button" id="logoDel" class="ghost small" hidden>Убрать</button>
            <input type="file" id="logoFile" accept="image/png,image/jpeg" hidden>
          </div>
        </div>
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
    <p class="note">Данные хранятся только в этом браузере на этом устройстве. Делайте копию регулярно. Загрузка копии заменяет текущие данные. PIN в копию не входит.</p>
  </section>

  <section class="card">
    <h2>Безопасность</h2>
    <div class="grid">
      <label id="pinOldWrap">Текущий PIN<input id="pinOld" type="password" inputmode="numeric" maxlength="8" autocomplete="off"></label>
      <label>Новый PIN (4–8 цифр)<input id="pinNew" type="password" inputmode="numeric" maxlength="8" autocomplete="off"></label>
      <button type="button" id="pinSet">Установить PIN</button>
      <button type="button" id="pinOff" class="ghost" hidden>Снять PIN</button>
      <button type="button" id="lockNow" class="ghost" hidden>Заблокировать сейчас</button>
    </div>
    <p class="note">PIN закрывает доступ к программе на этом устройстве, включая автоблокировку через 5 минут без действий. Сами данные в браузере не шифруются, поэтому PIN защищает от посторонних глаз, но не от специалиста с доступом к устройству.</p>
  </section>

  <section class="card">
    <h2>Журнал изменений</h2>
    <div class="log" id="log"></div>
    <p class="note">Здесь записывается, что и когда менялось: сотрудники, ставки, часы, премии, закрытие месяцев, настройки. Хранятся последние 300 записей.</p>
  </section>
</main>

<div id="lock" class="lock" hidden>
  <div class="lockbox">
    <h2>Введите PIN</h2>
    <input id="lockPin" type="password" inputmode="numeric" autocomplete="off" maxlength="8" placeholder="••••">
    <button type="button" id="lockBtn">Войти</button>
    <p class="note" id="lockMsg"></p>
  </div>
</div>
<div id="slipWrap" class="slip-wrap" hidden>
  <div class="slip" id="slipBox" role="dialog" aria-label="Расчётный листок">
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
var COLORS = {"Оклад":"var(--c-base)","Часы по ставке":"var(--c-hours)","Сверхурочные":"var(--c-over)","Бонус с продаж":"var(--c-bonus)","Премия":"var(--c-prem)"};
var DEF_SETTINGS = {org:"", logo:"", note:"", tax:10, emp:10, er:17.25, norm:160, otk:1.5, pct:5};
var MAX_LOGO = 300000;
var MAX_SALARY = 1e7, MAX_HOURLY = 1e5, MAX_HOURS = 744, MAX_SALES = 1e9;

var state = null, ym = curYm(), editId = null;
var armedKey = null, armedTimer = null, toastTimer = null, adjOpen = {};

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
function calc(e, val, S, a){
  a = a || {};
  var p = parts(e, val, S), bonus = Math.round((a.bonus || 0) * 100);
  if (bonus > 0) p.push(["Премия", bonus]);
  var g = p.reduce(function(sum, x){return sum + x[1];}, 0);
  var t = pct(g, S.tax), c = pct(g, S.emp), net = g - t - c;
  var fine = Math.round((a.fine || 0) * 100), adv = Math.round((a.adv || 0) * 100);
  return {parts:p, gross:g, tax:t, emp:c, net:net, er:pct(g, S.er), bonus:bonus, fine:fine, adv:adv, pay:net - fine - adv};
}

/* ---------- Данные: проверка, загрузка, сохранение ---------- */
function isNum(x, lo, hi){return typeof x === "number" && isFinite(x) && x >= lo && x <= hi;}
function cleanSettings(s){
  s = (s && typeof s === "object") ? s : {};
  var d = DEF_SETTINGS, o = {};
  o.org = typeof s.org === "string" ? s.org.slice(0, 60) : "";
  o.logo = (typeof s.logo === "string" && s.logo.length <= MAX_LOGO && /^data:image\/(png|jpeg);base64,[A-Za-z0-9+\/=]+$/.test(s.logo)) ? s.logo : "";
  o.note = typeof s.note === "string" ? s.note.slice(0, 120) : "";
  ["tax", "emp", "er", "pct"].forEa