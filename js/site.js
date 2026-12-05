/* Palawan Staycation — site behaviour. No dependencies. */
(function () {
  'use strict';
  var d = document, root = d.documentElement;
  root.classList.remove('no-js');
  var cfg = window.PS_CONFIG || {};
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Header: solid after 80px */
  var header = d.querySelector('.site-header');
  if (header && !d.body.classList.contains('solid-header')) {
    var onScroll = function () { header.classList.toggle('is-solid', window.scrollY > 80); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* Drawer menu */
  var drawer = d.getElementById('drawer');
  var opener = d.querySelector('[data-open-menu]');
  function setDrawer(open) {
    if (!drawer) return;
    drawer.classList.toggle('is-open', open);
    drawer.setAttribute('aria-hidden', open ? 'false' : 'true');
    if (opener) opener.setAttribute('aria-expanded', open ? 'true' : 'false');
    d.body.classList.toggle('no-scroll', open);
    if (open) { var f = drawer.querySelector('.drawer__close'); f && f.focus(); }
    else if (opener) opener.focus();
  }
  if (drawer && opener) {
    opener.addEventListener('click', function () { setDrawer(true); });
    drawer.querySelectorAll('[data-close-menu]').forEach(function (el) { el.addEventListener('click', function () { setDrawer(false); }); });
    drawer.querySelectorAll('nav a').forEach(function (a) { a.addEventListener('click', function () { setDrawer(false); }); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && drawer.classList.contains('is-open')) setDrawer(false); });
  }

  /* Scroll reveal */
  var reveals = d.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  } else { reveals.forEach(function (el) { el.classList.add('is-in'); }); }

  /* Hero video: only load on capable connections, never when reduced motion is set */
  var hv = d.querySelector('video[data-hero]');
  if (hv) {
    var conn = navigator.connection || {};
    if (reduce || conn.saveData || /2g/.test(conn.effectiveType || '')) { hv.remove(); }
    else {
      var startVideo = function () {
        var small = window.innerWidth < 900;
        hv.querySelectorAll('source').forEach(function (s) { s.src = s.getAttribute(small ? 'data-src-sm' : 'data-src'); });
        hv.load();
        var p = hv.play(); if (p && p.catch) p.catch(function () {});
        hv.addEventListener('playing', function () { hv.style.opacity = 1; });
      };
      // The poster paints first; the video starts once the page has settled.
      var later = function () { (window.requestIdleCallback || function (f) { setTimeout(f, 200); })(startVideo, { timeout: 2500 }); };
      if (d.readyState === 'complete') later(); else window.addEventListener('load', later);
    }
  }

  /* Carousels */
  function initCarousel(c) {
    var track = c.querySelector('.carousel__track');
    var slides = track.children; var n = slides.length;
    var dots = c.querySelector('.carousel__dots');
    if (n < 2) { c.querySelectorAll('.carousel__btn').forEach(function (b) { b.remove(); }); return; }
    var label = c.getAttribute('data-label') || 'photo';
    for (var i = 0; i < n; i++) {
      var b = d.createElement('button'); b.type = 'button';
      b.setAttribute('aria-label', 'Show ' + label + ' ' + (i + 1) + ' of ' + n);
      (function (k) { b.addEventListener('click', function () { go(k); }); })(i);
      dots.appendChild(b);
    }
    function idx() { return Math.round(track.scrollLeft / track.clientWidth); }
    function go(k) { k = (k + n) % n; track.scrollTo({ left: k * track.clientWidth, behavior: reduce ? 'auto' : 'smooth' }); }
    function mark() { var k = idx(); Array.prototype.forEach.call(dots.children, function (b, j) { b.setAttribute('aria-current', j === k ? 'true' : 'false'); }); }
    track.addEventListener('scroll', function () { window.requestAnimationFrame(mark); }, { passive: true });
    c.querySelector('.carousel__btn--prev').addEventListener('click', function () { go(idx() - 1); });
    c.querySelector('.carousel__btn--next').addEventListener('click', function () { go(idx() + 1); });
    mark();
  }
  var carousels = d.querySelectorAll('[data-carousel]');
  if ('IntersectionObserver' in window) {
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { cio.unobserve(en.target); initCarousel(en.target); } });
    }, { rootMargin: '200px 0px' });
    carousels.forEach(function (c) { cio.observe(c); });
  } else { carousels.forEach(initCarousel); }

  /* Lightbox (photos + video) */
  var lb = d.getElementById('lightbox');
  if (lb) {
    var stage = lb.querySelector('.lightbox__stage'), cap = lb.querySelector('.lightbox__cap');
    var group = [], at = 0, lastFocus = null;
    function render() {
      var it = group[at]; stage.innerHTML = '';
      var el;
      if (it.type === 'video') {
        el = d.createElement('video'); el.controls = true; el.autoplay = true; el.muted = true; el.loop = true; el.playsInline = true;
        el.setAttribute('playsinline', ''); el.poster = it.poster || '';
        it.sources.forEach(function (s) { var so = d.createElement('source'); so.src = s.src; so.type = s.type; el.appendChild(so); });
      } else {
        el = d.createElement('img'); el.src = it.src; el.alt = it.alt || '';
      }
      stage.appendChild(el); cap.textContent = it.alt || '';
    }
    function open(list, k) { group = list; at = k; lastFocus = d.activeElement; render(); lb.classList.add('is-open'); lb.setAttribute('aria-hidden', 'false'); d.body.classList.add('no-scroll'); lb.querySelector('.lightbox__close').focus(); }
    function close() { lb.classList.remove('is-open'); lb.setAttribute('aria-hidden', 'true'); stage.innerHTML = ''; d.body.classList.remove('no-scroll'); lastFocus && lastFocus.focus(); }
    function step(k) { at = (at + k + group.length) % group.length; render(); }
    d.querySelectorAll('[data-lightbox]').forEach(function (wrap) {
      var items = Array.prototype.slice.call(wrap.querySelectorAll('[data-full], [data-video]'));
      var list = items.map(function (b) {
        if (b.hasAttribute('data-video')) {
          return { type: 'video', alt: b.getAttribute('data-alt'), poster: b.getAttribute('data-poster'),
            sources: [{ src: b.getAttribute('data-webm'), type: 'video/webm' }, { src: b.getAttribute('data-video'), type: 'video/mp4' }] };
        }
        return { type: 'img', src: b.getAttribute('data-full'), alt: b.getAttribute('data-alt') };
      });
      items.forEach(function (b, k) { b.addEventListener('click', function (e) { e.preventDefault(); open(list, k); }); });
    });
    lb.querySelector('.lightbox__close').addEventListener('click', close);
    lb.querySelector('.lightbox__prev').addEventListener('click', function () { step(-1); });
    lb.querySelector('.lightbox__next').addEventListener('click', function () { step(1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
    d.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('is-open')) return;
      if (e.key === 'Escape') close(); else if (e.key === 'ArrowLeft') step(-1); else if (e.key === 'ArrowRight') step(1);
    });
    var sx = null;
    lb.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', function (e) { if (sx === null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) step(dx < 0 ? 1 : -1); sx = null; });
  }

  /* Promo ribbon: hides itself after the end date, or once dismissed */
  var rib = d.getElementById('promo');
  if (rib) {
    var ends = Date.parse(rib.getAttribute('data-ends'));
    var dismissed = false; try { dismissed = sessionStorage.getItem('ps-promo') === '1'; } catch (e) {}
    if ((ends && Date.now() > ends) || dismissed) rib.remove();
    else {
      rib.hidden = false;
      rib.querySelector('.ribbon__close').addEventListener('click', function () { rib.remove(); try { sessionStorage.setItem('ps-promo', '1'); } catch (e) {} });
    }
  }

  /* Book-direct card: once per visit, after half the page */
  var card = d.getElementById('direct-card');
  if (card) {
    var seen = false; try { seen = sessionStorage.getItem('ps-direct') === '1'; } catch (e) {}
    if (!seen) {
      var ticking = false, total = 0;
      var measure = function () { total = d.documentElement.scrollHeight - window.innerHeight; };
      window.addEventListener('load', measure); window.addEventListener('resize', measure);
      var check = function () {
        if (ticking) return; ticking = true;
        requestAnimationFrame(function () { ticking = false; test(); });
      };
      var test = function () {
        if (!total) measure();
        if (total > 0 && window.scrollY / total > 0.5) {
          card.hidden = false; requestAnimationFrame(function () { card.classList.add('is-in'); });
          try { sessionStorage.setItem('ps-direct', '1'); } catch (e) {}
          window.removeEventListener('scroll', check);
        }
      };
      window.addEventListener('scroll', check, { passive: true });
      card.querySelector('.direct-card__close').addEventListener('click', function () { card.classList.remove('is-in'); setTimeout(function () { card.hidden = true; }, 600); });
      card.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { card.classList.remove('is-in'); }); });
    }
  }

  /* Prefill unit from "Inquire" buttons */
  d.querySelectorAll('[data-inquire]').forEach(function (a) {
    a.addEventListener('click', function () {
      var sel = d.getElementById('f-unit'); if (sel) sel.value = a.getAttribute('data-inquire');
    });
  });

  /* Inquiry form → WhatsApp or email */
  var form = d.getElementById('inquiry-form');
  if (form) {
    var inEl = d.getElementById('f-in'), outEl = d.getElementById('f-out'), err = form.querySelector('.form-error');
    var today = new Date(); today.setMinutes(today.getMinutes() - today.getTimezoneOffset());
    var iso = today.toISOString().slice(0, 10);
    inEl.min = iso; outEl.min = iso;
    inEl.addEventListener('change', function () { outEl.min = inEl.value || iso; if (outEl.value && outEl.value <= inEl.value) outEl.value = ''; });
    function fmt(v) { if (!v) return ''; var p = v.split('-'); var m = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][+p[1] - 1]; return +p[2] + ' ' + m + ' ' + p[0]; }
    function message() {
      var f = form.elements;
      var lines = ['Hello Palawan Staycation, I would like to ask about a stay.', ''];
      lines.push('Name: ' + f.name.value.trim());
      lines.push('Check-in: ' + fmt(f.checkin.value));
      lines.push('Check-out: ' + fmt(f.checkout.value));
      lines.push('Guests: ' + f.guests.value);
      lines.push('Unit: ' + f.unit.value);
      if (f.message.value.trim()) { lines.push(''); lines.push(f.message.value.trim()); }
      return lines.join('\n');
    }
    function valid() {
      var f = form.elements;
      if (!f.name.value.trim()) return 'Please add your name.';
      if (!f.checkin.value || !f.checkout.value) return 'Please choose your check-in and check-out dates.';
      if (f.checkout.value <= f.checkin.value) return 'Check-out needs to be after check-in.';
      return '';
    }
    function send(via) {
      var problem = valid(); err.textContent = problem;
      if (problem) { var first = form.querySelector(':invalid') || form.elements.name; first && first.focus(); return; }
      var text = message();
      if (via === 'email') {
        window.location.href = 'mailto:' + cfg.email + '?subject=' + encodeURIComponent('Stay inquiry: ' + form.elements.unit.value + ', ' + fmt(form.elements.checkin.value)) + '&body=' + encodeURIComponent(text);
      } else {
        window.open('https://wa.me/' + cfg.whatsapp + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
      }
    }
    form.addEventListener('submit', function (e) { e.preventDefault(); send('whatsapp'); });
    var em = form.querySelector('[data-send-email]');
    em && em.addEventListener('click', function () { send('email'); });
  }
})();
