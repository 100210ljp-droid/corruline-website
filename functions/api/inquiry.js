// Cloudflare Pages Function: POST /api/inquiry
// Receives the site inquiry form and sends the email through Brevo (sib-api-v3).
//
// Required secret (set in Cloudflare Dashboard > Pages > project > Settings >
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

  let v;
  try {
    v = await request.json();
  } catch (e) {
    return json({ ok: false, error: 'Invalid request body.' }, 400);
  }

  // Honeypot: hidden field that real users never fill.
  if (v.website) return json({ ok: true });

  const name = String(v.name || '').trim();
  const whatsapp = String(v.whatsapp || '').trim();
  const email = String(v.email || '').trim();

  if (!name) return json({ ok: false, error: 'Name is required.' }, 400);
  if (!whatsapp && !email) return json({ ok: false, error: 'Please provide a WhatsApp number or a business email.' }, 400);
  if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return json({ ok: false, error: 'Invalid email address.' }, 400);

  const apiKey = env.BREVO_API_KEY;
  if (!apiKey) return json({ ok: false, error: 'Mail service is not configured yet.' }, 500);

  const fromEmail = env.BREVO_FROM_EMAIL || FROM_EMAIL;
  const fromName = env.BREVO_FROM_NAME || FROM_NAME;
  const toEmail = env.BREVO_TO_EMAIL || TO_EMAIL;
  const toName = env.BREVO_TO_NAME || TO_NAME;

  const rows = [
    ['Name', name],
    ['Company', String(v.company || '').trim()],
    ['WhatsApp', whatsapp],
    ['Email', email],
    ['Country', String(v.country || '').trim()],
    ['Product Type', String(v.product || '').trim()],
    ['Quantity', String(v.quantity || '').trim()],
    ['Message / Specifications', String(v.message || '').trim()],
    ['Source Page', String(v.page || '').trim()]
  ];

  const subject = 'New Inquiry: ' + (String(v.product || '').trim() || 'Corrugated Boxes') +
    ' - ' + (String(v.company || '').trim() || name);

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
    sender: { email: fromEmail, name: fromName },
    to: [{ email: toEmail, name: toName }],
    subject: subject,
    htmlContent: htmlBody,
    textContent: textBody
  };
  // Let the sales team reply straight to the buyer.
  if (email) payload.replyTo = { email: email, name: name };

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
