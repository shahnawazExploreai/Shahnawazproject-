
# AQI Predictor - CPCB formula based
# Breakpoints: (concentration_low, concentration_high, index_low, index_high)
BREAKPOINTS = {
    'pm25': [(0,30,0,50),(31,60,51,100),(61,90,101,200),(91,120,201,300),(121,250,301,400),(251,500,401,500)],
    'pm10': [(0,50,0,50),(51,100,51,100),(101,250,101,200),(251,350,201,300),(351,430,301,400),(431,600,401,500)],
    'no2':  [(0,40,0,50),(41,80,51,100),(81,180,101,200),(181,280,201,300),(281,400,301,400),(401,800,401,500)],
    'so2':  [(0,40,0,50),(41,80,51,100),(81,380,101,200),(381,800,201,300),(801,1600,301,400),(1601,2620,401,500)],
}
CATEGORIES = [(50,'Good','Hawa saaf hai, bahar ghumo'),(100,'Satisfactory','Theek hai'),
              (200,'Moderate','Sensitive log savdhaan rahein'),(300,'Poor','Mask pehno'),
              (400,'Very Poor','Bahar kam niklo'),(500,'Severe','Ghar par raho, purifier chalao')]

def sub_index(pollutant, conc):
    for clo, chi, ilo, ihi in BREAKPOINTS[pollutant]:
        if clo <= conc <= chi:
            return round(ilo + (ihi-ilo) * (conc-clo) / max(chi-clo, 1))
    return 500

def calculate_aqi(readings):
    subs = {p: sub_index(p, c) for p, c in readings.items()}
    aqi = max(subs.values())
    worst = max(subs, key=subs.get)
    for limit, name, advice in CATEGORIES:
        if aqi <= limit:
            return {'aqi': aqi, 'category': name, 'advice': advice,
                    'main_pollutant': worst, 'sub_indices': subs}
    return {'aqi': aqi, 'category': 'Severe', 'advice': CATEGORIES[-1][2],
            'main_pollutant': worst, 'sub_indices': subs}

def demo():
    lines = ['AQI Predictor (CPCB formula):']
    days = [('Delhi sardi ki subah', {'pm25': 185, 'pm10': 320, 'no2': 95, 'so2': 30}),
            ('Baarish ke baad', {'pm25': 28, 'pm10': 55, 'no2': 35, 'so2': 12}),
            ('Aam din', {'pm25': 75, 'pm10': 140, 'no2': 60, 'so2': 25})]
    for name, readings in days:
        r = calculate_aqi(readings)
        lines.append(f"  {name}: AQI {r['aqi']} ({r['category']}) main pollutant {r['main_pollutant']} - {r['advice']}")
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
