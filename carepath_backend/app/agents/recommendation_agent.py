def generate_recommendations(profile, risk):
    recommendations = []

    if profile["poor_sleep"]:
        recommendations.append("Improve sleep duration to 7-8 hours")

    if profile["sedentary"]:
        recommendations.append("Engage in 30 minutes of daily physical activity")

    if profile["high_bp"]:
        recommendations.append("Reduce salt intake and monitor BP regularly")

    if risk in ["High", "Critical"]:
        recommendations.append("Consult a healthcare professional")

    return recommendations 