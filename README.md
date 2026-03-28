# Claude Investment Skills

A collection of Claude Code skills for A-share investment research using Chan Theory (缠论) + Alpha派.

## Skills Overview

### 缠论分析 (Chan Theory)
| Skill | Description |
|-------|-------------|
| `chanlun-analyze` | Single stock multi-timeframe chan analysis (月/周/日) |
| `chanlun-review` | Daily market review — 4 indices + clue pool + full market scan |
| `chanlun-monthly` | Weekly scan for monthly-timeframe opportunities |
| `chanlun-quarterly` | Monthly scan for quarterly-timeframe opportunities |
| `chanlun-scan` | Scan watchlist or full market for buy signals |

### 线索池管理 (Clue Pool)
| Skill | Description |
|-------|-------------|
| `clue-pool` | Add/update/remove stocks, priority ranking, status management |
| `pre-close-check` | 14:50 pre-close: stop-loss alert + sell signal + entry condition check |

### 基本面研究 (Fundamental Research)
| Skill | Description |
|-------|-------------|
| `alphapai-research` | Alpha派 API: QA / data retrieval / research agents (调研大纲/业绩点评/Challenge等) |
| `catalyst-check` | Quick 14-day catalyst scan: announcements, research reports, events |
| `financial-snapshot` | 3-year financial health check (revenue/profit/ROE/leverage) |

### 决策管理 (Decision Management)
| Skill | Description |
|-------|-------------|
| `decision-log` | Fill and save investment decision log (买入逻辑/证伪条件/止损位) |
| `decision-review` | Monthly decision review — verify/falsify past buy logic, win rate stats |

### 周期总结 (Periodic Summary)
| Skill | Description |
|-------|-------------|
| `weekly-close` | Friday weekly summary: market performance + clue pool changes + next week plan |
| `roadshow-notes` | Transcribe roadshow recordings → structured research notes (see [roadshow-notes](https://github.com/WupfAGI/roadshow-notes)) |

## Installation

1. Clone this repo into your Claude skills directory:
```bash
git clone https://github.com/WupfAGI/claude-investment-skills ~/.claude/skills-investment
```

2. Or copy individual skill folders into `~/.claude/skills/`

3. For `alphapai-research`, copy `config.example.json` to `config.json` and fill in your API key:
```bash
cp alphapai-research/config.example.json alphapai-research/config.json
# Edit config.json with your api_key
```

## Dependencies

- **米筐 (RQData)**: A-share market data (`rqdatac`)
- **czsc**: Chan Theory algorithm library
- **Alpha派 API**: Investment research platform (requires API key)
- **Whisper**: Audio transcription for `roadshow-notes` (requires `openai-whisper`)
- **yfinance**: Fallback for HK/US stock financial data

## Telegram Integration

These skills support Telegram remote triggering via a gateway:

| Message | Action |
|---------|--------|
| `分析 {股票名}` | Single stock chan analysis |
| `复盘` | Trigger daily review |
| `月扫` | Monthly-timeframe scan |
| `催化 {股票名}` | Catalyst check |
| `财务 {股票名}` | Financial snapshot |
| `周总结` | Weekly summary |
| `线索池` | View clue pool status |
| `入场 {股票名} {价格}` | Mark as entered position |
| `出场 {股票名}` | Mark as exited position |

## Architecture

Based on the **Hub-and-Spoke** pattern: a central Gateway routes Telegram messages via regex rules to the appropriate skill, avoiding LLM-based semantic routing for reliability.

Key design patterns:
- **ContextEngine Preamble**: Dynamic context check before loading skill modules
- **Memory Flush**: Auto-persist investment insights before context compaction
- **Heartbeat Push**: Auto-push scan results to Telegram after completion
- **Parallel Scan**: ProcessPoolExecutor (4 workers) for full-market scan (~5000 stocks)

## Disclaimer

本工具集仅供投研参考，不构成投资建议。投资有风险，入市需谨慎。
