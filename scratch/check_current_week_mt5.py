import MetaTrader5 as mt5
import pandas as pd
from datetime import datetime, timezone

if not mt5.initialize():
    print("MT5 init failed")
    exit(1)

symbol = "XAUUSD"
now_utc = datetime.now(timezone.utc)
print(f"System UTC time: {now_utc}")

# Force sync ticks
ticks = mt5.copy_ticks_range(symbol, datetime(2026, 11, 27, 20, 0, tzinfo=timezone.utc), now_utc, mt5.COPY_TICKS_ALL)
tick_info = mt5.symbol_info_tick(symbol)
print(f"Tick info: bid={tick_info.bid if tick_info else 'None'}, ask={tick_info.ask if tick_info else 'None'}")

# Check D1
d1_rates = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_D1, 0, 10)
df_d1 = pd.DataFrame(d1_rates)
df_d1['time_dt'] = pd.to_datetime(df_d1['time'], unit='s')
print("\nLast 5 D1 candles:")
for idx, row in df_d1.tail(5).iterrows():
    print(f"  {row['time_dt']} | Open: {row['open']:.3f} | High: {row['high']:.3f} | Low: {row['low']:.3f} | Close: {row['close']:.3f} | Vol: {row['tick_volume']}")

# Check W1
w1_rates = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_W1, 0, 5)
df_w1 = pd.DataFrame(w1_rates)
df_w1['time_dt'] = pd.to_datetime(df_w1['time'], unit='s')
print("\nLast 3 W1 candles:")
for idx, row in df_w1.tail(3).iterrows():
    print(f"  {row['time_dt']} | Open: {row['open']:.3f} | High: {row['high']:.3f} | Low: {row['low']:.3f} | Close: {row['close']:.3f} | Vol: {row['tick_volume']}")

# Check H4
h4_rates = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_H4, 0, 10)
df_h4 = pd.DataFrame(h4_rates)
df_h4['time_dt'] = pd.to_datetime(df_h4['time'], unit='s')
print("\nLast 6 H4 candles:")
for idx, row in df_h4.tail(6).iterrows():
    print(f"  {row['time_dt']} | Open: {row['open']:.3f} | High: {row['high']:.3f} | Low: {row['low']:.3f} | Close: {row['close']:.3f} | Vol: {row['tick_volume']}")

mt5.shutdown()
