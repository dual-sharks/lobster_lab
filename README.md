# Lobby Lab 🦞🧪

Hybrid Scala + Python playground for analyzing my options trading, running backtests, and querying everything via an LLM.

## Architecture

- **Scala Core (`scala-core/`)**
  - Main HTTP API for Lobby Lab
  - Owns:
    - Trade domain model
    - Basic analytics (P&L, win rate, by ticker/opt type, equity curve, buckets)
    - Orchestration and composition of responses
  - Calls the Python quant engine for advanced metrics and backtests

- **Python Quant Engine (`python-quant-engine/`)**
  - Tiny FastAPI service
  - Owns:
    - `quantstats` metrics
    - `ffn` metrics
    - `vectorbt` backtests (later)
  - Exposes simple JSON endpoints for Scala to call

## High-Level Flow

1. Scala loads trades (CSV → in-memory, later DB).
2. Scala computes:
   - Basic stats
   - Equity curve
3. Scala sends the equity curve to Python:
   - `/quant/metrics` → quantstats + ffn
4. Scala merges its own stats + Python metrics into one JSON response.
5. Later: Scala will also request backtests from Python (vectorbt-based).

## Directories

- `python-quant-engine/`: FastAPI app with quant endpoints
- `scala-core/`: Scala HTTP service (http4s/Play/other) exposing Lobby Lab API

More docs will live inside each subdir.
