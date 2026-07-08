from ai_summary import generate_summary

data = {
    "name": "Swetha",
    "department": "IT",
    "requirement": "Develop a Requirement Automation System using Microsoft Forms, Excel, Microsoft Graph API, AI summarization and Outlook email notifications.",
    "category": "Automation",
    "priority": "High",
    "expected_date": "20-07-2026",
    "business_impact": "Reduce manual work and improve response time.",
    "additional_notes": "Hackathon Project"
}

summary = generate_summary(data)

print(summary)