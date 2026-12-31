
# Income Tax Advisor India - simplified, official salah nahi hai
def tax_new_regime(income):
    taxable = max(income - 75000, 0)  # standard deduction
    slabs = [(400000,0),(800000,0.05),(1200000,0.10),(1600000,0.15),
             (2000000,0.20),(2400000,0.25),(float('inf'),0.30)]
    tax = _slab_tax(taxable, slabs)
    if taxable <= 1200000:  # Section 87A rebate (new regime)
        tax = max(tax - 60000, 0)
    return tax

def tax_old_regime(income, deductions=200000):
    taxable = max(income - 50000 - deductions, 0)
    slabs = [(250000,0),(500000,0.05),(1000000,0.20),(float('inf'),0.30)]
    tax = _slab_tax(taxable, slabs)
    if taxable <= 500000:  # Section 87A rebate (old regime)
        tax = max(tax - 12500, 0)
    return tax

def _slab_tax(taxable, slabs):
    tax, prev = 0.0, 0
    for limit, rate in slabs:
        if taxable <= prev: break
        tax += (min(taxable, limit) - prev) * rate
        prev = limit
    return round(tax * 1.04)  # 4% cess

def compare(income, deductions=200000):
    new = tax_new_regime(income)
    old = tax_old_regime(income, deductions)
    better = 'NEW regime' if new <= old else 'OLD regime'
    return new, old, better, abs(new-old)

def demo():
    lines = ['Income Tax Advisor India (simplified estimate):']
    for income in [600000, 1000000, 1500000, 2500000]:
        new, old, better, saving = compare(income)
        lines.append(f'  Income Rs {income:>9,}: new tax Rs {new:>7,} | old tax Rs {old:>7,} -> {better} behtar (bachat Rs {saving:,})')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
