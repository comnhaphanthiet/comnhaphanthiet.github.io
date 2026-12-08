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

  // khung khuyến mãi: ẩn sau hết ngày data-until (giờ Việt Nam)
  document.querySelectorAll('[data-until]').forEach(function (el) {
    if (Date.now() > new Date(el.dataset.until + 'T23:59:59+07:00').getTime()) el.remove();
  });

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
      lb.querySelector('p').textContent = b.hasAttribute('data-nocap') ? '' : b.getAttribute('aria-label');
      if (lb.showModal) lb.showModal(); else window.open(b.dataset.full, '_blank');
    });
  });

  // space photos: full-screen slideshow (swipe / arrows / keys), no caption
  var pics = [];
  if (document.querySelector('.zoom')) {
    var gv = null, gi = 0, gimg = null;
    var show = function (k) {
      gi = (k + pics.length) % pics.length;
      gimg.src = pics[gi].dataset.full;
      gimg.alt = pics[gi].getAttribute('aria-label');
      gv.querySelector('.cnt').textContent = (gi + 1) + ' / ' + pics.length;
    };
    var open = function (k) {
      if (!gv) {
        gv = document.createElement('dialog');
        gv.className = 'lb gal';
        gv.innerHTML = '<img alt=""><button type="button" class="nv pv" aria-label="Previous">‹</button>' +
          '<button type="button" class="nv nx" aria-label="Next">›</button>' +
          '<button type="button" class="cl" aria-label="Close">×</button><span class="cnt"></span>';
        document.body.appendChild(gv);
        gimg = gv.querySelector('img');
        gv.querySelector('.pv').addEventListener('click', function (ev) { ev.stopPropagation(); show(gi - 1); });
        gv.querySelector('.nx').addEventListener('click', function (ev) { ev.stopPropagation(); show(gi + 1); });
        gimg.addEventListener('click', function (ev) { ev.stopPropagation(); show(gi + 1); });
        gv.addEventListener('click', function () { gv.close(); });
        gv.addEventListener('keydown', function (ev) {
          if (ev.key === 'ArrowLeft') show(gi - 1);
          if (ev.key === 'ArrowRight') show(gi + 1);
        });
        var x0 = null;
        gv.addEventListener('touchstart', function (ev) { x0 = ev.touches[0].clientX; }, { passive: true });
        gv.addEventListener('touchend', function (ev) {
          if (x0 === null) return;
          var dx = ev.changedTouches[0].clientX - x0; x0 = null;
          if (Math.abs(dx) > 40) show(gi + (dx < 0 ? 1 : -1));
        }, { passive: true });
      }
      show(k);
      if (gv.showModal) gv.showModal(); else window.open(pics[k].dataset.full, '_blank');
    };
    document.querySelectorAll('.zoom').forEach(function (b) {
      b.addEventListener('click', function () {
        pics = Array.prototype.slice.call(b.parentNode.querySelectorAll('.zoom'));
        open(pics.indexOf(b));
      });
    });
    // tabs: show one photo group at a time
    document.querySelectorAll('.kgtab').forEach(function (tb) {
      tb.addEventListener('click', function () {
        document.querySelectorAll('.kgtab').forEach(function (x) { x.classList.toggle('on', x === tb); });
        document.querySelectorAll('.kgset').forEach(function (g) { g.hidden = g.dataset.k !== tb.dataset.k; });
      });
    });
  }

  // blog share buttons: native share sheet (phones), Facebook link, copy link
  document.querySelectorAll('.share').forEach(function (box) {
    var url = box.dataset.url, title = box.dataset.title;
    var nat = box.querySelector('.sh-native');
    if (nat && navigator.share) {
      nat.hidden = false;
      nat.addEventListener('click', function () { navigator.share({ title: title, url: url }).catch(function () {}); });
    }
    var cp = box.querySelector('.sh-copy');
    if (cp) cp.addEventListener('click', function () {
      var lab = cp.querySelector('span'), old = lab.textContent;
      var ok = function () {
        cp.classList.add('ok'); lab.textContent = cp.dataset.done;
        setTimeout(function () { cp.classList.remove('ok'); lab.textContent = old; }, 2000);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(ok, function () { window.prompt('', url); });
      else window.prompt('', url);
    });
  });

  // back-to-top button (home page): shows after ~2 screens of scrolling
  var top = document.querySelector('.totop');
  if (top) {
    var tick = function () { top.classList.toggle('on', window.scrollY > window.innerHeight * 2); };
    window.addEventListener('scroll', tick, { passive: true }); tick();
    top.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });
  }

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
