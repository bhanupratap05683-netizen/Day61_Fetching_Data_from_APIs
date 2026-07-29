# Financial API Integration Module

## Overview
This repository contains the backend scripts for fetching, parsing, and formatting live financial market data via RESTful APIs. It serves as the data-ingestion layer for downstream quantitative analysis and portfolio tracking applications.

## Technologies Used
* **Language:** Python 3.x
* **Libraries:** `requests`, `pandas`
* **Data Source:** Alpha Vantage API (Daily Time Series Endpoint)

## Features
* **Secure Authentication:** Utilizes API keys for secure endpoint access.
* **JSON Parsing:** Converts raw nested JSON responses into flat, structured dictionaries.
* **DataFrame Transformation:** Automatically casts string-based API market data (Open, High, Low, Close, Volume) into optimized floating-point pandas DataFrames with datetime indexing.

## Usage
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Insert your API key into the `config.py` file.
4. Run `api_fetcher.py` to ingest the latest market data for specified tickers.

## Files   
- Day61_Fetching_Data_From_APIs.py
