
# Plant Watering Scheduler - soil moisture model
PLANTS = {
    'tamatar': {'need': 0.75, 'evap': 14},
    'mirchi': {'need': 0.65, 'evap': 11},
    'tulsi': {'need': 0.60, 'evap': 9},
    'gulab': {'need': 0.70, 'evap': 12},
    'aloe_vera': {'need': 0.35, 'evap': 5},
}

def schedule(plant, moisture=80, temps=None):
    temps = temps or [34, 35, 33, 36, 37, 35, 34]
    info = PLANTS[plant]
    plan, m = [], moisture
    for day, temp in enumerate(temps, 1):
        loss = info['evap'] * (temp / 30)
        m -= loss
        water = m < info['need'] * 100
        if water:
            m = 95
        plan.append((day, round(m), water))
    return plan

def demo():
    lines = ['Plant Watering Scheduler (7 din):']
    for plant in PLANTS:
        plan = schedule(plant)
        water_days = [d for d, _, w in plan if w]
        lines.append(f'  {plant:10s}: paani wale din {water_days} (kul {len(water_days)} baar)')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
