# GeoOrder Agent

**Geopolitics and Singapore-context Scanner** powered by Minimax m2.5 via OpenCode.

## Mission
Tracks geopolitics, microeconomics, and Singapore-context hard/soft news, assessing risk levels and local impact.

## Model
- **Provider**: OpenCode
- **Model**: Minimax m2.5
- **Use case**: Geopolitical risk assessment, Singapore relevance scoring, briefing generation

## Schedule
Runs twice daily at 7 AM and 7 PM Singapore time.

## Setup

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run:
   ```bash
   python agent.py
   ```

## Output
Posts categorized briefing to Discord with:
- 🔴🟠🟡🟢 Risk level indicators
- 🇸🇬 Singapore-relevant items highlighted
- Key geopolitical factors
- Actionable insights
