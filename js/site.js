(function () {
  var rm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // mobile menu
  var mb = document.querySelector('.menu-btn'), nav = document.getElementById('site-nav');
  if (mb && nav) {
    mb.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      mb.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) { nav.classList.remove('open'); mb.setAttribute('aria-expanded', 'false'); mb.focus(); }
    });
  }

  // hero video: respect reduced motion. Otherwise make sure it plays: some phones (iPhone Low Power
  // Mode, data saver) block autoplay, so retry on load and on the first touch or scroll.
  var v = document.querySelector('.hero video');
  if (v && rm) { v.removeAttribute('autoplay'); v.pause(); }
  else if (v) {
    v.muted = true; v.defaultMuted = true; v.setAttribute('playsinline', '');
    var hero = v.closest('.hero');
    var fb = function (on) { if (hero) hero.classList.toggle('no-autoplay', on); };
    var kick = function () {
      if (!v.paused) return;
      var p = v.play();
      if (p && p.catch) p.catch(function () { fb(true); });
    };
    v.addEventListener('playing', function () { fb(false); });
    // autoplay blocked (video loaded but still paused): fall back to the CSS wash animation
    setTimeout(function () { if (v.paused) fb(true); }, 1200);
    kick();
    v.addEventListener('canplay', kick);
    document.addEventListener('visibilitychange', function () { if (!document.hidden) kick(); });
    ['touchstart', 'pointerdown', 'click', 'scroll', 'keydown'].forEach(function (ev) {
      window.addEventListener(ev, kick, { passive: true, once: true });
    });
  }

  // before/after sliders
  document.querySelectorAll('.ba').forEach(function (box) {
    var r = box.querySelector('.range'), after = box.querySelector('img.after'), line = box.querySelector('.line');
    r.addEventListener('input', function () { after.style.clipPath = 'inset(0 0 0 ' + r.value + '%)'; line.style.left = r.value + '%'; });
  });

  // quote form: posts to data-endpoint if one is set, otherwise opens a text message to the business
  var f = document.getElementById('quote-form');
  if (f) {
    var PHONE = f.getAttribute('data-sms') || '';
    var PHONE_TXT = f.getAttribute('data-phone') || '';
    var BIZ = f.getAttribute('data-biz') || '';
    var st = document.getElementById('quote-status');
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      if (f.querySelector('[name=website]').value) return; // honeypot
      var d = {};
      new FormData(f).forEach(function (val, k) { d[k] = val; });
      var ep = f.getAttribute('data-endpoint');
      function show(msg) { st.textContent = msg; st.hidden = false; st.focus(); }
      if (ep) {
        fetch(ep, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(d) })
          .then(function (r) { if (!r.ok) throw 0; f.reset(); show('Thanks, ' + (d.name || 'we got it') + '. We will get back to you soon.'); })
          .catch(function () { show('Sorry, that did not send. Please call ' + PHONE_TXT + '.'); });
        return;
      }
      var body = 'Hi' + (BIZ ? ' ' + BIZ : '') + ', I would like a quote.\nName: ' + d.name + '\nPhone: ' + d.phone +
        (d.address ? '\nAddress/city: ' + d.address : '') + (d.vehicle ? '\nVehicle: ' + d.vehicle : '') + (d.where ? '\nCity/vehicle: ' + d.where : '') +
        (d.service ? '\nService: ' + d.service : '') + (d.message ? '\nDetails: ' + d.message : '');
      show('Opening your messages app with your details filled in. If nothing opens, please call ' + PHONE_TXT + '.');
      window.location.href = 'sms:' + PHONE + '?&body=' + encodeURIComponent(body);
    });
  }

  // sticky call/book bar: tuck it away while the page's own call/book buttons are on screen, so they never overlap
  var bar = document.querySelector('.sticky');
  var rows = document.querySelectorAll('.btnrow');
  if (bar && document.querySelector('.bk-list')) {
    // booking chooser page: the services are the buttons, so leave the bar tucked away
  } else if (bar && rows.length && 'IntersectionObserver' in window) {
    var seen = new Set();
    var sio = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) seen.add(e.target); else seen.delete(e.target); });
      bar.classList.toggle('show', seen.size === 0);
    });
    rows.forEach(function (r) { sio.observe(r); });
  } else if (bar) { bar.classList.add('show'); }

  // scroll reveal
  var els = document.querySelectorAll('.reveal');
  if (rm || !('IntersectionObserver' in window)) { els.forEach(function (e) { e.classList.add('in'); }); return; }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  els.forEach(function (e) { io.observe(e); });
})();
