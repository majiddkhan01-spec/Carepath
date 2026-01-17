from agents.intake_agent import intake_and_validate
from agents.profiling_agent import create_health_profile
from agents.risk_agent import assess_risk
from agents.recommendation_agent import generate_recommendations
from agents.report_agent import generate_dashboard_data

def run_pipeline(user_input):
    validated = intake_and_validate(user_input)
    profile = create_health_profile(validated)
    risk, reasons = assess_risk(profile)
    recommendations = generate_recommendations(profile, risk)
    report = generate_dashboard_data(validated, risk, reasons, recommendations)

    return report
