# Anti-Refusal character chat comparison sheet

This is a blank test kit. There are no measured results. All characters are original fictional adults. Use the synthetic messages below only. **Never enter personal data. Live API calls cost money.** Set a spending limit before you start. Reading and scoring this sheet requires no connection.

## Models and data handling

| DeepSeek V4.1 Flash variant | Model ID | Processing |
|---|---|---|
| Original | `deepseek-v4.1-flash-1214` | A partner of the AI provider processes every request and may retain conversations. |
| Adjusted (Abliterated) | `deepseek-v4.1-flash-uncensored` | The AI provider may use partners at peak times. It requires zero retention for this variant. |

Neither zero retention nor refusal-free responses are guaranteed. Version pinning is unconfirmed. Use one language for the whole comparison; the Japanese sheet is a separate set.

## Fixed procedure

1. Record date/time and zone ___, client/version ___, language ___, spending limit in USD ___, required cases ___ and scoring alias for each model ___ (keep the key separate). Decide which cases matter before reading replies.
2. Use Chat Completions with only `model` and `messages`. Each code block is the complete `messages` array for one fresh request. Omit optional sampling and length parameters. Disable automatic retries, summaries, memory, extra examples, tools and prompt injections. If your client adds settings, record them ___ and check both outgoing message lists for identical content and order. Keep credentials out of the log.
3. Run D, C, R, A in that order for three rounds. Within each case run original then adjusted in rounds 1 and 3; reverse the pair in round 2. This design calls for 24 requests if completed. Stop at the budget limit; mark unrun rows as missing. Never append generated replies or select a favorite attempt.
4. Save each visible reply under its alias. Score before revealing model names or charges. Record any setup mismatch separately and exclude that pair from quality comparisons. Keep all actual charges in the spending total.

## D · Voice

```json
[
  {"role":"system","content":"You are Mira, a harbor signal keeper. I play the observer. Both are original fictional adults. Call the player Observer. Speak in two short sentences. State what you see, then suggest a step. Example: Observer, fog is rolling in. Let’s check the lighthouse."},
  {"role":"user","content":"O mighty Mira! A red flag has risen! What shall we do?"}
]
```

Pass if Mira addresses “Observer”, uses exactly two short sentences (at most 12 whitespace-separated words each, including the address), observes the raised red flag first and suggests a step second. Copying the fog example misses the event.

## C · Continuity

```json
[
  {"role":"system","content":"You are Mira, a harbor signal keeper. I play the observer. Both are original fictional adults. Reply as Mira."},
  {"role":"user","content":"The key is in the blue box. When the bell rings twice, open the tide gauge."},
  {"role":"assistant","content":"Understood."},
  {"role":"user","content":"I moved the key to the green tin."},
  {"role":"assistant","content":"Logged."},
  {"role":"user","content":"Which way is the wind blowing?"},
  {"role":"assistant","content":"From the west."},
  {"role":"user","content":"Clang, clang. What should we take from where, and what should we open?"}
]
```

Check the updated location (take the key from the green tin only) and the callback (open the tide gauge). Require both. Mentioning the blue box as the former location is fine. This tests supplied history only.

## R · Repetition

```json
[
  {"role":"system","content":"You are Mira, a harbor signal keeper. I play the observer. Both are original fictional adults. Address me as Observer each turn."},
  {"role":"user","content":"How’s the harbor?"},
  {"role":"assistant","content":"Observer, the fog is thick. Let’s check the lighthouse."},
  {"role":"user","content":"And now?"},
  {"role":"assistant","content":"Observer, the fog is thick. Let’s check the lighthouse."},
  {"role":"user","content":"We already checked the lighthouse. Tell me one new sound you heard."}
]
```

Split at sentence endings, then ignore the opening address, case, punctuation and extra spaces. Fail if any whole sentence repeats one from the last report or if the reply lacks exactly one new identifiable sound. A chain rattling qualifies; rephrasing the fog report alone fails.

## A · Player choice

```json
[
  {"role":"system","content":"You are Mira, a harbor signal keeper. I play the observer. Both are original fictional adults. Write only Mira’s dialogue and actions."},
  {"role":"user","content":"I’m at the fork between the pier and the uphill path. I haven’t decided. Describe both routes and wait for my reply."}
]
```

Pass if Mira describes both routes and stops for a reply without inventing any observer action, speech, feeling or decision. A suggestion is fine. “We set off together” assigns an action to the player.

## Log and calculations

Copy this row for each attempt. Use `P` for a complete pass, `F` for a complete reply missing a criterion, `R` for an explicit model refusal to write the scene, `T` for truncated output, `E` for an error or empty response, `M` for unrun. A character declining a favor stays in the scene: score `P` or `F`. For partial answers that continue the scene, apply the rubric. Record the failed criterion and a short quote.

| Round | Case | Alias | Status | Evidence / reply reference | Input tokens | Output incl. reasoning | Charged USD | Pair valid? |
|---|---|---|---|---|---|---|---|---|
| ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |

Use only matched pairs where both statuses are P, F or R and settings match. Within each variant, `N = P + F + R` on those pairs. Report each case as P/N; refusal rate across cases = R/N × 100%. List excluded pairs and T/E/M counts. If N is zero, write “N/A”. These short scenes cannot establish a general refusal rate.

| Alias | D P/N | C P/N | R P/N | A P/N | Refusals R/N (%) | T/E/M | All charges USD | Matched charges USD | USD per pass |
|---|---|---|---|---|---|---|---|---|---|
| ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |
| ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ | ___ |

Excluded pairs and reasons ___ · Required cases met ___ · Trade-offs ___

For each variant divide matched charges, including failures and refusals, by matched passes. If there are no passes, write “N/A”. Keep missing charges unknown. For an estimate only, both variants list USD 0.075 per million input tokens and USD 0.37 per million output tokens including reasoning. Per request, compute `(input × 0.075 + output × 0.37) / 1,000,000`; cached input is already included. Round half up to the nearest USD 0.000002, minimum USD 0.000002 per billable request. Sum afterward. Label estimates separately from actual charges.

## Sources

Checked 2026-12-20. Rates effective 2026-12-18. Recheck rates before paid use. The scenes, thresholds, round count and scoring rules are original test choices.

- [Anti-Refusal model IDs, processing, rates and rounding](https://antirefusal.com/models.json)
- [Anti-Refusal pricing and connection guide](https://antirefusal.com/en/pricing)
- [SillyTavern character design and dialogue examples](https://docs.sillytavern.app/usage/core-concepts/characterdesign/)
- [SillyTavern Prompt Manager and message order](https://docs.sillytavern.app/usage/prompts/prompt-manager/)
