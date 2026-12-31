
# Fertilizer Recommender - NPK based
CROP_TARGETS = {  # kg/hectare N, P, K zaroorat
    'gehun': (120, 60, 40), 'dhaan': (100, 50, 50), 'tamatar': (150, 80, 80),
    'aalu': (180, 80, 100), 'makka': (150, 75, 60),
}
# Khaad mein nutrient %: urea 46% N, DAP 18% N + 46% P, MOP 60% K
def recommend(crop, soil_n, soil_p, soil_k):
    tn, tp, tk = CROP_TARGETS[crop]
    need_n, need_p, need_k = max(tn-soil_n, 0), max(tp-soil_p, 0), max(tk-soil_k, 0)
    dap = need_p / 0.46 if need_p else 0
    n_from_dap = dap * 0.18
    urea = max(need_n - n_from_dap, 0) / 0.46
    mop = need_k / 0.60 if need_k else 0
    return {'urea_kg': round(urea), 'dap_kg': round(dap), 'mop_kg': round(mop),
            'deficiency': {'N': need_n, 'P': need_p, 'K': need_k}}

def demo():
    lines = ['Fertilizer Recommender (per hectare):']
    tests = [('gehun', 70, 35, 30), ('tamatar', 90, 50, 45), ('dhaan', 100, 50, 50)]
    for crop, n, p, k in tests:
        r = recommend(crop, n, p, k)
        lines.append(f"  {crop:8s} mitti NPK=({n},{p},{k}) -> Urea {r['urea_kg']}kg, DAP {r['dap_kg']}kg, MOP {r['mop_kg']}kg")
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
