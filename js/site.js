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

  // guided booking (book.html): pick size/job, add more, then choose a time on Cal.com
  var bkb = document.getElementById('bkb');
  if (bkb) {
    var cfg = null;
    try { cfg = JSON.parse(bkb.getAttribute('data-cfg')); } catch (e) { cfg = null; }
    if (cfg && cfg.services) (function () {
      var items = [], cur = {}, mode = 'build', extras = '';
      var unit = cfg.unit || 'item', U = cfg.unit_title || 'Item';
      function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
      function money(n) { return '$' + n; }
      function dur(m) {
        if (m < 60) return m + ' min';
        var h = m / 60; return (h === 1 ? '1 hour' : (Math.round(h * 10) / 10) + ' hours');
      }
      function optOf(it) { return cfg.services[it.svc].options[cfg.first ? it.first : it.opt]; }
      function labelOf(it) {
        var s = cfg.services[it.svc], o = optOf(it);
        var first = cfg.first ? cfg.first.options[it.first] : (s.options.length > 1 ? o.label : '');
        return [first, s.name].filter(Boolean).join(' · ');
      }
      function totals() {
        var p = 0, q = false, m = 0;
        items.forEach(function (it) { var o = optOf(it); if (o.price == null) q = true; else p += o.price; m += o.minutes; });
        var booked = Math.max(30, Math.ceil(m / 30) * 30);
        return { price: p, quote: q, minutes: m, booked: booked, tooLong: booked > (cfg.max_minutes || 480) };
      }
      function priceText(o) { return o.price == null ? 'Quote after we see it' : 'Starting at ' + money(o.price); }
      function notes() {
        var lines = items.map(function (it, i) {
          var o = optOf(it);
          return U + ' ' + (i + 1) + ': ' + labelOf(it) + (o.price == null ? ' (quote)' : ' (starting at ' + money(o.price) + ')');
        });
        var t = totals();
        lines.push('Appointment length: keep it at ' + dur(t.booked));
        if (t.price || t.quote) lines.push('Estimate: ' + (t.price ? 'starting at ' + money(t.price) : '') + (t.price && t.quote ? ' plus ' : '') + (t.quote ? 'items to be quoted' : ''));
        if (extras.trim()) lines.push('Extras: ' + extras.trim());
        if (cfg.notes_prompt) lines.push('', cfg.notes_prompt);
        return lines.join('\n');
      }
      function link() {
        var t = totals(), u = cfg.url + '?duration=' + t.booked + '&notes=' + encodeURIComponent(notes());
        if (cfg.vehicle_field && items.length > 1) {
          var v = items.map(function (it, i) { return U + ' ' + (i + 1) + ': [year make model]'; }).join(' / ');
          u += '&' + cfg.vehicle_field + '=' + encodeURIComponent(v);
        }
        return u;
      }
      function complete() {
        if (cur.svc == null) return false;
        if (cfg.first) { if (cur.first == null) return false; }
        else if (cfg.services[cur.svc].options.length > 1 && cur.opt == null) return false;
        return true;
      }
      function pick(k, v) {
        cur[k] = v;
        if (k === 'svc' && !cfg.first) { cur.opt = cfg.services[v].options.length === 1 ? 0 : null; }
        if (complete()) { items.push(cur); cur = {}; mode = 'ask'; }
        render();
      }
      function chips(label, arr, sel, key, textFn) {
        return '<div class="bkb-group"><p class="bkb-q">' + esc(label) + '</p><div class="bkb-chips">' + arr.map(function (a, i) {
          return '<button type="button" class="bkb-chip" data-k="' + key + '" data-v="' + i + '" aria-pressed="' + (sel === i) + '">' + textFn(a, i) + '</button>';
        }).join('') + '</div></div>';
      }
      function svcCards() {
        return '<div class="bkb-group"><p class="bkb-q">' + esc(cfg.service_label || 'What would you like done?') + '</p><div class="bkb-cards">' +
          cfg.services.map(function (s, i) {
            var o, price, time;
            if (cfg.first) { o = s.options[cur.first]; price = priceText(o); time = o.time || 'About ' + dur(o.minutes); }
            else {
              var ps = s.options.filter(function (x) { return x.price != null; }).map(function (x) { return x.price; });
              price = ps.length ? 'Starting at ' + money(Math.min.apply(null, ps)) : 'Quote after we see it';
              time = '';
            }
            return '<button type="button" class="bkb-card" data-k="svc" data-v="' + i + '" aria-pressed="' + (cur.svc === i) + '"><span class="bkb-name">' + esc(s.name) + '</span>' +
              '<span class="bkb-blurb">' + esc(s.blurb || '') + '</span><span class="bkb-meta"><b>' + price + '</b>' + (time ? '<i>' + esc(time) + '</i>' : '') + '</span></button>';
          }).join('') + '</div></div>';
      }
      function build() {
        var h = '<div class="bkb-step"><h2 class="bkb-title">' + esc(U) + ' ' + (items.length + 1) + '</h2>';
        if (cfg.first) {
          h += chips(cfg.first.label, cfg.first.options, cur.first == null ? -1 : cur.first, 'first', function (a) { return esc(a); });
          if (cur.first != null) h += svcCards();
        } else {
          h += svcCards();
          if (cur.svc != null && cfg.services[cur.svc].options.length > 1) {
            h += chips(cfg.option_label || 'Which one?', cfg.services[cur.svc].options, cur.opt == null ? -1 : cur.opt, 'opt', function (o) {
              return '<span>' + esc(o.label) + '</span><b>' + (o.price == null ? 'Quote' : money(o.price)) + '</b>';
            });
          }
        }
        return h + '</div>';
      }
      function summary() {
        if (!items.length) return '';
        return '<ul class="bkb-items">' + items.map(function (it, i) {
          var o = optOf(it);
          return '<li><div><b>' + esc(U) + ' ' + (i + 1) + '</b><span>' + esc(labelOf(it)) + '</span></div><div class="bkb-r"><b>' + (o.price == null ? 'Quote' : money(o.price)) +
            '</b><button type="button" class="bkb-x" data-rm="' + i + '" aria-label="Remove ' + esc(U) + ' ' + (i + 1) + '">Remove</button></div></li>';
        }).join('') + '</ul>';
      }
      function ask() {
        return '<div class="bkb-ask"><p class="bkb-q">' + esc(cfg.add_label || 'Add another?') + '</p><div class="bkb-yn">' +
          '<button type="button" class="btn btn-ghost" data-act="yes">Yes</button><button type="button" class="btn btn-primary" data-act="no">No</button></div></div>';
      }
      function done() {
        var t = totals(), h = '<div class="bkb-done"><dl class="bkb-tot">';
        h += '<div><dt>Estimated price</dt><dd>' + (t.price ? 'Starting at ' + money(t.price) : 'Quote') + '</dd></div>';
        if (t.price && t.quote) h += '<p class="bkb-sub">Plus the items marked Quote, which we price after we see them.</p>';
        h += '<div><dt>Time we will reserve</dt><dd>' + (t.tooLong ? 'More than a day' : dur(t.booked)) + '</dd></div></dl>';
        h += '<label class="bkb-lbl" for="bkb-extras">' + esc(cfg.extras_label || 'Anything else?') + '</label>' + (cfg.extras_hint ? '<p class="bkb-hint">' + esc(cfg.extras_hint) + '</p>' : '') + '<textarea id="bkb-extras" rows="3" placeholder="Type here">' + esc(extras) + '</textarea>';
        if (!t.tooLong) {
          h += '<ul class="bkb-tips"><li>On the next page, <b>keep the appointment duration at ' + dur(t.booked) + '</b>. It is set from the choices you made here.</li>';
          if (cfg.vehicle_field) h += '<li>' + (items.length > 1 ? '<b>List all ' + items.length + ' vehicles</b> (year, make, model) in the Vehicle box.' : 'Enter the vehicle\'s year, make and model.') + '</li>';
          h += '</ul>';
        }
        if (t.tooLong) h += '<p class="bkb-warn">That is a lot of work for one visit. Please call or text <a href="tel:' + esc(cfg.tel) + '">' + esc(cfg.phone) + '</a> and we will set it up.</p>';
        else h += '<a class="btn btn-primary bkb-go" id="bkb-go" href="' + esc(link()) + '" target="_blank" rel="noopener">Choose a day and time</a>';
        h += '<button type="button" class="bkb-more" data-act="yes">+ Add another ' + esc(unit) + '</button></div>';
        return h;
      }
      function render() {
        var h = summary();
        if (mode === 'build') h += build();
        else if (mode === 'ask') h += ask();
        else h += done();
        bkb.innerHTML = h;
        var ta = document.getElementById('bkb-extras');
        if (ta) ta.addEventListener('input', function () { extras = ta.value; var g = document.getElementById('bkb-go'); if (g) g.href = link(); });
      }
      bkb.addEventListener('click', function (e) {
        var t = e.target.closest('[data-k],[data-act],[data-rm]');
        if (!t || !bkb.contains(t)) return;
        if (t.hasAttribute('data-rm')) {
          items.splice(parseInt(t.getAttribute('data-rm'), 10), 1);
          if (!items.length) { mode = 'build'; cur = {}; } else if (mode === 'build') { mode = 'ask'; cur = {}; }
          render(); return;
        }
        if (t.hasAttribute('data-act')) {
          if (t.getAttribute('data-act') === 'yes') { mode = 'build'; cur = {}; } else mode = 'done';
          render(); var s = bkb.querySelector('.bkb-step,.bkb-done'); if (s && s.scrollIntoView) s.scrollIntoView({ block: 'nearest' });
          return;
        }
        pick(t.getAttribute('data-k'), parseInt(t.getAttribute('data-v'), 10));
        var ask1 = bkb.querySelector('.bkb-ask'); if (ask1 && ask1.scrollIntoView) ask1.scrollIntoView({ block: 'nearest' });
      });
      render();
    })();
  }

  // sticky call/book bar: tuck it away while the page's own call/book buttons are on screen, so they never overlap
  var bar = document.querySelector('.sticky');
  var rows = document.querySelectorAll('.btnrow');
  if (bar && document.querySelector('.bk-list, #bkb')) {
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
