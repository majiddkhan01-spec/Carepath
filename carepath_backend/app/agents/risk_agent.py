def assess_risk(profile):
    score = 0
    reasons = []

    if profile["high_bp"]:
        score += 2
        reasons.append("Elevated blood pressure")

    if profile["poor_sleep"]:
        score += 1
        reasons.append("Insufficient sleep")

    if profile["sedentary"]:
        score += 1
        reasons.append("Low physical activity")

    if profile["low_spo2"]:
        score += 3
        reasons.append("Low oxygen saturation")

    if score <= 1:
        risk = "Low"
    elif score <= 3:
        risk = "Moderate"
    elif score <= 5:
        risk = "High"
    else:
        risk = "Critical"

    return risk, reasons
