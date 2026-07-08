from ai_summary import generate_summary

data = {
    "requirement": "Develop an Employee Leave Management System where employees can apply for leave online, managers approve requests, HR maintains records, and email notifications are sent.",
    "department": "Human Resources",
    "category": "Web Application",
    "priority": "High",
    "business_impact": "Improve leave management efficiency",
    "expected_date": "31-12-2026",
    "additional_notes": "System should integrate with employee login."
}

summary = generate_summary(data)

print(summary)