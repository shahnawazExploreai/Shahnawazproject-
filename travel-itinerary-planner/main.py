
# Travel Itinerary Planner - knapsack optimization
PLACES = [  # (jagah, kharcha Rs, experience score, din)
    ('Jaipur Hawa Mahal + Amber Fort', 3500, 9, 1),
    ('Udaipur Lake Pichola', 4000, 9, 1),
    ('Jodhpur Mehrangarh Fort', 3000, 8, 1),
    ('Jaisalmer Desert Safari', 6000, 10, 2),
    ('Pushkar Brahma Mandir', 2000, 7, 1),
    ('Ranthambore Safari', 5500, 9, 1),
    ('Mount Abu', 4500, 7, 2),
    ('Bikaner Junagarh', 2500, 6, 1),
]

def plan_trip(budget, max_days):
    # DP knapsack: budget (100s mein) x days
    items = [(name, cost//100, score, days) for name, cost, score, days in PLACES]
    B = budget // 100
    dp = [[0]*(max_days+1) for _ in range(B+1)]
    keep = [[[] for _ in range(max_days+1)] for _ in range(B+1)]
    for name, cost, score, days in items:
        for b in range(B, cost-1, -1):
            for d in range(max_days, days-1, -1):
                if dp[b-cost][d-days] + score > dp[b][d]:
                    dp[b][d] = dp[b-cost][d-days] + score
                    keep[b][d] = keep[b-cost][d-days] + [(name, cost*100, days)]
    best_b = max(range(B+1), key=lambda b: dp[b][max_days])
    chosen = keep[best_b][max_days]
    return chosen, sum(c for _, c, _ in chosen), dp[best_b][max_days]

def demo():
    chosen, total, score = plan_trip(budget=15000, max_days=5)
    lines = ['Travel Itinerary Planner (Rajasthan, budget Rs 15,000, 5 din):']
    day = 1
    for name, cost, days in chosen:
        lines.append(f'  Din {day}: {name} - Rs {cost:,} ({days} din)')
        day += days
    lines.append(f'Kul kharcha: Rs {total:,} | Kul experience score: {score}')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
