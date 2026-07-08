import os
from dotenv import load_dotenv
from google import genai

# Load .env file
load_dotenv()

# Create Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_summary(data):

    requirement = data.get("requirement", "")
    department = data.get("department", "")
    category = data.get("category", "")
    priority = data.get("priority", "")
    business_impact = data.get("business_impact", "")
    expected_date = data.get("expected_date", "")
    additional_notes = data.get("additional_notes", "")

    prompt = f"""
You are an experienced Business Analyst.

Summarize the following software requirement professionally.

Requirement Details

Requirement:
{requirement}

Department:
{department}

Category:
{category}

Priority:
{priority}

Business Impact:
{business_impact}

Expected Date:
{expected_date}

Additional Notes:
{additional_notes}

Instructions:
1. Write in professional business language.
2. Preserve all important information.
3. Do not invent new features.
4. Use headings:
   - Executive Summary
   - Business Objective
   - Key Requirements
   - Recommendation
5. Return only the formatted summary.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text.strip()