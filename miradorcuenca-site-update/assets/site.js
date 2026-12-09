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
  document.querySelectorAll('.gallery a').forEach(function (a) {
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
  var today = iso(new Date());
  var busy = {};          // 'YYYY-MM-DD' -> true (nachten die bezet zijn)
  var arrive = null, depart = null;
  var fA = document.getElementById('f-arrive'), fD = document.getElementById('f-depart');

  function markRange(from, to) {   // bezet vanaf 'from' t/m de nacht vóór 'to'
    var d = new Date(from + 'T12:00:00'), end = new Date(to + 'T12:00:00');
    while (d < end) { busy[iso(d)] = true; d.setDate(d.getDate() + 1); }
  }
  function rangeBusy(a, b) {
    var d = new Date(a + 'T12:00:00'), end = new Date(b + 'T12:00:00');
    while (d < end) { if (busy[iso(d)]) return true; d.setDate(d.getDate() + 1); }
    return false;
  }

  // ---- kalender ----
  var lang = cal ? cal.dataset.lang : 'nl';
  var view = new Date(); view.setDate(1);
  function render() {
    if (!cal) return;
    var months = window.innerWidth > 760 ? 2 : 1, html = '';
    html += '<div class="cal-nav"><button type="button" data-step="-1" aria-label="' + cal.dataset.prev + '">‹</button>' +
            '<button type="button" data-step="1" aria-label="' + cal.dataset.next + '">›</button></div><div class="cal-months">';
    var wd = [];
    for (var i = 0; i < 7; i++) wd.push(new Date(2024, 0, 1 + i).toLocaleDateString(lang, { weekday: 'short' })); // 1 jan 2024 = maandag
    for (var m = 0; m < months; m++) {
      var first = new Date(view.getFullYear(), view.getMonth() + m, 1);
      var title = first.toLocaleDateString(lang, { month: 'long', year: 'numeric' });
      html += '<div class="cal-month"><h3>' + title + '</h3><div class="cal-grid">';
      wd.forEach(function (w) { html += '<span class="wd">' + w + '</span>'; });
      var offset = (first.getDay() + 6) % 7;
      for (var e = 0; e < offset; e++) html += '<span></span>';
      var days = new Date(first.getFullYear(), first.getMonth() + 1, 0).getDate();
      for (var d = 1; d <= days; d++) {
        var key = first.getFullYear() + '-' + pad(first.getMonth() + 1) + '-' + pad(d);
        var cls = key < today ? 'past' : busy[key] ? 'busy' : 'free';
        if (arrive && key === arrive) cls += ' sel';
        if (arrive && depart && key > arrive && key <= depart) cls += ' sel';
        var dis = key < today || busy[key] && !(arrive && !depart && key > arrive);
        html += '<button type="button" class="day ' + cls + '" data-date="' + key + '"' + (dis ? ' disabled' : '') + '>' + d + '</button>';
      }
      html += '</div></div>';
    }
    cal.innerHTML = html + '</div>';
  }
  if (cal) {
    cal.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      if (b.dataset.step) { view.setMonth(view.getMonth() + Number(b.dataset.step)); render(); return; }
      var k = b.dataset.date;
      if (!arrive || depart || k <= arrive || rangeBusy(arrive, k)) { arrive = busy[k] ? null : k; depart = null; }
      else depart = k;
      if (fA) fA.value = arrive || '';
      if (fD) fD.value = depart || '';
      render(); update();
    });
    window.addEventListener('resize', render);
  }

  // ---- formulier ----
  var total = form && form.querySelector('.total');
  var err = form && form.querySelector('.form-error');
  function update() {
    if (!form) return;
    err.hidden = true;
    var a = fA.value, b = fD.value;
    if (a && b && b > a) {
      var n = Math.round((new Date(b + 'T12:00:00') - new Date(a + 'T12:00:00')) / 864e5);
      var clean = Number(form.dataset.cleaning || 0);
      total.textContent = n + ' ' + total.dataset.label + ' $' + (n * Number(form.dataset.price) + clean) +
        (clean ? ' (' + form.dataset.incl + ')' : '');
    } else total.textContent = '';
  }
  if (form) {
    if (fA) { fA.min = today; fA.addEventListener('change', function () { arrive = fA.value || null; update(); render(); }); }
    if (fD) { fD.min = today; fD.addEventListener('change', function () { depart = fD.value || null; update(); render(); }); }
    form.addEventListener('submit', function (e) {
      var a = fA.value, b = fD.value, msg = '';
      if ((a || b) && !(a && b && b > a)) msg = form.dataset.errDates;
      else if (a && b && Math.round((new Date(b + 'T12:00:00') - new Date(a + 'T12:00:00')) / 864e5) < Number(form.dataset.min || 1)) msg = form.dataset.errMin;
      else if (a && b && rangeBusy(a, b)) msg = form.dataset.errBusy;
      if (msg) { e.preventDefault(); err.textContent = msg; err.hidden = false; }
    });
  }

  fetch('../assets/bezet.json', { cache: 'no-store' })
    .then(function (r) { return r.json(); })
    .then(function (list) { list.forEach(function (x) { markRange(x.van, x.tot); }); })
    .catch(function () {})
    .then(render);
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
