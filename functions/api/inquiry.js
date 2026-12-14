// Cloudflare Pages Function: POST /api/inquiry
// Receives the site inquiry form (multipart/form-data, supports file uploads)
// and sends the email through Brevo (sib-api-v3), attaching uploaded files.
//
// Required secret (Cloudflare Dashboard > Pages > project > Settings >
// Environment variables > Secrets):
//   BREVO_API_KEY   - your Brevo API key
//
// Optional variables (plain text, same place):
//   BREVO_FROM_EMAIL  - default melody@corruline.com (must be a verified sender in Brevo)
//   BREVO_FROM_NAME   - default "Corruline Inquiry"
//   BREVO_TO_EMAIL    - default bpf2000@foxmail.com (where inquiries are delivered)
//   BREVO_TO_NAME     - default "Corruline Sales"

const FROM_EMAIL = 'melody@corruline.com';
const FROM_NAME = 'Corruline Inquiry';
const TO_EMAIL = 'bpf2000@foxmail.com';
const TO_NAME = 'Corruline Sales';

// Upload limits (kept conservative for Brevo + Workers request-size limits).
const MAX_FILES = 5;
const MAX_FILE_BYTES = 10 * 1024 * 1024;      // 10 MB per file
const MAX_TOTAL_BYTES = 20 * 1024 * 1024;     // 20 MB total attachments

function json(data, status) {
  return new Response(JSON.stringify(data), {
    status: status || 200,
    headers: {
      'Content-Type': 'application/json; charset=utf-8',
      'Access-Control-Allow-Origin': '*'
    }
  });
}

function esc(s) {
  return String(s == null ? '' : s)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}

// ArrayBuffer -> base64, Workers-safe (no Node Buffer dependency).
function toBase64(buffer) {
  const bytes = new Uint8Array(buffer);
  let binary = '';
  const chunk = 0x8000; // avoid call-stack limits on large files
  for (let i = 0; i < bytes.length; i += chunk) {
    binary += String.fromCharCode.apply(null, bytes.subarray(i, i + chunk));
  }
  return btoa(binary);
}

function safeName(name) {
  return String(name || 'attachment').split(/[\\/]/).pop().replace(/[^\w.\- ]/g, '_').slice(0, 120) || 'attachment';
}

export async function onRequest(context) {
  const { request, env } = context;

  if (request.method === 'OPTIONS') {
    return new Response(null, { status: 204, headers: {
      'Access-Control-Allow-Origin': '*',
      'Access-Control-Allow-Methods': 'POST, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type'
    }});
  }
  if (request.method !== 'POST') return json({ ok: false, error: 'Method not allowed' }, 405);

  // Parse multipart form data (also accepts plain JSON for backwards compatibility).
  const ctype = request.headers.get('content-type') || '';
  let form = null;
  let jsonBody = null;
  if (ctype.indexOf('multipart/form-data') === 0 || ctype.indexOf('application/x-www-form-urlencoded') === 0) {
    try { form = await request.formData(); }
    catch (e) { return json({ ok: false, error: 'Invalid form data.' }, 400); }
  } else {
    try { jsonBody = await request.json(); }
    catch (e) { return json({ ok: false, error: 'Invalid request body.' }, 400); }
  }

  const field = function (key) {
    if (form) {
      const val = form.get(key);
      return val && typeof val !== 'object' ? String(val).trim() : '';
    }
    return String((jsonBody && jsonBody[key]) || '').trim();
  };

  // Honeypot: hidden field that real users never fill.
  if (field('website')) return json({ ok: true });

  const name = field('name');
  const whatsapp = field('whatsapp');
  const email = field('email');

  if (!name) return json({ ok: false, error: 'Name is required.' }, 400);
  if (!whatsapp && !email) return json({ ok: false, error: 'Please provide a WhatsApp number or a business email.' }, 400);
  if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return json({ ok: false, error: 'Invalid email address.' }, 400);

  const apiKey = env.BREVO_API_KEY;
  if (!apiKey) return json({ ok: false, error: 'Mail service is not configured yet.' }, 500);

  // Collect uploaded files.
  let files = [];
  if (form) {
    files = form.getAll('files').filter(function (f) { return f && typeof f !== 'string' && f.size > 0; });
  }
  if (files.length > MAX_FILES) {
    return json({ ok: false, error: 'Please attach no more than ' + MAX_FILES + ' files.' }, 400);
  }
  let totalBytes = 0;
  for (const f of files) {
    if (f.size > MAX_FILE_BYTES) {
      return json({ ok: false, error: 'Each file must be under 10 MB. (' + safeName(f.name) + ')' }, 400);
    }
    totalBytes += f.size;
  }
  if (totalBytes > MAX_TOTAL_BYTES) {
    return json({ ok: false, error: 'Total attachment size must be under 20 MB.' }, 400);
  }

  const rows = [
    ['Name', name],
    ['Company', field('company')],
    ['WhatsApp', whatsapp],
    ['Email', email],
    ['Country', field('country')],
    ['Product Type', field('product')],
    ['Quantity', field('quantity')],
    ['Message / Specifications', field('message')],
    ['Source Page', field('page')],
    ['Attachments', files.length ? files.map(function (f) { return safeName(f.name); }).join(', ') : '-']
  ];

  const subject = 'New Inquiry: ' + (field('product') || 'Corrugated Boxes') +
    ' - ' + (field('company') || name);

  const textBody = rows.map(function (r) { return r[0] + ': ' + (r[1] || '-'); }).join('\n');
  const htmlRows = rows.map(function (r) {
    return '<tr><td style="padding:8px 12px;font-weight:600;color:#16324f;width:170px;vertical-align:top;border-bottom:1px solid #eee">' +
      esc(r[0]) + '</td><td style="padding:8px 12px;color:#333;vertical-align:top;border-bottom:1px solid #eee">' +
      (r[1] ? esc(r[1]).replace(/\n/g, '<br>') : '-') + '</td></tr>';
  }).join('');
  const htmlBody = '<div style="font-family:Arial,Helvetica,sans-serif;max-width:680px">' +
    '<h2 style="color:#16324f;margin:0 0 12px">New Corruline website inquiry</h2>' +
    '<table style="width:100%;border-collapse:collapse;font-size:14px">' + htmlRows + '</table>' +
    '<p style="color:#888;font-size:12px;margin-top:16px">MOQ 5,000 units per design. Reply directly to this email to contact the buyer.</p></div>';

  const payload = {
    sender: { email: env.BREVO_FROM_EMAIL || FROM_EMAIL, name: env.BREVO_FROM_NAME || FROM_NAME },
    to: [{ email: env.BREVO_TO_EMAIL || TO_EMAIL, name: env.BREVO_TO_NAME || TO_NAME }],
    subject: subject,
    htmlContent: htmlBody,
    textContent: textBody
  };
  if (email) payload.replyTo = { email: email, name: name };

  // Encode each uploaded file as a Brevo attachment.
  if (files.length) {
    payload.attachment = [];
    for (const f of files) {
      const buf = await f.arrayBuffer();
      payload.attachment.push({ content: toBase64(buf), name: safeName(f.name) });
    }
  }

  try {
    const resp = await fetch('https://api.brevo.com/v3/smtp/email', {
      method: 'POST',
      headers: {
        'accept': 'application/json',
        'api-key': apiKey,
        'content-type': 'application/json'
      },
      body: JSON.stringify(payload)
    });

    if (!resp.ok) {
      let detail = '';
      try { detail = (await resp.json()).message || ''; } catch (e) { /* ignore */ }
      return json({ ok: false, error: 'Mail provider error (' + resp.status + '). ' + detail }, 502);
    }
    return json({ ok: true, message: 'Thank you. Your inquiry has been received.' });
  } catch (e) {
    return json({ ok: false, error: 'Could not send the inquiry. Please try the WhatsApp button.' }, 502);
  }
}
