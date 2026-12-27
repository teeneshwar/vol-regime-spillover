
# Cross-Asset Volatility Regime & Spillover Engine

## Overview
Segments daily log returns of S&P 500 E-mini futures (`ES=F`), Gold futures (`GC=F`), and Crude Oil futures (`CL=F`) into **Low**, **Normal**, and **Stress** volatility regimes using 21-day annualized realized volatility on `ES=F`, then inspects cross-asset correlation shifts and lagged spillover.

## Key Findings (2021-02-03 to 2026-12-24, n = 1,482)
- **Regime breakdown:** Normal Vol (502 days), Stress Vol (490 days), Low Vol (490 days).
- **Correlation shift:** `ES–CL` shifted from `-0.103` (Normal Vol) to `0.120` (Stress Vol); `GC–CL` shifted from `-0.046` (Low Vol) to `0.114` (Stress Vol).
- **Lagged spillover check (Stress Vol):** `CL_{t-1}` vs `ES_t` = `-0.014`; `GC_{t-1}` vs `ES_t` = `-0.019` (near-zero predictive signal at daily close-to-close granularity).

## How to Run
```bash
pip install numpy pandas yfinance
python regime_engine.py