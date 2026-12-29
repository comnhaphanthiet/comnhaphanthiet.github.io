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

/* Tết Tây 2027 – pháo hoa trong vùng logo; chỉ chạy khi trang có .brand.ny (NEWYEAR trong _src/build.py) */
(function(){
// Vòng 9 giây: logo -> pháo nổ -> lời chúc năm mới -> pháo nổ -> logo
var C=['#e09a12','#c8342b','#1d7f88','#f0b429'],P=9,IN=2.2,OUT=6;
// [giây nổ, x, y, bán kính, màu]
var B=[[1.9,.5,.46,34,0],[2.2,.2,.42,24,1],[2.45,.8,.42,25,2],[3.7,.1,.34,15,3],[4.4,.91,.36,16,1],[5.7,.5,.46,34,1],[6,.22,.42,24,2],[6.25,.79,.42,25,0]];
function r(s){s=Math.sin(s*127.1)*43758.5453;return s-Math.floor(s)}
function clamp(v){return v<0?0:v>1?1:v}
function draw(c,t){
  var w=c.clientWidth,h=c.clientHeight,d=Math.min(3,window.devicePixelRatio||1);if(c.width!==Math.round(w*d)){c.width=Math.round(w*d);c.height=Math.round(h*d)}
  var x=c.getContext('2d');x.setTransform(d,0,0,d,0,0);x.clearRect(0,0,w,h);x.lineCap='round';
  B.forEach(function(b){
    var a=t-b[0],cx=b[1]*w,cy=b[2]*h,R=b[3],k=2.4,col=C[b[4]],c2=C[(b[4]+3)%4];
    if(a>-.45&&a<0){var u=1+a/.45,y=h-(h-cy)*(1-Math.pow(1-u,2));x.globalAlpha=.9;x.strokeStyle=col;x.lineWidth=1.5;x.beginPath();x.moveTo(cx,Math.min(h,y+9));x.lineTo(cx,y);x.stroke()}
    if(a<0||a>1.6)return;
    var f=a<.7?1:Math.max(0,1-(a-.7)/.9),n=R>30?44:R>20?30:20;
    function pt(i,s){s=Math.max(0,s);var an=i/n*6.2832+r(i+R)*.12,v=R*k*[1,.62,.84,.4][i%4],e=(1-Math.exp(-k*s))/k;return[cx+Math.cos(an)*v*1.25*e,cy+Math.sin(an)*v*e+3.4*s*s]}
    for(var i=0;i<n;i++){var p=pt(i,a),m=pt(i,a-.26),g=a>.7?.4+.6*Math.abs(Math.sin(a*16+i*2.3)):1;x.globalAlpha=f*g;x.strokeStyle=x.fillStyle=i%2?c2:col;
      x.lineWidth=1.5;x.beginPath();x.moveTo(m[0],m[1]);x.lineTo(p[0],p[1]);x.stroke();x.beginPath();x.arc(p[0],p[1],1.3,0,6.3);x.fill()}
    if(a<.25){x.globalAlpha=1-a/.25;x.fillStyle='#ffe9a8';x.beginPath();x.arc(cx,cy,4+a*60,0,6.3);x.fill()}
  });x.globalAlpha=1}
function show(e,v,s){e.style.opacity=v;e.style.transform='scale('+s+')'}
function frame(b,t){t%=P;draw(b.querySelector('.ny-fw'),t);
  var hide=clamp((t-IN+.2)/.25),back=clamp((t-OUT)/.4),txt=clamp((t-IN)/.45)*(1-clamp((t-OUT+.2)/.25)),q=1-Math.pow(1-clamp((t-IN)/.45),3);
  var lg=t<OUT-.2?1-hide:back;
  show(b.querySelector('.logo-full'),lg,t<OUT-.2?1+.06*hide:.9+.1*(1-Math.pow(1-back,3)));show(b.querySelector('.ny-txt'),txt,.7+.3*q)}
var b=document.querySelector('.brand.ny');if(!b||window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var s=null;(function loop(n){if(n!==undefined&&!document.hidden){if(s===null)s=n;frame(b,(n-s)/1000)}requestAnimationFrame(loop)})();
})();
