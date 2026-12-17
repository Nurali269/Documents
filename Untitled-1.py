/* ---------- Закрытие месяца ---------- */
function toggleMonth(){
  var mo = ensureMonth(ym);
  if (mo.closed){mo.closed = false; mo.snap = null; logEv("Месяц открыт заново: " + monthLabel(ym)); toast("Месяц открыт");}
  else{
    mo.snap = JSON.parse(JSON.stringify({staff:state.staff, vals:mo.vals, adj:mo.adj || {}, settings:state.settings}));
    mo.closed = true; logEv("Месяц закрыт: " + monthLabel(ym)); toast("Месяц закрыт и зафиксирован");
  }
  save(); render();
}

/* ---------- Настройки ---------- */
function applySettings(){
  try{
    var S = {
      logo:state.settings.logo || "",
      org:$("s_org").value.trim().slice(0, 60),
      note:$("s_note").value.trim().slice(0, 120),
      tax:parseNum($("s_tax").value, "Подоходный налог", 0, 100),
      emp:parseNum($("s_emp").value, "Взнос работника", 0, 100),
      er:parseNum($("s_er").value, "Взнос работодателя", 0, 100),
      norm:parseNum($("s_norm").value, "Норма часов", 1, MAX_HOURS),
      otk:parseNum($("s_otk").value, "Коэффициент", 1, 5),
      pct:parseNum($("s_pct").value, "Бонус с продаж", 0, 100)
    };
    if (S.tax + S.emp > 100) throw new Error("Налог и взнос работника вместе не могут быть больше 100 %");
    var names = {tax:"подоходный налог", emp:"взнос работника", er:"взнос работодателя", norm:"норма часов", otk:"коэф. сверхурочных", pct:"бонус с продаж"}, chg = [];
    Object.keys(names).forEach(function(k){if (state.settings[k] !== S[k]) chg.push(names[k] + " " + state.settings[k] + " → " + S[k]);});
    if (state.settings.org !== S.org) chg.push("название организации");
    if (state.settings.note !== S.note) chg.push("пометка на документах");
    if (chg.length) logEv("Изменены настройки: " + chg.join(", "));
    state.settings = S; save(); render();
    toast("Настройки сохранены");
  }catch(err){toast(err.message, true);}
}

/* ---------- Экспорт ---------- */
function csvCell(v){
  var s = String(v);
  if (/^[=+\-@\t\r]/.test(s)) s = "'" + s;
  return /[";\n\r]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
}
function csvMoney(t){return (t / 100).toFixed(2).replace(".", ",");}
function download(name, text, mime, bom){
  var blob = new Blob([(bom ? "\uFEFF" : "") + text], {type:mime});
  var url = URL.createObjectURL(blob), a = document.createElement("a");
  a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove();
  setTimeout(function(){URL.revokeObjectURL(url);}, 1000);
}
function exportCsv(){
  try{
    var c = ctx(), rows = rowsOf(c);
    if (!rows.length) throw new Error("Нет данных для экспорта");
    var lines = [["Сотрудник", "Тип", "Ставка/оклад", "Часы или продажи", "Начислено", "Из них премия", "Подоходный налог", "Взнос работника", "Штраф", "Аванс", "К выдаче", "Взнос работодателя"]];
    var t = {g:0, b:0, t:0, e:0, f:0, a:0, n:0, r:0};
    rows.forEach(function(r){
      lines.push([r.e.name, TITLES[r.e.kind], csvMoney(Math.round(r.e.rate * 100)), r.e.kind === "office" ? "" : String(r.v).replace(".", ","),
        csvMoney(r.c.gross), csvMoney(r.c.bonus), csvMoney(r.c.tax), csvMoney(r.c.emp), csvMoney(r.c.fine), csvMoney(r.c.adv), csvMoney(r.c.pay), csvMoney(r.c.er)]);
      t.g += r.c.gross; t.b += r.c.bonus; t.t += r.c.tax; t.e += r.c.emp; t.f += r.c.fine; t.a += r.c.adv; t.n += r.c.pay; t.r += r.c.er;
    });
    lines.push(["Итого", "", "", "", csvMoney(t.g), csvMoney(t.b), csvMoney(t.t), csvMoney(t.e), csvMoney(t.f), csvMoney(t.a), csvMoney(t.n), csvMoney(t.r)]);
    var text = lines.map(function(l){return l.map(csvCell).join(";");}).join("\r\n");
    download("zarplata-" + ym + ".csv", text, "text/csv;charset=utf-8", true);
    toast("Файл CSV сформирован");
  }catch(err){toast(err.message, true);}
}

/* ---------- Резервная копия ---------- */
function backup(){
  try{
    state.lastBackup = new Date().toISOString(); logEv("Создана резервная копия"); save(); render();
    download("zarplata-backup-" + curYm() + ".json", JSON.stringify(state, null, 2), "application/json", false);
    toast("Копия сформирована");
  }catch(err){toast("Не удалось сохранить копию", true);}
}
function restore(file){
  if (!file) return;
  if (file.size > 5e6){toast("Файл слишком большой", true); return;}
  var fr = new FileReader();
  fr.onload = function(){
    try{
      var s = cleanState(JSON.parse(String(fr.result)));
      if (!s) throw new Error("bad");
      state = s; logEv("Данные загружены из копии"); save(); stopEdit(); fillSettings(); render();
      toast("Данные загружены из копии");
    }catch(err){toast("Файл не похож на копию этого приложения", true);}
  };
  fr.onerror = function(){toast("Не удалось прочитать файл", true);};
  fr.readAsText(file);
}

/* ---------- Расчётный листок ---------- */
function openSlip(id){
  var c = ctx(), r = null;
  rowsOf(c).forEach(function(x){if (x.e.id === id) r = x;});
  if (!r) return;
  var S = c.S, p = r.c, h = "";
  if (S.logo) h += '<img class="slogo" alt="" src="' + S.logo + '">';
  h += '<h2 style="margin-bottom:2px">Расчётный листок</h2>';
  if (S.org) h += '<div>' + esc(S.org) + '</div>';
  h += '<div class="meta">Период: ' + esc(monthLabel(ym)) + '</div>';
  h += '<div style="margin-top:8px"><b>' + esc(r.e.name) + '</b> <span class="meta" style="display:inline">(' + TITLES[r.e.kind] + ')</span></div>';
  h += '<table><tbody>';
  p.parts.forEach(function(x){if (x[1] > 0 || p.parts.length === 1) h += '<tr><td>' + x[0] + '</td><td class="n">' + money(x[1]) + '</td></tr>';});
  h += '<tr class="b"><td>Всего начислено</td><td class="n">' + money(p.gross) + '</td></tr>';
  h += '<tr><td>Подоходный налог (' + S.tax + ' %)</td><td class="n">−' + money(p.tax) + '</td></tr>';
  h += '<tr><td>Взнос в Соцфонд (' + S.emp + ' %)</td><td class="n">−' + money(p.emp) + '</td></tr>';
  h += '<tr class="b"><td>После налогов и взносов</td><td class="n">' + money(p.net) + '</td></tr>';
  if (p.fine > 0) h += '<tr><td>Штраф</td><td class="n">−' + money(p.fine) + '</td></tr>';
  if (p.adv > 0) h += '<tr><td>Аванс (уже выдан)</td><td class="n">−' + money(p.adv) + '</td></tr>';
  h += '<tr class="b"><td>К выдаче, сом</td><td class="n">' + money(p.pay) + '</td></tr>';
  h += '</tbody></table>';
  h += '<div class="meta">Взносы работодателя (' + S.er + ' %), за счёт организации: ' + money(p.er) + '</div>';
  if (S.note) h += '<div class="meta" style="margin-top:6px">' + esc(S.note) + '</div>';
  h += '<div class="sign"><span>Подпись работодателя</span><span>Подпись сотрудника</span></div>';
  $("slipBox").classList.remove("wide");
  $("slipBody").innerHTML = h;
  $("slipWrap").hidden = false; document.body.classList.add("has-slip");
}
function closeSlip(){$("slipWrap").hidden = true; document.body.classList.remove("has-slip");}

/* ---------- События ---------- */
function go(s){ym = s; render();}
$("prev").addEventListener("click", function(){go(shiftYm(ym, -1));});
$("next").addEventListener("click", function(){go(shiftYm(ym, 1));});
$("period").addEventListener("change", function(){if (isYm(this.value)) go(this.value); else render();});
$("kind").addEventListener("change", syncForm);
$("add").addEventListener("click", saveEmployee);
$("cancel").addEventListener("click", stopEdit);
$("form").addEventListener("keydown", function(ev){
  if (ev.key === "Enter" && ev.target.tagName === "INPUT"){ev.preventDefault(); saveEmployee();}
});
$("list").addEventListener("click", function(ev){
  var b = ev.target.closest("button[data-act]"); if (!b) return;
  var id = Number(b.dataset.id), act = b.dataset.act;
  if (act === "slip") openSlip(id);
  else if (act === "edit") startEdit(id);
  else if (act === "del") twoStep("del" + id, b, function(){deleteEmployee(id);});
});
$("list").addEventListener("change", function(ev){
  var t = ev.target;
  if (t.classList && t.classList.contains("val")) setVal(Number(t.dataset.id), t.value);
});
$("list").addEventListener("keydown", function(ev){
  if (ev.key === "Enter" && ev.target.classList.contains("val")) ev.target.blur();
});
$("closeBtn").addEventListener("click", function(){twoStep("month", this, toggleMonth);});
$("csvBtn").addEventListener("click", exportCsv);
$("saveSet").addEventListener("click", applySettings);
$("backupBtn").addEventListener("click", backup);
$("restoreBtn").addEventListener("click", function(){$("file").click();});
$("file").addEventListener("change", function(){restore(this.files && this.files[0]); this.value = "";});
$("slipPrint").addEventListener("click", function(){try{window.print();}catch(err){toast("Печать недоступна здесь. Откройте файл в браузере.", true);}});
$("slipClose").addEventListener("click", closeSlip);
document.addEventListener("keydown", function(ev){if (ev.key === "Escape") closeSlip();});

/* ---------- Картинки и визуальные блоки ---------- */
function hueOf(name){var h = 0; for (var i = 0; i < name.length; i++) h = (h * 31 + name.charCodeAt(i)) % 360; return h;}
function initials(name){
  var w = name.trim().split(/\s+/).filter(Boolean);
  return ((w[0] ? Array.from(w[0])[0] : "?") + (w[1] ? Array.from(w[1])[0] : "")).toUpperCase();
}
function avatar(name){
  return '<span class="av" style="background:hsl(' + hueOf(name) + ' 55% 42%)">' + esc(initials(name)) + '</span>';
}
function updateLogoUI(){
  var S = state.settings, logo = S.logo || "";
  $("brandLogo").hidden = !logo; if (logo) $("brandLogo").src = logo;
  $("logoPrev").hidden = !logo; if (logo) $("logoPrev").src = logo;
  $("logoDel").hidden = !logo;
  var t = S.org || "Расчёт зарплаты";
  $("title").textContent = t; document.title = t;
}
function loadLogo(file){
  if (!file) return;
  if (file.size > 3e6){toast("Картинка слишком большая (до 3 МБ)", true); return;}
  var fr = new FileReader();
  fr.onload = function(){
    var img = new Image();
    img.onload = function(){
      try{
        var k = Math.min(1, 240 / Math.max(img.width, img.height));
        var w = Math.max(1, Math.round(img.width * k)), h = Math.max(1, Math.round(img.height * k));
        var cv = document.createElement("canvas"); cv.width = w; cv.height = h;
        cv.getContext("2d").drawImage(img, 0, 0, w, h);
        var url = cv.toDataURL("image/png");
        if (url.length > MAX_LOGO) url = cv.toDataURL("image/jpeg", 0.8);
        if (url.length > MAX_LOGO) throw new Error("big");
        state.settings.logo = url; logEv("Загружен логотип"); save(); render(); toast("Логотип добавлен");
      }catch(err){toast("Не удалось обработать картинку", true);}
    };
    img.onerror = function(){toast("Это не картинка PNG или JPG", true);};
    img.src = String(fr.result);
  };
  fr.onerror = function(){toast("Не удалось прочитать файл", true);};
  fr.readAsDataURL(file);
}
function renderDonut(rows){
  var T = {net:0, tax:0, emp:0, er:0};
  rows.forEach(function(r){T.net += r.c.net; T.tax += r.c.tax; T.emp += r.c.emp; T.er += r.c.er;});
  var total = T.net + T.tax + T.emp + T.er;
  if (total <= 0){$("donut").innerHTML = '<div class="empty">Нет данных</div>'; return;}
  var items = [["К выдаче", T.net, "var(--d-net)"], ["Подоходный налог", T.tax, "var(--d-tax)"],
               ["Взнос работника", T.emp, "var(--d-emp)"], ["Взносы работодателя", T.er, "var(--d-er)"]];
  var acc = 0, stops = items.map(function(it){
    var a = acc / total * 100; acc += it[1]; var b = acc / total * 100;
    return it[2] + " " + a + "% " + b + "%";
  });
  $("donut").innerHTML = '<div class="dn" style="background:conic-gradient(' + stops.join(",") + ')"><div class="dn-in"><small>Полная стоимость</small><b>' + money(total) + '</b></div></div>' +
    '<div class="dl">' + items.map(function(it){
      return '<div><i style="background:' + it[2] + '"></i>' + it[0] + '<span>' + money(it[1]) + ' · ' + (it[1] / total * 100).toFixed(1).replace(".", ",") + ' %</span></div>';
    }).join("") + '</div>';
}
function renderTrend(){
  var data = [];
  for (var i = -5; i <= 0; i++){
    var k = shiftYm(ym, i);
    if (k !== ym && !state.months[k]) continue;
    var g = 0, n = 0;
    rowsOf(ctx(k)).forEach(function(r){g += r.c.gross; n += r.c.pay;});
    data.push({k:k, g:g, n:n});
  }
  var mx = data.reduce(function(a, d){return Math.max(a, d.g);}, 0);
  if (mx <= 0){$("trend").innerHTML = '<div class="empty">Нет данных</div>'; return;}
  $("trend").innerHTML = '<div class="tr">' + data.map(function(d){
    var hg = Math.round(d.g / mx * 100), hn = d.g > 0 ? Math.round(d.n / d.g * 100) : 0;
    var lab = new Date(Number(d.k.slice(0, 4)), Number(d.k.slice(5)) - 1, 1).toLocaleDateString("ru-RU", {month:"short"});
    return '<button type="button" class="tc' + (d.k === ym ? ' cur' : '') + '" data-ym="' + d.k + '" aria-label="' + esc(monthLabel(d.k)) + '">' +
      '<span class="tv">' + money(d.g).replace(/,00$/, "") + '</span>' +
      '<span class="tbw"><span class="tb" style="height:' + hg + '%"><span class="tn" style="height:' + hn + '%"></span></span></span>' +
      '<span class="tl">' + esc(lab) + '</span></button>';
  }).join("") + '</div>';
}
function renderExtras(rows){renderDonut(rows); renderTrend(); updateLogoUI(); renderLog(); updateBanner();}

function openRegister(){
  var c = ctx(), rows = rowsOf(c), S = c.S;
  if (!rows.length){toast("Ведомость пуста", true); return;}
  var t = {g:0, t:0, e:0, d:0, n:0}, h = "";
  if (S.logo) h += '<img class="slogo" alt="" src="' + S.logo + '">';
  h += '<h2 style="margin-bottom:2px">Платёжная ведомость</h2>';
  if (S.org) h += '<div>' + esc(S.org) + '</div>';
  h += '<div class="meta">Период: ' + esc(monthLabel(ym)) + '</div>';
  h += '<div class="tscroll"><table class="reg"><thead><tr><th>№</th><th>Сотрудник</th><th class="n">Начислено</th><th class="n">Налог</th><th class="n">Взнос</th><th class="n">Штраф и аванс</th><th class="n">К выдаче</th><th>Подпись</th></tr></thead><tbody>';
  rows.forEach(function(r, i){
    t.g += r.c.gross; t.t += r.c.tax; t.e += r.c.emp; t.d += r.c.fine + r.c.adv; t.n += r.c.pay;
    h += '<tr><td>' + (i + 1) + '</td><td>' + esc(r.e.name) + '</td><td class="n">' + money(r.c.gross) + '</td><td class="n">' + money(r.c.tax) +
      '</td><td class="n">' + money(r.c.emp) + '</td><td class="n">' + money(r.c.fine + r.c.adv) + '</td><td class="n">' + money(r.c.pay) + '</td><td class="sg"></td></tr>';
  });
  h += '</tbody><tfoot><tr class="b"><td></td><td>Итого</td><td class="n">' + money(t.g) + '</td><td class="n">' + money(t.t) +
    '</td><td class="n">' + money(t.e) + '</td><td class="n">' + money(t.d) + '</td><td class="n">' + money(t.n) + '</td><td></td></tr></tfoot></table></div>';
  if (S.note) h += '<div class="meta" style="margin-top:6px">' + esc(S.note) + '</div>';
  h += '<div class="sign"><span>Руководитель</span><span>Бухгалтер</span></div>';
  $("slipBox").classList.add("wide");
  $("slipBody").innerHTML = h;
  $("slipWrap").hidden = false; document.body.classList.add("has-slip");
}
function makeIcon(){
  try{
    var cv = document.createElement("canvas"); cv.width = 180; cv.height = 180;
    var x = cv.getContext("2d");
    x.fillStyle = "#4C78A8"; x.fillRect(0, 0, 180, 180);
    x.fillStyle = "#ffffff";
    [[38, 100], [77, 70], [116, 40]].forEach(function(b){x.fillRect(b[0], b[1], 26, 140 - b[1]);});
    x.fillRect(30, 146, 120, 8);
    var url = cv.toDataURL("image/png");
    $("icon").href = url; $("touchIcon").href = url;
  }catch(err){}
}
/* ---------- Журнал, премии и удержания, напоминание о копии ---------- */
function logEv(text){
  if (!Array.isArray(state.log)) state.log = [];
  state.log.push({t:new Date().toISOString(), a:String(text).slice(0, 200)});
  if (state.log.length > 300) state.log.splice(0, state.log.length - 300);
}
function renderLog(){
  var l = state.log.slice(-40).reverse();
  $("log").innerHTML = l.length ? l.map(function(x){
    return '<div><time>' + esc(new Date(x.t).toLocaleString("ru-RU")) + '</time>' + esc(x.a) + '</div>';
  }).join("") : '<div class="empty">Пока пусто</div>';
}
function updateBanner(){
  var last = state.lastBackup ? Date.parse(state.lastBackup) : NaN;
  var days = isNaN(last) ? Infinity : (Date.now() - last) / 864e5;
  var show = state.staff.length > 0 && days > 30;
  $("bkBanner").hidden = !show;
  if (show) $("bkText").textContent = isFinite(days) ? "Последняя резервная копия была " + Math.floor(days) + " дн. назад." : "Резервная копия ещё не делалась.";
}
function adjBlock(e, c){
  var a = c.adj[e.id] || {};
  if (c.closed){
    var t = [];
    if (a.bonus) t.push("премия " + money(Math.round(a.bonus * 100)));
    if (a.fine) t.push("штраф " + money(Math.round(a.fine * 100)));
    if (a.adv) t.push("аванс " + money(Math.round(a.adv * 100)));
    return t.length ? '<div class="meta" style="margin-bottom:8px">' + t.join(" · ") + '</div>' : '';
  }
  function f(k, lbl){
    return '<label>' + lbl + '<input class="adj-in" data-id="' + e.id + '" data-k="' + k + '" inputmode="decimal" value="' + esc(String(a[k] || 0)) + '"></label>';
  }
  return '<details class="adj" data-id="' + e.id + '"' + (adjOpen[e.id] ? ' open' : '') + '><summary class="meta">Премия, штраф, аванс</summary>' +
    '<div class="grid3">' + f("bonus", "Премия, сом") + f("fine", "Штраф, сом") + f("adv", "Аванс, сом") + '</div></details>';
}
function setAdj(id, key, raw){
  try{
    var labels = {bonus:"Премия", fine:"Штраф", adv:"Аванс"};
    var e = findEmp(id);
    if (!e || !labels[key] || ctx().closed) return;
    var s = String(raw).trim() === "" ? "0" : raw;
    var n = parseNum(s, labels[key], 0, MAX_SALES);
    var mo = ensureMonth(ym), a = mo.adj[id] || (mo.adj[id] = {}), old = a[key] || 0;
    if (n > 0) a[key] = n; else delete a[key];
    if (!a.bonus && !a.fine && !a.adv) delete mo.adj[id];
    if (old !== n) logEv(labels[key] + ": " + e.name + ", " + monthLabel(ym) + ": " + old + " → " + n);
    save();
  }catch(err){toast(err.message, true);}
  render();
}
$("list").addEventListener("change", function(ev){
  var t = ev.target;
  if (t.classList && t.classList.contains("adj-in")) setAdj(Number(t.dataset.id), t.dataset.k, t.value);
});
$("list").addEventListener("keydown", function(ev){
  if (ev.key === "Enter" && ev.target.classList.contains("adj-in")) ev.target.blur();
});
$("list").addEventListener("toggle", function(ev){
  var t = ev.target;
  if (t.tagName === "DETAILS" && t.dataset.id) adjOpen[t.dataset.id] = t.open;
}, true);
$("bkGo").addEventListener("click", backup);

/* ---------- PIN-блокировка ---------- */
var PIN_KEY = "payroll-pin-v1", locked = false, failCount = 0, lockUntil = 0, idleTimer = null, hiddenAt = 0;
function getPin(){
  try{
    var r = JSON.parse(localStorage.getItem(PIN_KEY));
    return (r && typeof r.s === "string" && typeof r.h === "string") ? r : null;
  }catch(err){return null;}
}
function cyrb53(str){
  var h1 = 0xdeadbeef, h2 = 0x41c6ce57;
  for (var i = 0; i < str.length; i++){
    var ch = str.charCodeAt(i);
    h1 = Math.imul(h1 ^ ch, 2654435761); h2 = Math.imul(h2 ^ ch, 1597334677);
  }
  h1 = Math.imul(h1 ^ (h1 >>> 16), 2246822507) ^ Math.imul(h2 ^ (h2 >>> 13), 3266489909);
  h2 = Math.imul(h2 ^ (h2 >>> 16), 2246822507) ^ Math.imul(h1 ^ (h1 >>> 13), 3266489909);
  return (4294967296 * (2097151 & h2) + (h1 >>> 0)).toString(16);
}
function hashPin(pin, salt, useSubtle){
  var data = salt + ":" + pin;
  if (useSubtle && window.crypto && window.crypto.subtle && window.TextEncoder){
    return window.crypto.subtle.digest("SHA-256", new TextEncoder().encode(data)).then(function(buf){
      return "s:" + Array.prototype.map.call(new Uint8Array(buf), function(b){return ("0" + b.toString(16)).slice(-2);}).join("");
    });
  }
  return Promise.resolve("f:" + cyrb53(data));
}
function randSalt(){
  try{
    var a = new Uint8Array(12); window.crypto.getRandomValues(a);
    return Array.prototype.map.call(a, function(b){return ("0" + b.toString(16)).slice(-2);}).join("");
  }catch(err){return Math.random().toString(36).slice(2) + Date.now().toString(36);}
}
function verifyPin(pin){
  var rec = getPin(); if (!rec) return Promise.resolve(true);
  return hashPin(pin, rec.s, rec.h.charAt(0) === "s").then(function(h){return h === rec.h;});
}