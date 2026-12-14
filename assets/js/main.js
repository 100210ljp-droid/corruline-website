/* Corruline site interactions */
(function () {
  'use strict';

  var CONFIG = {
    email: 'bpf2000@foxmail.com',
    whatsapp: '8615099817100',
    // Optional: set to your Formspree / form endpoint to submit directly without opening an email app.
    formEndpoint: ''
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

    function values() {
      var get = function (id) { var el = document.getElementById(id); return el ? el.value.trim() : ''; };
      return {
        name: get('inq-name'),
        company: get('inq-company'),
        whatsapp: get('inq-whatsapp'),
        email: get('inq-email'),
        country: get('inq-country'),
        product: get('inq-product'),
        quantity: get('inq-quantity'),
        message: get('inq-message'),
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

    function showStatus(text) {
      if (!status) return;
      status.textContent = text;
      status.style.display = 'block';
    }

    var emailBtn = document.getElementById('send-email');
    if (emailBtn) {
      emailBtn.addEventListener('click', function () {
        var v = validate(); if (!v) return;
        var text = buildText(v);
        var subject = 'Inquiry: ' + (v.product || 'Corrugated Boxes') + ' - ' + (v.company || v.name);
        window.location.href = 'mailto:' + CONFIG.email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(text);
        showStatus('Your email draft is ready. Please send it in your email app. For a faster reply, also use the WhatsApp button.');
        if (CONFIG.formEndpoint) postToEndpoint(v);
      });
    }

    var waBtn = document.getElementById('send-whatsapp');
    if (waBtn) {
      waBtn.addEventListener('click', function () {
        var v = validate(); if (!v) return;
        var text = buildText(v);
        window.open('https://wa.me/' + CONFIG.whatsapp + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
        showStatus('WhatsApp is opening with your inquiry. Press send there to reach our sales team.');
        if (CONFIG.formEndpoint) postToEndpoint(v);
      });
    }

    function postToEndpoint(v) {
      fetch(CONFIG.formEndpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(v)
      }).catch(function () {});
    }

    // Quick WhatsApp links anywhere on the page
    document.querySelectorAll('[data-wa-text]').forEach(function (el) {
      el.addEventListener('click', function () {
        window.open('https://wa.me/' + CONFIG.whatsapp + '?text=' + encodeURIComponent(el.getAttribute('data-wa-text')), '_blank', 'noopener');
      });
    });
  }
})();
