// Node.js 24+. Run without flags to preview. Only --send uses account credit.
// https://antirefusal.com/en/docs · checked 2026-12-26
const variants = {
  "deepseek-v4.1-flash-uncensored": "deepseek-v4.1-flash-uncensored",
  "deepseek-v4.1-flash-1214": "deepseek-v4.1-flash-1214",
  "qwen4-35b-uncensored": "qwen4-35b-uncensored",
  "glm-5.3-flash-uncensored": "glm-5.3-flash-uncensored",
  "glm-5.4-uncensored": "glm-5.4-uncensored",
  "kimi-k3.1-pro-uncensored": "kimi-k3.1-pro-uncensored",
  "kimi-k3.1-pro": "kimi-k3.1-pro",
  "abliterated": "deepseek-v4.1-flash-uncensored",
  "original": "deepseek-v4.1-flash-1214"
};
const [variant, action, ...other] = process.argv.slice(2);
if (!Object.hasOwn(variants, variant) || other.length || (action !== undefined && action !== "--send")) {
  console.error(`Usage: node chat-ai-sdk.mjs <${Object.keys(variants).join("|")}> [--send]`);
  process.exitCode = 2;
} else {
  const baseURL = "https://api.antirefusal.com/v1";
  const id = variants[variant];
  console.log(`POST ${baseURL}/chat/completions\nModel: ${id}\nMax output: 128`);
  if (action !== "--send") {
    console.log("Offline preview. Check eligibility and data handling at https://antirefusal.com/en/pricing");
  } else if (!process.env.ANTI_REFUSAL_API_KEY?.trim()) {
    console.error("Set ANTI_REFUSAL_API_KEY in your server environment.");
    process.exitCode = 2;
  } else {
    try {
      const { createOpenAICompatible } = await import("@ai-sdk/openai-compatible");
      const { generateText } = await import("ai");
      const provider = createOpenAICompatible({
        name: "antirefusal",
        apiKey: process.env.ANTI_REFUSAL_API_KEY,
        baseURL,
        fetch: (url, init) => fetch(url, { ...init, redirect: "error" }),
      });
      const result = await generateText({
        model: provider.chatModel(id),
        prompt: "Reply with OK.",
        maxOutputTokens: 128,
        maxRetries: 0,
        abortSignal: AbortSignal.timeout(60000),
      });
      console.log(result.text);
      console.log("Input:", result.usage.inputTokens, "Output:", result.usage.outputTokens);
    } catch (error) {
      const status = error?.statusCode;
      const hints = {
        401: "Check your credentials.",
        402: "Check your available balance.",
        403: "Check account restrictions.",
        429: "Check pending requests and usage limits.",
        503: "Check service availability.",
      };
      if (error?.code === "ERR_MODULE_NOT_FOUND") console.error("Install ai and @ai-sdk/openai-compatible.");
      else console.error(Number.isInteger(status) ? `HTTP ${status}` : "Request failed.",
        hints[status] ?? "Check your connection and account history.", "Do not retry automatically.");
      process.exitCode = 1;
    }
  }
}
