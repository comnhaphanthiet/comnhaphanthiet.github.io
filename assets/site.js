// Cơm Nhà Phan Thiết – category highlight + language suggestion
(function () {
  // highlight current menu category chip
  var chips = document.querySelectorAll('.chip');
  var byId = {};
  chips.forEach(function (c) { byId[c.dataset.cat] = c; });
  var nav = document.getElementById('chips');
  if ('IntersectionObserver' in window && chips.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        chips.forEach(function (c) { c.classList.remove('on'); });
        var c = byId[en.target.id];
        if (c) {
          c.classList.add('on');
          nav.scrollTo({ left: c.offsetLeft - nav.clientWidth / 2 + c.clientWidth / 2, behavior: 'smooth' });
        }
      });
    }, { rootMargin: '-130px 0px -65% 0px' });
    document.querySelectorAll('.cat').forEach(function (s) { io.observe(s); });
  }

  // dish photo: tap the small image to see it large
  var lb = null;
  document.querySelectorAll('.th').forEach(function (b) {
    b.addEventListener('click', function () {
      if (!lb) {
        lb = document.createElement('dialog');
        lb.className = 'lb';
        lb.innerHTML = '<img alt=""><p></p><button type="button" aria-label="Close">×</button>';
        document.body.appendChild(lb);
        lb.addEventListener('click', function () { lb.close(); });
      }
      var img = lb.querySelector('img');
      img.src = b.dataset.full;
      img.alt = b.getAttribute('aria-label');
      lb.querySelector('p').textContent = b.getAttribute('aria-label');
      if (lb.showModal) lb.showModal(); else window.open(b.dataset.full, '_blank');
    });
  });

  // close the language menu when tapping outside it
  document.addEventListener('click', function (ev) {
    document.querySelectorAll('details.langsel[open]').forEach(function (d) {
      if (!d.contains(ev.target)) d.removeAttribute('open');
    });
  });

  // remember the language the visitor picks
  document.querySelectorAll('.lang').forEach(function (a) {
    a.addEventListener('click', function () {
      try { localStorage.setItem('cnpt_lang', a.dataset.lang); } catch (e) {}
    });
  });

})();
