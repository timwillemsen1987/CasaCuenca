// Mobiel menu
var btn = document.querySelector('.menu-btn'), nav = document.querySelector('.main-nav');
if (btn) btn.addEventListener('click', function () {
  var open = nav.classList.toggle('open');
  btn.setAttribute('aria-expanded', open);
});

// Fotogalerij in groot formaat
var lb = document.querySelector('.lightbox');
if (lb) {
  var img = lb.querySelector('img'), cap = lb.querySelector('.lb-cap');
  document.querySelectorAll('.gallery a, a.trip-img').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      img.src = a.getAttribute('href');
      img.alt = cap.textContent = a.dataset.caption || '';
      lb.hidden = false;
    });
  });
  var close = function () { lb.hidden = true; img.src = ''; };
  lb.addEventListener('click', function (e) { if (e.target !== img) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
}

// ---------- Beschikbaarheid & boekingsformulier ----------
(function () {
  var cal = document.querySelector('.calendar');
  var form = document.querySelector('.booking-form');
  if (!cal && !form) return;

  var pad = function (n) { return (n < 10 ? '0' : '') + n; };
  var iso = function (d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); };
  var day = function (k) { return new Date(k + 'T12:00:00'); };
  var nightsBetween = function (a, b) { return Math.round((day(b) - day(a)) / 864e5); };
  var today = iso(new Date());
  var busy = {};          // 'YYYY-MM-DD' -> true (nachten die bezet zijn)
  var arrive = null, depart = null;
  var fA = document.getElementById('f-arrive'), fD = document.getElementById('f-depart');
  var minN = form ? Number(form.dataset.min || 1) : 1;

  function markRange(from, to) {   // bezet vanaf 'from' t/m de nacht vóór 'to'
    var d = day(from), end = day(to);
    while (d < end) { busy[iso(d)] = true; d.setDate(d.getDate() + 1); }
  }
  function rangeBusy(a, b) {
    var d = day(a), end = day(b);
    while (d < end) { if (busy[iso(d)]) return true; d.setDate(d.getDate() + 1); }
    return false;
  }
  function fmt(k) {
    return day(k).toLocaleDateString(lang, { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' });
  }

  // ---- kalender ----
  var lang = cal ? cal.dataset.lang : (document.documentElement.lang || 'nl');
  var sum = document.querySelector('.cal-sum');
  var view = new Date(); view.setDate(1);
  var months = 1;
  function render() {
    if (!cal) return;
    var w = cal.clientWidth || window.innerWidth;
    months = w > 600 ? 2 : 1;
    var html = '<div class="cal-nav"><button type="button" data-step="-1" aria-label="' + cal.dataset.prev + '">‹</button>' +
               '<button type="button" data-step="1" aria-label="' + cal.dataset.next + '">›</button></div><div class="cal-months">';
    var wd = [];
    for (var i = 0; i < 7; i++) wd.push(new Date(2024, 0, 1 + i).toLocaleDateString(lang, { weekday: 'short' })); // 1 jan 2024 = maandag
    for (var m = 0; m < months; m++) {
      var first = new Date(view.getFullYear(), view.getMonth() + m, 1);
      var title = first.toLocaleDateString(lang, { month: 'long', year: 'numeric' });
      html += '<div class="cal-month"><h3>' + title + '</h3><div class="cal-grid">';
      wd.forEach(function (x) { html += '<span class="wd">' + x + '</span>'; });
      var offset = (first.getDay() + 6) % 7;
      for (var e = 0; e < offset; e++) html += '<span></span>';
      var days = new Date(first.getFullYear(), first.getMonth() + 1, 0).getDate();
      for (var d = 1; d <= days; d++) {
        var key = first.getFullYear() + '-' + pad(first.getMonth() + 1) + '-' + pad(d);
        var cls = key < today ? 'past' : busy[key] ? 'busy' : 'free';
        if (arrive && key === arrive) cls += ' sel start';
        else if (arrive && depart && key === depart) cls += ' sel end';
        else if (arrive && depart && key > arrive && key < depart) cls += ' sel in';
        // vertrekken mag op een dag waarop een volgende gast aankomt
        var dis = key < today || (busy[key] && !(arrive && !depart && key > arrive && !rangeBusy(arrive, key)));
        html += '<button type="button" class="day ' + cls + '" data-date="' + key + '"' + (dis ? ' disabled' : '') + '>' + d + '</button>';
      }
      html += '</div></div>';
    }
    cal.innerHTML = html + '</div>';
    cal.classList.toggle('picking', !!(arrive && !depart));
    summary();
  }
  function summary() {
    if (!sum || !cal) return;
    if (!arrive) { sum.innerHTML = '<span class="cal-hint">' + cal.dataset.pickArrive + '</span>'; return; }
    var txt = '<strong>' + fmt(arrive) + '</strong> → ';
    if (!depart) txt += '<span class="cal-hint">' + cal.dataset.pickDepart + '</span>';
    else txt += '<strong>' + fmt(depart) + '</strong> · ' + nightsBetween(arrive, depart) + ' ' + cal.dataset.nights;
    sum.innerHTML = txt + ' <button type="button" class="cal-clear">' + cal.dataset.clear + '</button>';
  }
  // Zorg dat de gekozen aankomstdatum in beeld is
  function showMonthOf(k) {
    if (!k) return;
    var d = day(k), start = view.getFullYear() * 12 + view.getMonth(), t = d.getFullYear() * 12 + d.getMonth();
    if (t < start || t >= start + months) { view = new Date(d.getFullYear(), d.getMonth(), 1); }
  }
  function syncFields() {
    if (fA) fA.value = arrive || '';
    if (fD) fD.value = depart || '';
    if (fD) fD.dispatchEvent(new Event('input', { bubbles: true }));  // prijsschatting bijwerken
  }
  if (cal) {
    cal.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      if (b.dataset.step) { view.setMonth(view.getMonth() + Number(b.dataset.step)); render(); return; }
      var k = b.dataset.date;
      if (!arrive || depart || k <= arrive || rangeBusy(arrive, k)) { arrive = busy[k] ? null : k; depart = null; }
      else depart = k;
      syncFields(); render(); update();
      // Data gekozen? Dan meteen door naar het boeken
      if (form && form.dataset.autoscroll && arrive && depart && !datesProblem(arrive, depart)) {
        var next = form.querySelector('.after-dates');
        if (next) setTimeout(function () { next.scrollIntoView({ behavior: 'smooth', block: 'start' }); }, 150);
      }
    });
    // Voorproefje van de periode tijdens het kiezen van de vertrekdag
    cal.addEventListener('mouseover', function (e) {
      if (!arrive || depart) return;
      var b = e.target.closest('.day'); var k = b && b.dataset.date;
      cal.querySelectorAll('.day').forEach(function (x) {
        var dk = x.dataset.date;
        x.classList.toggle('pre', !!k && !x.disabled && k > arrive && dk > arrive && dk <= k && !rangeBusy(arrive, k));
      });
    });
    cal.addEventListener('mouseleave', function () { cal.querySelectorAll('.day.pre').forEach(function (x) { x.classList.remove('pre'); }); });
    if (sum) sum.addEventListener('click', function (e) {
      if (!e.target.closest('.cal-clear')) return;
      arrive = depart = null; syncFields(); render(); update();
    });
    var lastW = window.innerWidth;
    window.addEventListener('resize', function () { if (window.innerWidth !== lastW) { lastW = window.innerWidth; render(); } });
  }

  // ---- formulier ----
  var total = form && form.querySelector('.total');
  var err = form && form.querySelector('.form-error');
  var isExp = form && form.classList.contains('exp-form');
  // Prijzen-pagina: "alleen het huis" of "huis met extra's"
  function longMode() {
    if (!form || !form.querySelector('.mode-step')) return true;
    var m = form.querySelector('input[name="Soort boeking"]:checked');
    return !!(m && m.dataset.long === '1');
  }
  function datesProblem(a, b) {
    if (!a && !b) return isExp ? 'empty' : '';
    if (!(a && b && b > a)) return form.dataset.errDates;
    if (nightsBetween(a, b) < minN) return form.dataset.errMin;
    if (rangeBusy(a, b)) return form.dataset.errBusy;
    return '';
  }
  function update() {
    if (!form || !fA) return;
    var a = fA.value, b = fD.value, problem = datesProblem(a, b);
    // Toon een foutmelding pas als beide data gekozen zijn
    if (a && b && problem && problem !== 'empty') { err.textContent = problem; err.hidden = false; }
    else err.hidden = true;
    if (a && b && b > a) {
      var n = nightsBetween(a, b), clean = Number(form.dataset.cleaning || 0);
      total.textContent = n + ' ' + total.dataset.label + ' $' + (n * Number(form.dataset.price) + clean) +
        (clean ? ' (' + form.dataset.incl + ')' : '');
    } else total.textContent = '';
    if (isExp) {   // eerst de data, dan pas de ervaring
      var ok = !problem;
      var lm = longMode();
      form.classList.toggle('long', lm);
      form.querySelectorAll('fieldset.gated').forEach(function (fs) { fs.disabled = !ok || (fs.classList.contains('extra') && !lm); });
      form.querySelector('.estimate button[type=submit]').disabled = !ok;
      form.classList.toggle('locked', !ok);
    }
  }
  if (form) {
    var onDate = function () {
      arrive = fA.value || null; depart = fD.value || null;
      if (arrive && depart && depart <= arrive) depart = null;
      showMonthOf(arrive); update(); render();
    };
    if (fA) { fA.min = today; fA.addEventListener('change', onDate); }
    if (fD) { fD.min = today; fD.addEventListener('change', onDate); }

    form.addEventListener('change', function (e) { if (e.target.name === 'Soort boeking') update(); });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var problem = fA ? datesProblem(fA.value, fD.value) : '';
      if (problem) {
        err.textContent = problem === 'empty' ? form.dataset.errDates : problem; err.hidden = false;
        (cal || err).scrollIntoView({ behavior: 'smooth', block: 'center' });
        return;
      }
      var btn = form.querySelector('button[type=submit]'), label = btn.textContent;
      btn.disabled = true; btn.textContent = form.dataset.sending;
      var data = new FormData(form);
      var info = { exp: !!isExp && longMode(), a: fA ? fA.value : '', b: fD ? fD.value : '', g: data.get('gasten') || '', est: data.get('Geschatte prijs') || '' };
      var next = form.getAttribute('action');
      var goThanks = function () {
        try { sessionStorage.setItem('mc-request', JSON.stringify(info)); } catch (x) {}
        location.href = next;
      };
      var fail = function () {
        btn.disabled = false; btn.textContent = label;
        err.textContent = form.dataset.errSend; err.hidden = false;
        err.scrollIntoView({ behavior: 'smooth', block: 'center' });
      };
      var ctrl = window.AbortController ? new AbortController() : null;
      var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 20000);
      // Netlify Forms: URL-gecodeerd naar de site zelf sturen
      fetch('/', {
        method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams(data).toString(), signal: ctrl ? ctrl.signal : undefined
      }).then(function (r) { clearTimeout(timer); if (r.ok) goThanks(); else fail(); })
        .catch(function () { clearTimeout(timer); fail(); });
    });
  }

  fetch('../assets/bezet.json', { cache: 'no-store' })
    .then(function (r) { return r.json(); })
    .then(function (list) { list.forEach(function (x) { markRange(x.van, x.tot); }); })
    .catch(function () {})
    .then(function () { render(); update(); });
  update();
})();

// ---------- Bedankpagina: samenvatting van de aanvraag ----------
(function () {
  var box = document.querySelector('.thanks-sum');
  if (!box) return;
  var info = null;
  try { info = JSON.parse(sessionStorage.getItem('mc-request') || 'null'); } catch (x) {}
  if (!info || !info.a || !info.b) return;
  var D = box.dataset, l = D.lang;
  var f = function (k) { return new Date(k + 'T12:00:00').toLocaleDateString(l, { weekday: 'short', day: 'numeric', month: 'long', year: 'numeric' }); };
  var n = Math.round((new Date(info.b + 'T12:00:00') - new Date(info.a + 'T12:00:00')) / 864e5);
  var row = function (k, v) { return '<p><span>' + k + '</span><strong>' + v + '</strong></p>'; };
  var html = '<h2>' + D.title + '</h2>' + row(D.arrive, f(info.a)) + row(D.depart, f(info.b) + ' · ' + n + ' ' + D.nights);
  if (info.g) html += row(D.guests, info.g);
  if (info.est) html += row(D.est, info.est.replace(/</g, '&lt;'));
  if (info.exp) html += '<p class="thanks-exp">' + D.exp + '</p>';
  box.innerHTML = html; box.hidden = false;
})();

// ---------- Kaart (Leaflet + OpenStreetMap) ----------
(function () {
  var el = document.getElementById('map');
  if (!el || !window.L) return;
  var d = JSON.parse(el.dataset.map);
  var map = L.map(el, { scrollWheelZoom: false }).setView(d.house, 10);
  L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 18,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
  }).addTo(map);
  var colors = { air: '#1f3a5f', trip: '#3f7d3a' };
  var all = [d.house];
  d.points.forEach(function (p) {
    L.circleMarker([p.lat, p.lng], { radius: 8, color: '#fff', weight: 2, fillColor: colors[p.kind], fillOpacity: 1 })
      .addTo(map).bindTooltip(p.name);
    all.push([p.lat, p.lng]);
  });
  L.circle(d.house, { radius: 1200, color: '#b4532a', weight: 2, fillColor: '#b4532a', fillOpacity: .25 })
    .addTo(map).bindTooltip(d.houseLabel, { permanent: true, direction: 'top', className: 'house-tip' });
  map.fitBounds(all, { padding: [30, 30] });
})();

// ---------- Stel je ervaring samen: live prijsschatting ----------
(function () {
  var f = document.querySelector('.exp-form');
  if (!f) return;
  var L = JSON.parse(f.dataset.labels), box = f.querySelector('.est-lines'), field = f.querySelector('.est-field');
  var num = function (v) { return Number(v) || 0; };
  var q = function (s) { return f.querySelector(s); }, qa = function (s) { return f.querySelectorAll(s); };
  var byId = function (id) { return q('input[data-id="' + id + '"]'); };
  var mode = f.querySelector('.mode-step');
  function calc() {
    var g = num(f.gasten.value) || 2, gp = Math.max(g, 2), lines = [], sum = 0;
    var m = mode && f.querySelector('input[name="Soort boeking"]:checked'), long = !mode || !!(m && m.dataset.long === '1');
    var a = f.aankomst.value, b = f.vertrek.value, n = 0;
    if (a && b && b > a) n = Math.round((new Date(b + 'T12:00:00') - new Date(a + 'T12:00:00')) / 864e5);
    if (n > 0) { var st = n * num(f.dataset.price) + num(f.dataset.cleaning); lines.push([L.stay.replace('{n}', n), st]); sum += st; }
    if (!long) return finish(lines, sum, '', true);
    var pu = q('input[name="Ophalen"]:checked'), ret = q('input.ret'), pk = num(pu && pu.dataset.fix);
    ret.disabled = !pk; if (!pk) ret.checked = false;
    if (ret.checked) pk += num(ret.dataset.fix);
    if (pk) { lines.push([L.pickup, pk]); sum += pk; }
    var fr = q('input[name="Koelkast"]:checked'), fi = fr ? fr.dataset.fridge : '0', note = '';
    if (fi === '1') { var bf = num(f.dataset.bf) + Math.max(g - 2, 0) * num(f.dataset.bfExtra); lines.push([L.fridge, bf]); sum += bf; }
    if (fi === '2') note = L.request;
    var tours = 0, tsum = 0;
    qa('.exp-card input:checked').forEach(function (i) { tsum += num(i.dataset.pp) * gp; if (i.dataset.kind === 'tour') tours++; });
    if (tsum) { lines.push([L.tours.replace('{g}', gp), tsum]); sum += tsum; }
    var en = q('input[name="Gids"]:checked');
    if (en && en.dataset.en === '1' && tours) { var e = tours * gp * num(f.dataset.enPp); lines.push([L.english, e]); sum += e; }
    if (q('input.cocktail').checked) { var c = gp * num(f.dataset.cocktail); lines.push([L.cocktail.replace('{g}', gp), c]); sum += c; }
    finish(lines, sum, note);
  }
  function finish(lines, sum, note, short) {
    var html = lines.map(function (l) { return '<p><span>' + l[0] + '</span><span>$' + l[1] + '</span></p>'; }).join('');
    if (!lines.length) html = '<p class="est-empty">' + L.empty + '</p>';
    else html += '<p class="est-total"><span>' + L.total + '</span><span>$' + sum + '</span></p>';
    if (note) html += '<p class="est-note">' + note + '</p>';
    if (!short) html += '<p class="est-fine">' + L.fine + '</p>';
    box.innerHTML = html;
    field.value = lines.length ? '$' + sum + (note ? ' + ' + note : '') : '';
  }
  // Centrum + Turi samen sluit de losse tours uit; forelvissen hoort bij Cajas
  f.addEventListener('change', function (e) {
    var id = e.target.dataset && e.target.dataset.id;
    if (id === 'combo' && e.target.checked) { byId('centre').checked = false; byId('turi').checked = false; }
    if ((id === 'centre' || id === 'turi') && e.target.checked) byId('combo').checked = false;
    if (id === 'fishing' && e.target.checked) byId('cajas').checked = true;
    if (id === 'cajas' && !e.target.checked) byId('fishing').checked = false;
    calc();
  });
  f.addEventListener('input', calc);
  calc();
})();
