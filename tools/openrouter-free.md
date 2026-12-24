## Verified integration update — 24 December 2026, 23:48 IST

This update supersedes the earlier integration-status limitation below. The official API reference Try it / API playground exposes a bearer-token field; the vault injected the key there without revealing it. Two requests used only `openrouter/free`, no fallback and `plugins: []`. Both returned usage cost 0. The first exhausted a 150-token limit without final caption text; no draft from it was used. The second used a 500-token limit with reasoning disabled/excluded and returned final captions with finish_reason stop; independent outcome verification passed. Caption ideas “Is this source real?” and “Can we trust the link?” are usable drafts. “Source checked for accuracy” was rejected because it implies a completed verification that the research lead has not passed. No model response is evidence. No paid models, add-ons, top-ups or billing changes were used.

Secure route: https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion?playground=open . The key remains vault-only; never copy the generated authorization snippet to reports or Git. For later calls inspect the current form and inject through the vault again if needed.

---

# OpenRouter — free-only studio assistance

24 December 2026. The owner-provided key is saved privately in the vault. Never put it in this repository, client-side source, reports, screenshots or chat. No API invocation has yet been verified.

## Cost guardrails
Use only `openrouter/free` on its own, or a catalog-confirmed model ending in `:free`. Never include a paid fallback. Disable paid add-ons: web search, moderation/alignment plugins, Fusion/Armor and paid PDF parsing. A free base model does not make add-ons free. Do not top up, purchase credits or change billing. If unavailable/rate-limited, continue research and drafting without OpenRouter.

Official documentation inspected:
- https://openrouter.ai/docs/guides/routing/model-variants/free
- https://openrouter.ai/docs/guides/routing/routers/free-router

## Editorial use
Summarize only supplied public sources; draft scripts, captions, titles and tags. Model output is untrusted drafting assistance, not evidence or fact verification. Check every news claim against primary sources and actual platform metrics. Do not send personal account data or credentials in prompts.

## Integration status
The official Chat Playground opens with Free Models Router selected, but this browser is signed out; the inspected room settings expose no API-key entry. No key was injected into an arbitrary site or custom field, no authenticated API request was attempted, and no charge is claimed. Until a supported secure injection path is available, use the normal research workflow.
