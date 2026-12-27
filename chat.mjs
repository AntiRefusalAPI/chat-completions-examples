// One request charged to account credit using Node's built-in fetch. No automatic retries.
const key = process.env.ANTI_REFUSAL_API_KEY;
if (!key) {
  console.error("Set ANTI_REFUSAL_API_KEY first.");
  process.exit(1);
}
try {
  const response = await fetch("https://api.antirefusal.com/v1/chat/completions", {
    method: "POST",
    redirect: "error",
    signal: AbortSignal.timeout(60000),
    headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
    body: JSON.stringify({
      model: "deepseek-v4.1-flash-uncensored",
      messages: [{ role: "user", content: "Reply with OK." }],
      max_tokens: 64,
      stream: false,
    }),
  });
  const data = await response.json();
  if (!response.ok) {
    console.error("HTTP", response.status, data.error?.code, "required_usd:", data.error?.required_usd);
    process.exitCode = 1;
  } else {
    console.log(data.choices[0].message.content);
    console.log(data.usage);
  }
} catch {
  console.error("No valid reply. Check recent usage before retrying.");
  process.exitCode = 1;
}
