
import numpy as np
import pandas as pd
import yfinance as yf

TICKERS = {
    "ES": "ES=F",  # S&P 500 E-mini futures
    "GC": "GC=F",  # Gold futures
    "CL": "CL=F",  # Crude oil futures
}


def load_log_returns(start: str = "2021-01-01") -> pd.DataFrame:
    raw = yf.download(
        list(TICKERS.values()),
        start=start,
        auto_adjust=True,
        progress=False,
    )
    close = raw["Close"].rename(columns={v: k for k, v in TICKERS.items()})
    return np.log(close / close.shift(1)).dropna(how="all")


def main() -> None:
    rets = load_log_returns()
    es_vol = rets["ES"].rolling(21).std() * np.sqrt(252)

    q33, q67 = es_vol.quantile([0.33, 0.67])
    regime = pd.Series(index=es_vol.index, dtype="object")
    regime[es_vol <= q33] = "Low_Vol"
    regime[(es_vol > q33) & (es_vol <= q67)] = "Normal_Vol"
    regime[es_vol > q67] = "Stress_Vol"

    df = rets.copy()
    df["ES_Vol_21d"] = es_vol
    df["Regime"] = regime
    df = df.dropna()

    print(f"Window: {df.index.min().date()} to {df.index.max().date()} (n={len(df)})")
    print("\nRegime counts:")
    print(df["Regime"].value_counts())

    print("\nMean daily log return (%):")
    print((df[["ES", "GC", "CL"]].groupby(df["Regime"]).mean() * 100).round(4))

    for name in ["Low_Vol", "Normal_Vol", "Stress_Vol"]:
        sub = df[df["Regime"] == name][["ES", "GC", "CL"]]
        print(f"\nCorrelation matrix — {name}:")
        print(sub.corr().round(3))

    stress = df[df["Regime"] == "Stress_Vol"]
    lag_corr = pd.DataFrame(
        {
            "CL_t-1_vs_ES_t": [stress["CL"].shift(1).corr(stress["ES"])],
            "GC_t-1_vs_ES_t": [stress["GC"].shift(1).corr(stress["ES"])],
        },
        index=["Stress_Vol"],
    )
    print("\nLagged spillover check:")
    print(lag_corr.round(3))


if __name__ == "__main__":
    main()