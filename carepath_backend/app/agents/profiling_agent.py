def create_health_profile(data):
    profile = {}

    profile["poor_sleep"] = data["sleep_hours"] < 6
    profile["sedentary"] = data["activity_level"] == "low"
    profile["high_bp"] = data["bp"] > 130
    profile["low_spo2"] = data["spo2"] < 95

    return profile
