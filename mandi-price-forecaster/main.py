
# Mandi Price Forecaster - trend + seasonality
import numpy as np

rng = np.random.default_rng(29)

def price_history(days=90, base=2200):
    t = np.arange(days)
    trend = 2.5 * t
    season = 180 * np.sin(2 * np.pi * t / 30)
    noise = rng.normal(0, 45, days)
    return base + trend + season + noise

def forecast(prices, horizon=7):
    t = np.arange(len(prices))
    slope, intercept = np.polyfit(t, prices, 1)
    future_t = np.arange(len(prices), len(prices)+horizon)
    season = 180 * np.sin(2 * np.pi * future_t / 30)
    return intercept + slope*future_t + season, slope

def demo():
    prices = price_history()
    future, slope = forecast(prices)
    advice = 'Bhav badh raha hai, kuch din ruk kar becho' if slope > 1 else 'Bhav gir raha hai, jaldi bechna behtar'
    lines = ['Mandi Price Forecaster (gehun, Rs/quintal):',
             f'  Aaj ka bhav: Rs {prices[-1]:,.0f}',
             f'  Trend: {slope:+.1f} Rs/day',
             '  Agle 7 din: ' + ', '.join(f'{p:,.0f}' for p in future),
             f'  Salah: {advice}']
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
