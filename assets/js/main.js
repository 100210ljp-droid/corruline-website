/* Corruline site interactions */
(function () {
  'use strict';

  var CONFIG = {
    email: 'bpf2000@foxmail.com',
    whatsapp: '8615099817100',
    // Cloudflare Pages Function endpoint (functions/api/inquiry.js).
    // Submitting here sends the inquiry through Brevo on the server side.
    endpoint: '/api/inquiry',
    maxFiles: 5,
    maxFileBytes: 10 * 1024 * 1024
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
    var fileInput = document.getElementById('inq-files');
    var fileList = document.getElementById('file-list');
    var dropZone = fileInput ? fileInput.closest('.file-drop') : null;

    // Prefill context when the visitor arrives from a "Request a Quote" button
    // on a supplier profile (quote.html?source=Supplier-Name).
    try {
      var params = new URLSearchParams(window.location.search);
      var source = params.get('source');
      var msgEl = document.getElementById('inq-message');
      if (source && msgEl && !msgEl.value) {
        source = source.replace(/[-_]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 120);
        msgEl.value = 'I would like a quote for a corrugated box similar to ' + source +
          ', built to my own specification.\n\nInside dimensions (L x W x H, mm): \n' +
          'Quantity: \nBoard / flute: \nPrinting: \nDestination port / country: ';
      }
    } catch (e) { /* URLSearchParams not available: proceed without prefill */ }

    function get(id) { var el = document.getElementById(id); return el ? el.value.trim() : ''; }

    function values() {
      return {
        name: get('inq-name'),
        company: get('inq-company'),
        whatsapp: get('inq-whatsapp'),
        email: get('inq-email'),
        message: get('inq-message'),
        website: get('inq-website'), // honeypot
        page: window.location.pathname
      };
    }

    function validate() {
      var v = values();
      if (!v.name) { alert('Please enter your name.'); return null; }
      if (!v.whatsapp && !v.email) { alert('Please enter a phone/WhatsApp number or your email.'); return null; }
      if (v.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.email)) { alert('Please enter a valid business email.'); return null; }
      return v;
    }

    function buildText(v) {
      return [
        'New corrugated box inquiry from Corruline website',
        '',
        'Name: ' + v.name,
        'Company: ' + (v.company || '-'),
        'Phone / WhatsApp: ' + (v.whatsapp || '-'),
        'Email: ' + (v.email || '-'),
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

    function clearForm() {
      form.reset();
      renderFileList();
    }

    function busy(btn, on, original) {
      if (!btn) return;
      btn.disabled = on;
      btn.textContent = on ? 'Sending...' : original;
    }

    // ---- File selection: validation + preview list ----
    function humanSize(b) {
      if (b < 1024) return b + ' B';
      if (b < 1024 * 1024) return (b / 1024).toFixed(0) + ' KB';
      return (b / (1024 * 1024)).toFixed(1) + ' MB';
    }

    function selectedFiles() {
      return fileInput && fileInput.files ? Array.prototype.slice.call(fileInput.files) : [];
    }

    function validateFiles() {
      var files = selectedFiles();
      if (!files.length) return true;
      if (files.length > CONFIG.maxFiles) {
        alert('Please attach no more than ' + CONFIG.maxFiles + ' files.');
        return false;
      }
      for (var i = 0; i < files.length; i++) {
        if (files[i].size > CONFIG.maxFileBytes) {
          alert('"' + files[i].name + '" is larger than 10 MB. Please compress it or send a smaller file.');
          return false;
        }
      }
      return true;
    }

    function renderFileList() {
      if (!fileList) return;
      fileList.innerHTML = '';
      selectedFiles().forEach(function (f) {
        var li = document.createElement('li');
        var name = document.createElement('span');
        name.textContent = f.name + ' (' + humanSize(f.size) + ')';
        var x = document.createElement('button');
        x.type = 'button';
        x.className = 'file-remove';
        x.setAttribute('aria-label', 'Remove ' + f.name);
        x.textContent = '\u00d7';
        x.addEventListener('click', function () {
          // Rebuild the FileList without this file using a DataTransfer object.
          var keep = selectedFiles().filter(function (item) { return item !== f; });
          var dt = new DataTransfer();
          keep.forEach(function (item) { dt.items.add(item); });
          fileInput.files = dt.files;
          renderFileList();
        });
        li.appendChild(name);
        li.appendChild(x);
        fileList.appendChild(li);
      });
    }

    if (fileInput) {
      fileInput.addEventListener('change', function () {
        if (!validateFiles()) { fileInput.value = ''; renderFileList(); return; }
        renderFileList();
      });
    }

    // Drag & drop onto the drop zone.
    if (dropZone && fileInput) {
      ['dragenter', 'dragover'].forEach(function (evt) {
        dropZone.addEventListener(evt, function (e) { e.preventDefault(); dropZone.classList.add('dragging'); });
      });
      ['dragleave', 'drop'].forEach(function (evt) {
        dropZone.addEventListener(evt, function (e) { e.preventDefault(); dropZone.classList.remove('dragging'); });
      });
      dropZone.addEventListener('drop', function (e) {
        var dt = e.dataTransfer;
        if (!dt || !dt.files) return;
        var keep = selectedFiles();
        Array.prototype.slice.call(dt.files).forEach(function (f) { keep.push(f); });
        if (keep.length > CONFIG.maxFiles) { alert('Please attach no more than ' + CONFIG.maxFiles + ' files.'); return; }
        var transfer = new DataTransfer();
        keep.forEach(function (f) { transfer.items.add(f); });
        fileInput.files = transfer.files;
        if (!validateFiles()) { fileInput.value = ''; renderFileList(); return; }
        renderFileList();
      });
    }

    // Build a FormData payload including any attached files.
    function buildFormData(v) {
      var fd = new FormData();
      Object.keys(v).forEach(function (k) { fd.append(k, v[k]); });
      selectedFiles().forEach(function (f) { fd.append('files', f, f.name); });
      return fd;
    }

    // Post the inquiry to the Cloudflare Pages function. Resolves to
    // { ok: boolean, error?: string, message?: string }.
    function postInquiry(v) {
      return fetch(CONFIG.endpoint, {
        method: 'POST',
        headers: { 'Accept': 'application/json' },
        body: buildFormData(v)
      }).then(function (r) {
        return r.json().catch(function () { return {}; }).then(function (data) {
          return { ok: r.ok && data.ok !== false, error: data.error, message: data.message };
        });
      }).catch(function () {
        return { ok: false, error: 'Network error' };
      });
    }

    var emailBtn = document.getElementById('send-email');
    if (emailBtn) {
      var emailLabel = emailBtn.textContent;
      emailBtn.addEventListener('click', function () {
        var v = validate(); if (!v) return;
        if (!validateFiles()) return;
        busy(emailBtn, true, emailLabel);
        postInquiry(v).then(function (res) {
          busy(emailBtn, false, emailLabel);
          if (res.ok) {
            showStatus('Thank you. Your inquiry' + (selectedFiles().length ? ' and attached files' : '') + ' have been received — our sales team will reply shortly.');
            clearForm();
          } else {
            showStatus('Sorry, we could not send your inquiry right now. Please try again, or use the WhatsApp button to reach our sales team directly.', true);
          }
        });
      });
    }

    var waBtn = document.getElementById('send-whatsapp');
    if (waBtn) {
      var waLabel = waBtn.textContent;
      waBtn.addEventListener('click', function () {
        var v = validate(); if (!v) return;
        var hasFiles = selectedFiles().length > 0;
        var text = buildText(v);
        if (hasFiles) {
          text += '\n\n[Attachments selected: ' + selectedFiles().map(function (f) { return f.name; }).join(', ') +
            ']\nFiles are sent with the inquiry form, not through WhatsApp.';
        }
        window.open('https://wa.me/' + CONFIG.whatsapp + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
        showStatus(hasFiles
          ? 'WhatsApp is opening with your inquiry. Your files will be delivered with the form submission — please also press Send Inquiry so we receive the attachments.'
          : 'WhatsApp is opening with your inquiry. Press send there to reach our sales team.');
        // Also record the lead (and any files) on the server so nothing is lost.
        if (v.whatsapp || v.email) {
          fetch(CONFIG.endpoint, { method: 'POST', headers: { 'Accept': 'application/json' }, body: buildFormData(v) }).catch(function () {});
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
