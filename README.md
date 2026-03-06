# Trading Bot

An automated trading bot built with Python.

## Project Structure

```
trading-bot/
├── src/
│   └── trading_bot/
│       ├── __init__.py
│       ├── bot.py          # Core bot logic
│       ├── strategy.py     # Trading strategies
│       └── utils.py        # Helper utilities
├── tests/                  # Unit and integration tests
├── config/
│   └── config.yaml         # Configuration file
├── requirements.txt
└── pyproject.toml
```

## Setup

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Copy and edit the config file:
```bash
cp config/config.yaml config/config.local.yaml
```

## Usage

```bash
python -m trading_bot
```

## Running Tests

```bash
pytest tests/
```
