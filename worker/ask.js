// Question inbox: validates a submitted question and builds the email.
// Pure functions (no Cloudflare imports) so they can be tested in Node.

export const TO = "extracheddarhq@gmail.com";            // a verified Email Routing destination
export const FROM = "questions@extracheddar.com";        // any address on the routed domain
export const MAX_Q = 500;

const json = (obj, status = 200) =>
  new Response(JSON.stringify(obj), { status, headers: { "content-type": "application/json", "cache-control": "no-store" } });

const clean = (s) => String(s || "").replace(/[\u0000-\u001f\u007f]+/g, " ").trim();

export function validate(body) {
  if (!body || typeof body !== "object") return { error: "Bad request" };
  const q = clean(body.q);
  if (q.length < 3) return { error: "Please type a question" };
  if (q.length > MAX_Q) return { error: "Question is too long" };
  let email = clean(body.email);
  if (email && !/^[^\s@<>"]+@[^\s@<>"]+\.[^\s@<>"]+$/.test(email)) return { error: "That email does not look right" };
  if (email.length > 120) return { error: "That email is too long" };
  return { q, email };
}

function b64(str) {
  const bytes = new TextEncoder().encode(str);
  let bin = ""; for (const b of bytes) bin += String.fromCharCode(b);
  return btoa(bin).replace(/.{1,76}/g, "$&\r\n").trimEnd();
}

export function buildRaw({ q, email }, now = new Date(), id = crypto.randomUUID()) {
  const text = "A visitor sent a question through extracheddar.com:\n\n" + q + "\n\n" +
    (email ? "Reply to: " + email + "\n" : "No email left, so there is no one to reply to.\n") +
    "\nAdd it to the Quick Answers list if it is a good one.\n";
  const headers = [
    "From: Extra Cheddar website <" + FROM + ">",
    "To: " + TO,
    email ? "Reply-To: " + email : null,
    "Subject: New question from the website",
    "Message-ID: <" + id + "@extracheddar.com>",
    "Date: " + now.toUTCString(),
    "MIME-Version: 1.0",
    "Content-Type: text/plain; charset=utf-8",
    "Content-Transfer-Encoding: base64",
  ].filter(Boolean);
  return headers.join("\r\n") + "\r\n\r\n" + b64(text) + "\r\n";
}

// send(raw) is supplied by the Worker so tests can fake it.
export async function handleAsk(request, send) {
  if (request.method !== "POST") return json({ error: "POST only" }, 405);
  const origin = request.headers.get("Origin");
  if (origin && origin !== new URL(request.url).origin) return json({ error: "Forbidden" }, 403);
  if (Number(request.headers.get("content-length") || 0) > 4000) return json({ error: "Too large" }, 413);
  let body;
  try { body = await request.json(); } catch { return json({ error: "Bad request" }, 400); }
  if (body && body.website) return json({ ok: true });  // honeypot: pretend success to bots
  const v = validate(body);
  if (v.error) return json({ error: v.error }, 400);
  try { await send(buildRaw(v)); } catch (e) { return json({ error: "Could not send" }, 502); }
  return json({ ok: true });
}
