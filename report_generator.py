from docxtpl import DocxTemplate
from datetime import datetime


def create_requirement_report(report_file, ai_summary):

    template = DocxTemplate(
        "Requirement_Report_Template.docx"
    )

    context = {
        "DATE": datetime.now().strftime("%d-%m-%Y"),
        "AI_SUMMARY": ai_summary
    }

    template.render(context)

    template.save(report_file)

    return report_file