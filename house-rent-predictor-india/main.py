
# House Rent Predictor - Indian cities
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

rng = np.random.default_rng(13)
CITIES = {'Mumbai': 55, 'Delhi': 38, 'Bengaluru': 34, 'Pune': 28, 'Hyderabad': 26, 'Lucknow': 14}
# rate = Rs per sqft approx

def generate(n=800):
    city_idx = rng.integers(0, len(CITIES), n)
    rates = np.array(list(CITIES.values()))[city_idx]
    bhk = rng.integers(1, 5, n)
    area = bhk * rng.uniform(280, 420, n)
    furnished = rng.integers(0, 2, n)
    metro_km = rng.uniform(0.2, 8, n)
    rent = area * rates * (1 + 0.25*furnished) * (1 - 0.02*metro_km) + rng.normal(0, 1500, n)
    X = np.column_stack([city_idx, bhk, area, furnished, metro_km])
    return X, np.maximum(rent, 3000)

def train():
    X, y = generate()
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=13)
    model = RandomForestRegressor(n_estimators=200, random_state=13).fit(Xtr, ytr)
    return model, mean_absolute_error(yte, model.predict(Xte))

def predict_rent(model, city, bhk, area, furnished, metro_km):
    idx = list(CITIES).index(city)
    return float(model.predict([[idx, bhk, area, furnished, metro_km]])[0])

def demo():
    model, mae = train()
    lines = [f'House Rent Predictor India (model MAE Rs {mae:,.0f}):']
    for city, bhk, area in [('Mumbai', 2, 750), ('Delhi', 2, 800), ('Lucknow', 3, 1100), ('Bengaluru', 1, 450)]:
        rent = predict_rent(model, city, bhk, area, 1, 1.0)
        lines.append(f'  {city:10s} {bhk}BHK {area} sqft furnished -> Rs {rent:,.0f}/month')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
