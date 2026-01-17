def intake_and_validate(user_input):
    validated_data = {}

    # Age validation
    validated_data["age"] = max(0, min(user_input["age"], 120))

    # Vitals
    validated_data["bp"] = user_input["bp"]
    validated_data["heart_rate"] = user_input["heart_rate"]
    validated_data["spo2"] = user_input["spo2"]

    # Lifestyle
    validated_data["sleep_hours"] = user_input["sleep_hours"]
    validated_data["activity_level"] = user_input["activity_level"]

    return validated_data
