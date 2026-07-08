from report_generator import create_requirement_report


summary = """
Executive Summary:

The AI dashboard improves security monitoring and provides intelligent insights.

Business Objective:

Improve operational visibility and support faster decision making.

Key Requirements:

• AI-based monitoring dashboard
• Automated insights generation
• Security analysis support

Risk & Considerations:

• Data security should be maintained.
• AI recommendations should be reviewed.

Recommendation:

Proceed with phased implementation and evaluate performance.
"""


create_requirement_report(
    "AI_Test_Report.docx",
    summary
)


print("Report Created Successfully")