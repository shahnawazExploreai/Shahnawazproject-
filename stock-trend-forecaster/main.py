
# Stock Trend Forecaster - SMA + linear regression (demo data)
import numpy as np
from sklearn.linear_model import LinearRegression

rng = np.random.default_rng(5)

def generate_prices(days=120, start=1450.0):
    trend = np.linspace(0, 180, days)
    noise = np.cumsum(rng.normal(0, 9, days))
    season = 25 * np.sin(np.linspace(0, 6, days))
    return start + trend + noise + season

def forecast(prices, horizon=7):
    x = np.arange(len(prices)).reshape(-1, 1)
    model = LinearRegression().fit(x, prices)
    future_x = np.arange(len(prices), len(prices)+horizon).reshape(-1, 1)
    return model.predict(future_x), float(model.coef_[0])

def signal(prices):
    sma_short = prices[-10:].mean()
    sma_long = prices[-30:].mean()
    return 'UPTREND (kharidne ka signal)' if sma_short > sma_long else 'DOWNTREND (savdhani)'

def demo():
    prices = generate_prices()
    future, slope = forecast(prices)
    lines = ['Stock Trend Forecaster (demo data, asli salah nahi):',
             f'  Aaj ka price: Rs {prices[-1]:,.0f}',
             f'  Trend slope: {slope:+.2f} Rs/day',
             f'  Signal: {signal(prices)}',
             '  Agle 7 din ka forecast: ' + ', '.join(f'{p:,.0f}' for p in future)]
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
