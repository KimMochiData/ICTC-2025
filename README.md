[README.md](https://github.com/user-attachments/files/29207618/README.md)
# ICTC-2025# LLM-Driven Baseball Play-by-Play Semantic Parser

This repository accompanies the paper **"Construction of an LLM-Driven Baseball Play-by-Play Semantic Parser"** (ICTC). It contains the prompts, sample data, and scripts used to turn unstructured Korean/English baseball play-by-play (PBP) narratives into well-formed JSON through prompt engineering alone.

## Overview

Play-by-play data on public KBO websites is published as free-form natural-language text, with no public structured (XML/JSON) feed. Traditional regular-expression scrapers break whenever broadcast wording or rules change year to year, and need to be rewritten per language.

This project replaces those brittle scrapers with a lightweight LLM workflow:

```
natural-language broadcast  →  LLM (prompt only)  →  structured JSON  →  analytics
```

The model extracts batting order, event type, hit direction, base-running actions, and scoring sequences directly from the raw PBP text, with no task-specific training. The same prompt generalizes across annual rule changes and across languages (verified on both KBO Korean and MLB English logs).

### Pipeline

1. **Acquire** — Copy the `<div id="live-inning-details">` block from the MyKBO Stats page via browser DevTools; strip ads/style tags; keep only the raw PBP sentences.
2. **Structure** — Feed the sentences to a GPT model with a fixed prompt (system role + schema/field definitions + few-shot examples). Inputs are split into inning-half units to keep a stable context length and called in streaming mode via the Chat Completion API.
3. **Validate** — Validate each response with `jsonschema`. Lightweight model handles bulk conversion; failures or spec-inconsistent lines are retried with a higher-tier model (two-step strategy).
4. **Use** — The resulting JSON feeds directly into downstream visualization and metric computation.

The target schema follows the Retrosheet "event" format while retaining KBO-specific detail. Required fields: `inning`, `half`, `bat_order`, `batter`, `team`, `result`, `direction`, `dir_code`, `rbi`, `runs_scored`, `notes`.

## Repository structure

```
.
├── ICTC 논문_김의진.pdf        # Final paper (camera-ready)
├── prompts/
│   ├── prompt_PBP.md           # Main prompt: system message, schema, MAP table, few-shot examples
│   └── fewshot_examples.md     # Few-shot table: raw PBP line → expected JSONL output
├── data/
│   ├── KT-vs-Kia-20250618.txt  # Real KBO game PBP (raw input, kept in original form)
│   ├── KT-vs-Kia-20250619.txt  # Real KBO game PBP (raw input)
│   └── direction_mapping.csv   # Hit-direction codes (LF/RF/CF…) → field coordinates & Korean phrasings
├── src/
│   └── test.py                 # Minimal example: load prompt, call the API, print JSON
├── notebooks/
│   └── parse.ipynb             # Batch parser: prompt + raw PBP → JSONL via the Chat Completion API
├── outputs/                    # Generated JSONL lands here (git-ignored)
└── archive/                    # Exploratory by-products, not part of the parser pipeline
```

### `archive/` — exploratory by-products

These files come from related KBO analytics exploration and are **not** part of the PBP parser described in the paper. Kept for reference only:

- `KBO_FAQ_QA_demo.ipynb` — team batting-style clustering, Pythagorean win expectation, next-pitch analysis.
- `kbobattingdata.csv` — KBO season team batting data used by the clustering demo.
- `KBO_RS_RA_2025_0612.csv` — runs scored/allowed, used by the Pythagorean module.
- `2025_야구규칙.pdf` / `2025_야구규칙.txt` — 2025 KBO rulebook, background reference for the "baseball rules expert" system prompt.
- `statcast_2015-04-05_to_2024-10-01.csv` — ~4 GB MLB Statcast pitch-level dump (git-ignored; regenerate with `pybaseball.statcast`).

## Quick start

```bash
pip install --upgrade openai python-dotenv

# Put your key in a .env file: OPENAI_API_KEY=sk-...
python src/test.py
```

`src/test.py` reads the prompt from `prompts/prompt_PBP.md`, sends a sample PBP block, and prints the structured JSON. For batch conversion of a full game, see `notebooks/parse.ipynb`, which reads raw PBP from `data/` and writes JSONL to `outputs/`.

> Note: paths inside `test.py` and `parse.ipynb` are relative to where you run them — adjust the prompt/data paths if needed.

## Citation

Euijin Kim, Minhyeok Choi, Minju Kim, Mucheol Kim, "Construction of an LLM-Driven Baseball Play-by-Play Semantic Parser," ICTC.

This work was supported by the National Research Foundation of Korea (NRF) grant funded by the Korea government (MSIT) (RS-2025-02217071).
