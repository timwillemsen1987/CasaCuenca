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
