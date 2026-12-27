# AGENTS.md
# Financial Stock Analysis Application

## 1. Project Overview

A Python-based financial stock analysis application designed to collect, store, clean, validate, and analyze historical stock market data.

The application currently supports index and individual stock analysis using Yahoo Finance data.

**Primary Objective:** Build a modular, maintainable financial analysis application while following software engineering best practices.

## 2. Technology Stack

- Python
- Pandas
- NumPy
- yfinance (Yahoo Finance API)
- CSV (local data storage)
- SQLite (planned database integration)
- Object-Oriented Programming
- PyCharm

## 3. Project Structure

```text
financial-stock-analysis-python/
│
├── config/
│   ├── segment.py
│   └── symbol.py
│
├── data/
│   └── Historical CSV files
│
├── models/
│
├── src/
│   ├── analysis/
│   │   ├── filtering.py
│   │   ├── index_analysis.py
│   │   └── stock_analysis.py
│   │
│   ├── data_source/
│   │   └── YahooFinance.py
│   │
│   ├── engine/
│   │   └── application.py
│   │
│   └── save_data/
│       └── savedata.py
│
├── main.py
├── README.md
├── AGENTS.md
├── LICENSE
└── .gitignore
```

## 4. Module Responsibilities

| Module | Responsibility |
|---|---|
| `config/segment.py` | Defines INDEX and STOCK segments. |
| `config/symbol.py` | Manages instrument symbols, selected segments, and historical data start date. |
| `data_source/YahooFinance.py` | Fetches historical market data through Yahoo Finance. |
| `analysis/filtering.py` | Cleans market data, removes unwanted columns, handles missing values, and validates OHLC records. |
| `analysis/index_analysis.py` | Calculates index returns, cumulative performance, annualized return, volatility, Sharpe ratio, drawdown, and monthly/yearly performance. |
| `analysis/stock_analysis.py` | Handles stock-specific financial analysis. |
| `engine/application.py` | Coordinates data fetching, storage, cleaning, validation, and analysis execution. |
| `save_data/savedata.py` | Handles local CSV data persistence. |
| `models/` | Reserved for future data models. |
| `main.py` | Application entry point. |

## 5. Application Workflow

```text
main.py
   |
   v
ProjectEngine
   |
   v
Configuration
   |
   v
Yahoo Finance Data Source
   |
   v
Historical Data
   |
   v
SaveData (CSV)
   |
   v
FilteringData
   |
   v
Cleaning & Validation
   |
   v
Segment Selection
   |
   +------ INDEX ------> IndexAnalysis
   |
   +------ STOCK ------> StockAnalysis
   |
   v
Analysis Results
```

## 6. Development Guidelines

All AI assistants working on this project must follow these guidelines:

1. Inspect existing code before making modifications.
2. Understand the existing architecture and module dependencies.
3. Maintain separation of responsibilities.
4. Follow OOP and modular programming principles where appropriate.
5. Write clean, readable, reusable Python code.
6. Follow PEP 8 conventions.
7. Avoid unnecessary dependencies and overengineering.
8. Preserve existing functionality.
9. Handle exceptions and invalid data appropriately.
10. Never hardcode API credentials or sensitive information.

## 7. AI Collaboration Rules

- Understand the existing implementation before suggesting changes.
- Explain proposed improvements before major modifications.
- Identify affected files before changing architecture.
- Do not rewrite existing modules unnecessarily.
- Do not assume planned functionality is already implemented.
- Provide beginner-friendly explanations when introducing new concepts.
- Test modifications before declaring them complete.
- Never claim functionality has been tested without executing it.

## 8. Development Roadmap

Potential future improvements:

- Improved data cleaning and validation.
- Better exception handling and logging.
- SQLite database integration.
- Improved stock and index analysis.
- Additional financial performance metrics.
- Data visualization and reporting.
- Unit testing and application optimization.

Implement improvements incrementally with developer approval.

## 9. Core Development Principle

**Understand → Plan → Implement → Test → Document**

The objective is to build a reliable, modular, and maintainable financial stock analysis application while maintaining practical software engineering standards.