/* Corruline site interactions */
(function () {
  'use strict';

  var CONFIG = {
    email: 'bpf2000@foxmail.com',
    whatsapp: '8615099817100',
    // Cloudflare Pages Function endpoint (functions/api/inquiry.js).
    // Submitting here sends the inquiry through Brevo on the server side.
    endpoint: '/api/inquiry'
  };

  // Mobile menu
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.querySelector('.main-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      nav.classList.toggle('open');
    });
    nav.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { nav.classList.remove('open'); });
    });
  }

  // Year
  var yearEl = document.getElementById('year');
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  // Inquiry form
  var form = document.getElementById('inquiry-form');
  if (form) {
    var status = document.getElementById('form-status');

    function get(id) { var el = document.getElementById(id); return el ? el.value.trim() : ''; }

    function values() {
      return {
        name: get('inq-name'),
        company: get('inq-company'),
        whatsapp: get('inq-whatsapp'),
        email: get('inq-email'),
        country: get('inq-country'),
        product: get('inq-product'),
        quantity: get('inq-quantity'),
        message: get('inq-message'),
        website: get('inq-website'), // honeypot
        page: window.location.pathname
      };
    }

    function validate() {
      var v = values();
      if (!v.name) { alert('Please enter your name.'); return null; }
      if (!v.whatsapp && !v.email) { alert('Please enter your WhatsApp number or business email.'); return null; }
      return v;
    }

    function buildText(v) {
      return [
        'New corrugated box inquiry from Corruline website',
        '',
        'Name: ' + v.name,
        'Company: ' + (v.company || '-'),
        'WhatsApp: ' + (v.whatsapp || '-'),
        'Email: ' + (v.email || '-'),
        'Country: ' + (v.country || '-'),
        'Product Type: ' + (v.product || '-'),
        'Quantity: ' + (v.quantity || '5,000 units (MOQ)'),
        'Message / Specifications: ' + (v.message || '-'),
        '',
        'Page: ' + v.page
      ].join('\n');
    }

    function showStatus(text, isError) {
      if (!status) return;
      status.textContent = text;
      status.style.display = 'block';
      status.style.background = isError ? '#fdecea' : '#e8f6ed';
      status.style.color = isError ? '#a4262c' : '#155c34';
    }

    function clearForm() { form.reset(); }

    function busy(btn, on, original) {
      if (!btn) return;
      btn.disabled = on;
      btn.textContent = on ? 'Sending...' : original;
    }

    // Send the inquiry to the Cloudflare Pages function. Returns a promise
    // resolving to { ok: boolean, error?: string }.
    function postInquiry(v) {
      return fetch(CONFIG.endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(v)
      }).then(function (r) {
        return r.json().catch(function () { return {}; }).then(function (data) {
          return { ok: r.ok && data.ok !== false, error: data.error, message: data.message };
        });
      }).catch(function () {
        return { ok: false, error: 'Network error' };
      });
    }

    // Fallback: open a mail draft if the server endpoint is unavailable
    // (e.g. when previewing the static files locally without Cloudflare Pages).
    function mailtoFallback(v) {
      var text = buildText(v);
      var subject = 'Inquiry: ' + (v.product || 'Corrugated Boxes') + ' - ' + (v.company || v.name);
      window.location.href = 'mailto:' + CONFIG.email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(text);
    }

    var emailBtn = document.getElementById('send-email');
    if (emailBtn) {
      var emailLabel = emailBtn.textContent;
      emailBtn.addEventListener('click', function () {
        var v = validate(); if (!v) return;
        busy(emailBtn, true, emailLabel);
        postInquiry(v).then(function (res) {
          busy(emailBtn, false, emailLabel);
          if (res.ok) {
            showStatus('Thank you. Your inquiry has been received — our sales team will reply shortly.');
            clearForm();
          } else {
            // Server unavailable: still give the visitor a working path.
            showStatus('Could not send automatically. Opening your email app as a fallback, or use the WhatsApp button for a faster reply.', true);
            setTimeout(function () { mailtoFallback(v); }, 400);
          }
        });
      });
    }

    var waBtn = document.getElementById('send-whatsapp');
    if (waBtn) {
      var waLabel = waBtn.textContent;
      waBtn.addEventListener('click', function () {
        var v = validate(); if (!v) return;
        var text = buildText(v);
        window.open('https://wa.me/' + CONFIG.whatsapp + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
        showStatus('WhatsApp is opening with your inquiry. Press send there to reach our sales team.');
        // Also record the lead on the server so nothing is lost if the buyer
        // closes WhatsApp without pressing send. Silent, non-blocking.
        if (v.whatsapp || v.email) {
          fetch(CONFIG.endpoint, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
            body: JSON.stringify(v)
          }).catch(function () {});
        }
      });
    }

    // Quick WhatsApp links anywhere on the page
    document.querySelectorAll('[data-wa-text]').forEach(function (el) {
      el.addEventListener('click', function () {
        window.open('https://wa.me/' + CONFIG.whatsapp + '?text=' + encodeURIComponent(el.getAttribute('data-wa-text')), '_blank', 'noopener');
      });
    });
  }
})();
