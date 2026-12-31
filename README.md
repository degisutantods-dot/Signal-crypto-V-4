# Signal Crypto AI V5.1

Aplikasi scanner spot Gate.io untuk seluruh pair USDT yang lolos filter.

## Fitur
- Timeframe utama 4H, konfirmasi 1H dan 15M
- EMA 9/21/200, RSI, MACD, ADX, DI, ATR dan volume
- Deteksi pola candle sederhana
- Kategori bullish-overbought, bearish-oversold, pullback/rebound dan trend
- Ranking sinyal, BUY/SELL/WAIT, estimasi entry, SL, TP1, TP2 berbasis ATR
- Ekspor hasil ke CSV

## Menjalankan lokal
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy Streamlit Community Cloud
1. Buat repository GitHub baru, misalnya `signal-crypto-v4`.
2. Upload `app.py` dan `requirements.txt`.
3. Di Streamlit Community Cloud pilih repository tersebut dan file utama `app.py`.

Aplikasi menggunakan endpoint publik Gate.io dan tidak membutuhkan API key.

## Catatan
Versi ini adalah aplikasi utama V4 yang berdiri sendiri. Jangan menimpa repository V2/V3.1 atau V3.2. Filter token stablecoin/tokenisasi bersifat konservatif dan bisa disesuaikan. Sinyal adalah hasil indikator, bukan jaminan profit.
