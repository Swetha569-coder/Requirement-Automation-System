from ai_summary import generate_summary


data = {
    "requirement":"AI dashboard",
    "department":"Operations",
    "category":"Access Request",
    "priority":"High",
    "business_impact":"Enhance Security",
    "additional_notes":""
}


print(generate_summary(data))