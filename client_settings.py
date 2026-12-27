"""Preview Anti-Refusal agent settings or export one file to a new folder.

Python 3.10+. No network calls, credentials or reads of existing settings.
Source: https://antirefusal.com/models.json (checked 2026-12-26).
--model takes all (default), both (the two DeepSeek models) or one choice.
Usage: python client_settings.py pi --model original --out ./new-folder
"""
import argparse
import json
from pathlib import Path

BASE = "https://api.antirefusal.com/v1"
KEY = "ANTI_REFUSAL_API_KEY"
FILES = {"opencode": "opencode.json", "pi": "models.json", "hermes": "config.yaml",
         "openclaw": "openclaw.json", "oh-my-pi": "models.yml"}
MODELS = {'deepseek-v4.1-flash-uncensored': {'id': 'deepseek-v4.1-flash-uncensored',
                                    'name': 'DeepSeek V4.1 Flash 1214 Abliterated',
                                    'input': ['text'],
                                    'reasoning': True,
                                    'cost': {'input': 0.075,
                                             'output': 0.15,
                                             'cacheRead': 0.075,
                                             'cacheWrite': 0.075},
                                    'contextWindow': 1048576,
                                    'maxTokens': 131072,
                                    'compat': {'supportsStore': False,
                                               'supportsDeveloperRole': False,
                                               'supportsUsageInStreaming': True,
                                               'maxTokensField': 'max_tokens'}},
 'deepseek-v4.1-flash-1214': {'id': 'deepseek-v4.1-flash-1214',
                              'name': 'DeepSeek V4.1 Flash 1214',
                              'input': ['text'],
                              'reasoning': True,
                              'cost': {'input': 0.075,
                                       'output': 0.37,
                                       'cacheRead': 0.075,
                                       'cacheWrite': 0.075},
                              'contextWindow': 1048576,
                              'maxTokens': 131072,
                              'compat': {'supportsStore': False,
                                         'supportsDeveloperRole': False,
                                         'supportsUsageInStreaming': True,
                                         'maxTokensField': 'max_tokens'}},
 'qwen4-35b-uncensored': {'id': 'qwen4-35b-uncensored',
                          'name': 'Qwen4 35B Uncensored',
                          'input': ['text'],
                          'reasoning': True,
                          'cost': {'input': 0.085, 'output': 0.27, 'cacheRead': 0.085, 'cacheWrite': 0.085},
                          'contextWindow': 1048576,
                          'maxTokens': 131072,
                          'compat': {'supportsStore': False,
                                     'supportsDeveloperRole': False,
                                     'supportsUsageInStreaming': True,
                                     'maxTokensField': 'max_tokens'}},
 'glm-5.3-flash-uncensored': {'id': 'glm-5.3-flash-uncensored',
                              'name': 'GLM 5.3 Flash Uncensored',
                              'input': ['text'],
                              'reasoning': True,
                              'cost': {'input': 0.2, 'output': 0.83, 'cacheRead': 0.2, 'cacheWrite': 0.2},
                              'contextWindow': 1048576,
                              'maxTokens': 131072,
                              'compat': {'supportsStore': False,
                                         'supportsDeveloperRole': False,
                                         'supportsUsageInStreaming': True,
                                         'maxTokensField': 'max_tokens'}},
 'glm-5.4-uncensored': {'id': 'glm-5.4-uncensored',
                        'name': 'GLM 5.4 Uncensored',
                        'input': ['text'],
                        'reasoning': True,
                        'cost': {'input': 2.0, 'output': 3.66, 'cacheRead': 2.0, 'cacheWrite': 2.0},
                        'contextWindow': 1048576,
                        'maxTokens': 131072,
                        'compat': {'supportsStore': False,
                                   'supportsDeveloperRole': False,
                                   'supportsUsageInStreaming': True,
                                   'maxTokensField': 'max_tokens'}},
 'kimi-k3.1-pro-uncensored': {'id': 'kimi-k3.1-pro-uncensored',
                              'name': 'Kimi K3.1 Pro Uncensored',
                              'input': ['text'],
                              'reasoning': True,
                              'cost': {'input': 2.32, 'output': 4.65, 'cacheRead': 2.32, 'cacheWrite': 2.32},
                              'contextWindow': 655360,
                              'maxTokens': 131072,
                              'compat': {'supportsStore': False,
                                         'supportsDeveloperRole': False,
                                         'supportsUsageInStreaming': True,
                                         'maxTokensField': 'max_tokens'}},
 'kimi-k3.1-pro': {'id': 'kimi-k3.1-pro',
                   'name': 'Kimi K3.1 Pro',
                   'input': ['text'],
                   'reasoning': True,
                   'cost': {'input': 2.32, 'output': 4.65, 'cacheRead': 2.32, 'cacheWrite': 2.32},
                   'contextWindow': 1048576,
                   'maxTokens': 131072,
                   'compat': {'supportsStore': False,
                              'supportsDeveloperRole': False,
                              'supportsUsageInStreaming': True,
                              'maxTokensField': 'max_tokens'}}}
ALIASES = {'abliterated': 'deepseek-v4.1-flash-uncensored', 'original': 'deepseek-v4.1-flash-1214'}


def settings(client, variant):
    if variant == "all":
        rows = list(MODELS.values())
    elif variant == "both":
        rows = [MODELS[ALIASES[name]] for name in ("abliterated", "original")]
    else:
        rows = [MODELS[ALIASES.get(variant, variant)]]
    if client == "hermes":
        return ("providers:\n  antirefusal:\n"
                f"    api: {BASE}\n    key_env: {KEY}\n"
                "    api_mode: chat_completions\n    discover_models: false\n    models:\n"
                + "".join(f"      - {row['id']}\n" for row in rows))
    if client == "opencode":
        models = {m["id"]: {"name": m["name"], "limit": {"context": m["contextWindow"], "output": m["maxTokens"]}}
                  for m in rows}
        provider = {"name": "Anti-Refusal", "env": [KEY], "package": "@opencode/ai/providers/openai-compatible",
                    "settings": {"baseURL": BASE}, "models": models}
        doc = {"$schema": "https://opencode.ai/config.json", "providers": {"antirefusal": provider}}
    else:
        ref = {"pi": "$" + KEY, "openclaw": {"source": "env", "provider": "default", "id": KEY},
               "oh-my-pi": KEY}[client]
        provider = {"baseUrl": BASE, "api": "openai-completions", "apiKey": ref, "models": rows}
        doc = {"providers": {"antirefusal": provider}}
        if client == "openclaw":
            doc = {"models": doc}
    # JSON is also a YAML representation for oh-my-pi.
    return json.dumps(doc, indent=2, ensure_ascii=False, allow_nan=False) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("client", choices=FILES)
    parser.add_argument("--model", choices=["all", "both", *ALIASES, *MODELS], default="all")
    parser.add_argument("--out", type=Path, help="new directory only; omit to preview on stdout")
    args = parser.parse_args()
    text = settings(args.client, args.model)
    if args.out is None:
        print(text, end="")
        return
    # Exclusive directory and file creation, including for dangling symlinks.
    try:
        args.out.mkdir(mode=0o700, parents=False, exist_ok=False)
        path = args.out / FILES[args.client]
        with path.open("x", encoding="utf8", newline="\n") as file:
            file.write(text)
    except FileExistsError:
        parser.error("Destination exists. Choose a new folder; existing files are never replaced.")
    except OSError:
        parser.error("Cannot export here. Use a new folder under a writable directory.")
    print("Created", path)


if __name__ == "__main__":
    main()
