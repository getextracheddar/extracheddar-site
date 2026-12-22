import { EmailMessage } from "cloudflare:email";
import { handleAsk, FROM, TO } from "./ask.js";

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/api/ask") {
      return handleAsk(request, (raw) => env.MAIL.send(new EmailMessage(FROM, TO, raw)));
    }
    return env.ASSETS.fetch(request);   // everything else is the static site
  },
};
