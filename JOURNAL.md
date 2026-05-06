## Repo about strands agents playground 

### 2026-05-06 — Session 1

- Got three providers running: Bedrock (us-east-1, after migrating from eu-central-1 due to use case form), Anthropic direct, Ollama (llama3.1).
- Latency on this trivial query: Ollama 3.4s, Anthropic 12s, Bedrock 20s first call → 11s warm. Want to retest with a longer prompt to see if that flips.
- Hit a chain of setup issues: Bedrock region/profile, max_tokens not defaulted on Anthropic, .env not loaded due to working directory, missing ollama pip package. All informative.
- TODO refresher: decorators (how @tool actually works), the allowed-character whitelist pattern as a defense around eval().