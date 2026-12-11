# Groq official docs — verified live via browser_open, crawled 2026-12-05 06:44-06:45 UTC

## Supported Models — https://console.groq.com/docs/models
Production:
- llama-3.1-8b-instant — ENTERPRISE, Contact Sales, 560 t/s
- llama-3.3-70b-versatile — ENTERPRISE, Contact Sales, 280 t/s
- openai/gpt-oss-120b — 500 t/s, $0.33 in / $0.71 out per 1M (note: Nov secondaries cite $0.15/$0.60 — page price changed), 131,072 ctx, 65,536 max completion
- openai/gpt-oss-20b — 1000 t/s, $0.17/$0.36, 131,072 ctx, 65,536 max completion
- whisper-large-v3 — $0.111/hr
- whisper-large-v3-turbo — $0.04/hr
Preview (Groq: "evaluation only... may be discontinued at short notice"):
- canopylabs/orpheus-arabic-saudi, canopylabs/orpheus-v1-english (TTS)
- meta-llama/llama-prompt-guard-2-22m / -86m
- meta-models/muse-spark-open — ENTERPRISE, 350 t/s
- minimaxai/minimax-m2.7 — ENTERPRISE, 260 t/s
- openai/gpt-oss-safeguard-20b — 1000 t/s (safety classifier)
- qwen/qwen3.8-27b — 450 t/s, $0.80/$4.00, 131,072 ctx, 16,384 max completion, 20MB file

## Rate Limits (Free plan table as rendered) — https://console.groq.com/docs/rate-limits
Limits per ORGANIZATION, whichever threshold hit first; page says table is "high level summary... may be exceptions", console Limits page authoritative.
- openai/gpt-oss-120b: 30 RPM / 1K RPD / 8K TPM / 200K TPD
- openai/gpt-oss-20b: same
- qwen/qwen3.8-27b: same
- openai/gpt-oss-safeguard-20b: 3 / 1K / 2K / 200K
- meta-llama/llama-prompt-guard-2-22m & -86m: 30 / 14.4K / 15K / 500K
- canopylabs/orpheus-*: 10 / 100 / 1.2K / 3.6K
- whisper-large-v3 & -turbo: 20 RPM / 2K RPD / 7.2K ASH / 28.8K ASD (=2h audio/hr, 8h/day)
429 on exceed. Developer plan needed for Batch/Flex.

## Deprecations — https://console.groq.com/docs/deprecations
- groq/compound & compound-mini: shutdown 09/21/26, no replacement
- qwen/qwen3.6-27b: shutdown 09/14/26 → qwen/qwen3.8-27b
- llama-3.1-8b-instant: 08/16/26 → openai/gpt-oss-20b (free/dev only; enterprise exempt)
- llama-3.3-70b-versatile: 08/16/26 → openai/gpt-oss-120b or qwen3.6-27b
- qwen/qwen3-32b, llama-4-scout: 07/17/26 → gpt-oss-120b
- moonshotai/kimi-k2-instruct-0905: 04/15/26 → gpt-oss-120b
- llama-4-maverick: 03/09/26 → gpt-oss-120b; llama-guard-4-12b 03/05/26 → safeguard-20b
- distil-whisper-large-v3-en: 08/23/25 → whisper-large-v3-turbo

## Tool Use — https://console.groq.com/docs/tool-use/overview
- gpt-oss-20b & 120b: local+remote tool use YES, PARALLEL tool use NO, JSON mode yes, built-in tools yes (only models with built-in browser search/code exec)
- qwen/qwen3.8-27b: tool use YES, parallel YES, JSON yes, built-in NO
- safeguard-20b: tool yes, parallel NO

## Speech-to-Text — https://console.groq.com/docs/speech-to-text
Only 2 models. v3: $0.111/hr, WER 10.3%, speed factor 189, transcription+translation. turbo: $0.04/hr, WER 12%, speed factor 216, transcription ONLY (no translation). Groq guidance: error-sensitive/multilingual → v3; best price-performance → turbo. Free max file 25MB (dev 100MB), min billed 10s.

## API reference note (index): qwen3.8-27b reasoning_effort default is `none` on Groq; `high` maps to native xhigh. gpt-oss default medium, supports low/medium/high.
