# Mapping Global Health Research Equity

An open, reproducible Python framework for measuring global health research funding allocation and metadata completeness using OpenAlex.

## Project Overview
This repository houses the data pipeline and analytical tools for evaluating how global health research funding is distributed across countries, institutions, and disease burdens, alongside systematic metadata quality audits for OpenAlex.

## Repository Structure
- `src/`: Modular Python scripts for OpenAlex API ingestion, currency normalization (World Bank CPI/PPP), and equity metrics.
- `data/`: Local directories for raw API extracts and processed datasets (ignored by Git to keep the repository lightweight).
- `notebooks/`: Exploratory analysis and validation notebooks.

## Quickstart
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Fetch sample health-related grants from OpenAlex:
   ```bash
   python src/01_fetch_grants.py
   ```

## License
Released under the MIT License.

