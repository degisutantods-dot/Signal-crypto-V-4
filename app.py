import time
import requests
import numpy as np
import pandas as pd
import streamlit as st
@st.cache_data(ttl=45)
def candles(pair, interval, limit=220):
    # isi fungsi candlesst.cache_data(ttl=45)
    r = requests.get(
        f"{BASE}/spot/candlesticks",
        params={
            "currency_pair": pair,
            "interval": interval,
            "limit": limit
        },
        timeout=TIMEOUT,
    )
    r.raise_for_status()
    raw = r.json()

    if not raw:
        raise ValueError("Data candle kosong")

    rows = []

    for item in raw:
        if len(item) < 6:
            continue

        rows.append({
            "ts": item[0],
            "volume": item[1],
            "close": item[2],
            "high": item[3],
            "low": item[4],
            "open": item[5],
            "base_volume": item[6] if len(item) > 6 else np.nan,
            "is_closed": item[7] if len(item) > 7 else None
        })

    df = pd.DataFrame(rows)

    for c in ["volume", "close", "high", "low", "open"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")

    df["ts"] = pd.to_datetime(
        pd.to_numeric(df["ts"]),
        unit="s",
        utc=True
    )

    df = (
        df.sort_values("ts")
        .dropna(subset=["close", "high", "low", "open"])
        .reset_index(drop=True)
    )

    if len(df) < 200:
        raise ValueError(
            f"Data candle tidak cukup: {len(df)}"
        )

    return df
