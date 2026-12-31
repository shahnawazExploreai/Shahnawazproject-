
# Electricity Bill Predictor - appliance usage + slab rates
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

rng = np.random.default_rng(9)
# Watt: AC 1500, fridge 150, fan 75, TV 100, washing machine 500, lights 200
WATTS = np.array([1500, 150, 75, 100, 500, 200])

def units_from_hours(hours):
    return float((np.array(hours) * WATTS).sum() * 30 / 1000)

def slab_bill(units):
    slabs = [(100, 3.0), (200, 4.5), (300, 6.0), (float('inf'), 7.5)]
    bill, prev = 50.0, 0  # fixed charge Rs 50
    for limit, rate in slabs:
        take = min(units, limit) - prev
        if take <= 0: break
        bill += take * rate
        prev = limit
    return round(bill, 2)

def train():
    hours = np.column_stack([
        rng.uniform(0, 12, 500), rng.uniform(20, 24, 500), rng.uniform(4, 20, 500),
        rng.uniform(1, 8, 500), rng.uniform(0, 2, 500), rng.uniform(3, 10, 500)])
    bills = np.array([slab_bill(units_from_hours(h)) for h in hours]) + rng.normal(0, 30, 500)
    Xtr, Xte, ytr, yte = train_test_split(hours, bills, test_size=0.2, random_state=9)
    model = RandomForestRegressor(n_estimators=150, random_state=9).fit(Xtr, ytr)
    return model, mean_absolute_error(yte, model.predict(Xte))

def demo():
    model, mae = train()
    my_home = [6, 24, 12, 4, 1, 6]  # AC, fridge, fan, TV, WM, lights hours/day
    units = units_from_hours(my_home)
    lines = ['Electricity Bill Predictor:',
             f'  Model MAE: Rs {mae:.0f}',
             f'  Aapke ghar ke units: {units:.0f} units/month',
             f'  Slab hisaab se bill: Rs {slab_bill(units):,.0f}',
             f'  ML model prediction: Rs {float(model.predict([my_home])[0]):,.0f}']
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
