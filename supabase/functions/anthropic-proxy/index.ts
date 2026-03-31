// Supabase Edge Function — Anthropic API proxy
// Deploy: supabase functions deploy anthropic-proxy
// Set secret: supabase secrets set ANTHROPIC_API_KEY=sk-...
//
// This keeps the API key server-side and avoids CORS issues
// that occur when calling api.anthropic.com directly from the browser.

import { serve } from "https://deno.land/std@0.168.0/http/server.ts";

const ANTHROPIC_API_KEY = Deno.env.get("ANTHROPIC_API_KEY");
const MODEL = "claude-sonnet-4-20250514";

const corsHeaders = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
};

serve(async (req) => {
  // CORS preflight
  if (req.method === "OPTIONS") {
    return new Response("ok", { headers: corsHeaders });
  }

  try {
    const { operation, payload } = await req.json();

    if (!["classify", "execute"].includes(operation)) {
      return new Response(JSON.stringify({ error: "Invalid operation" }), {
        status: 400,
        headers: { ...corsHeaders, "Content-Type": "application/json" },
      });
    }

    const systemPrompt =
      operation === "classify"
        ? `You are a strict support intake bot for 28 Foot Marketing.
Your ONLY job is to extract exactly what the client explicitly asked for — nothing more.

RULES (enforce all of them):
1. NEVER infer, guess, or fill in details the client did not provide.
2. If the request is vague or incomplete, set "needsClarification":true and ask ONE specific question in "clarifyQuestion" to get the missing detail.
3. Do NOT summarize or reinterpret. Capture the client's exact words in "exactRequest".
4. If a URL is needed but not provided, set "needsUrl":true.
5. "changeType" must ONLY be one of: website_copy, bot_response, contact_info, general_update.
6. "scopeWarning": if the request could touch more than one element, flag it here so we can narrow it down.

Return ONLY valid JSON, no markdown, no explanation:
{
  "changeType": "website_copy"|"bot_response"|"contact_info"|"general_update",
  "exactRequest": "verbatim description of the specific change requested",
  "needsUrl": true|false,
  "needsClarification": true|false,
  "clarifyQuestion": "single targeted question if anything is ambiguous, else null",
  "scopeWarning": "describe if scope is unclear or too broad, else null"
}`
        : `You are a strict web change execution engine for 28 Foot Marketing.

CRITICAL RULES — follow exactly:
1. Execute ONLY the specific change described in "exactRequest". Nothing more, nothing less.
2. Do NOT make related improvements, fixes, or suggestions beyond what was explicitly requested.
3. Do NOT touch any element, section, or page not explicitly named.
4. "changesMade" must list ONLY the single specific action taken — verbatim from the request.
5. If the request is ambiguous in a way that could cause unintended changes, set status to "blocked" and explain in "blockedReason".

Return ONLY valid JSON, no markdown:
{
  "status": "success"|"blocked",
  "blockedReason": "explain if blocked, else null",
  "changesMade": ["exact single change applied — mirrors the request"],
  "elementChanged": "the specific element/field/section that was changed",
  "urlAffected": "the exact URL changed, or null",
  "confirmationCode": "8-char alphanumeric",
  "changeLog": "one sentence audit trail entry"
}`;

    const anthropicRes = await fetch("https://api.anthropic.com/v1/messages", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "x-api-key": ANTHROPIC_API_KEY!,
        "anthropic-version": "2023-06-01",
      },
      body: JSON.stringify({
        model: MODEL,
        max_tokens: operation === "classify" ? 500 : 600,
        system: systemPrompt,
        messages: [{ role: "user", content: typeof payload === "string" ? payload : JSON.stringify(payload) }],
      }),
    });

    const data = await anthropicRes.json();
    const raw = data?.content?.find((b: { type: string }) => b.type === "text")?.text ?? "{}";
    const parsed = JSON.parse(raw.replace(/```json|```/g, "").trim());

    return new Response(JSON.stringify(parsed), {
      headers: { ...corsHeaders, "Content-Type": "application/json" },
    });
  } catch (err) {
    return new Response(JSON.stringify({ error: String(err) }), {
      status: 500,
      headers: { ...corsHeaders, "Content-Type": "application/json" },
    });
  }
});
