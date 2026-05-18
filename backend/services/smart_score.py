def calculate_smart_score(year: int, price: float, mileage: int, fuel: str, status: str = "active") -> float:
    score = 50.0
    if year >= 2022:
        score += 20
    elif year >= 2018:
        score += 15
    elif year >= 2013:
        score += 8
    else:
        score += 2

    if mileage <= 50000:
        score += 15
    elif mileage <= 120000:
        score += 10
    elif mileage <= 220000:
        score += 5
    else:
        score -= 5

    if fuel.lower() in ["електро", "гібрид"]:
        score += 7
    elif fuel.lower() in ["бензин", "дизель"]:
        score += 4
    elif fuel.lower() in ["газ/бензин", "газ"]:
        score += 2

    if price <= 10000:
        score += 8
    elif price <= 25000:
        score += 5
    elif price <= 50000:
        score += 2

    if status == "sold":
        score -= 20
    elif status == "reserved":
        score -= 5
    elif status == "checking":
        score += 2

    return round(max(0, min(score, 100)), 1)
