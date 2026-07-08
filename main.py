from auth import get_access_token
from graph import get_table_rows, send_mail
from ai_summary import generate_summary
from report_generator import create_requirement_report

import os
import time
from datetime import datetime, timedelta
from dotenv import load_dotenv


load_dotenv()


# ==============================
# Environment Variables
# ==============================

DRIVE_ID = os.getenv("DRIVE_ID")
FILE_ID = os.getenv("FILE_ID")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL")

TABLE_NAME = "RequirementTable"
LAST_ROW_FILE = "last_row.txt"


if not DRIVE_ID or not FILE_ID or not ADMIN_EMAIL:
    raise Exception(
        "Missing DRIVE_ID, FILE_ID or ADMIN_EMAIL in .env file"
    )


# ==============================
# Last Processed Row
# ==============================

def get_last_row():

    if os.path.exists(LAST_ROW_FILE):

        with open(LAST_ROW_FILE, "r") as file:

            value = file.read().strip()

            if value.isdigit():
                return int(value)

    return 0



def save_last_row(row_number):

    with open(LAST_ROW_FILE, "w") as file:

        file.write(str(row_number))



# ==============================
# Excel Date Formatter
# ==============================

def format_excel_date(value):

    if not value:
        return "N/A"

    try:

        if isinstance(value, (int, float)):

            date = datetime(1899, 12, 30) + timedelta(days=value)

            return date.strftime("%d-%m-%Y")


        return str(value)


    except Exception:

        return str(value)



# ==============================
# Process New Rows
# ==============================

def process_new_rows(token):


    last_row = get_last_row()


    print(
        f"\n[{datetime.now().strftime('%H:%M:%S')}] Checking Excel..."
    )


    rows = get_table_rows(
        token,
        DRIVE_ID,
        FILE_ID,
        TABLE_NAME
    )


    if "value" not in rows:

        print("No Excel data found")

        return



    all_rows = rows["value"]

    current_rows = len(all_rows)


    print(
        f"Excel Rows : {current_rows} | Processed : {last_row}"
    )


    if current_rows <= last_row:

        print("No new requirement found.")

        return



    new_rows = all_rows[last_row:]


    print(
        f"New Rows Detected : {len(new_rows)}"
    )



    for index, row in enumerate(
        new_rows,
        start=last_row + 1
    ):


        try:


            print("\n" + "=" * 60)

            print(
                f"Processing Row {index}"
            )

            print("=" * 60)



            data = row["values"][0]



            name = data[6] if len(data) > 6 else "N/A"

            requirement = data[7] if len(data) > 7 else "N/A"

            department = data[8] if len(data) > 8 else "N/A"

            category = data[10] if len(data) > 10 else "N/A"

            priority = data[12] if len(data) > 12 else "N/A"



            expected_date = format_excel_date(
                data[13] if len(data) > 13 else None
            )


            additional_notes = (
                data[14]
                if len(data) > 14
                else "N/A"
            )


            business_impact = (
                data[15]
                if len(data) > 15
                else "N/A"
            )



            # ==============================
            # SUMMARY GENERATION
            # ==============================


            print(
                "Generating AI Summary..."
            )


            ai_summary = generate_summary({

                "name": name,

                "department": department,

                "requirement": requirement,

                "category": category,

                "priority": priority,

                "expected_date": expected_date,

                "business_impact": business_impact,

                "additional_notes": additional_notes

            })


            print(
                "AI Summary Generated"
            )


            print("\nGenerated Summary:")
            print(ai_summary)



            # ==============================
            # CREATE DOCX REPORT
            # ==============================


            report_file = (
                f"AI_Requirement_Report_{index}.docx"
            )


            create_requirement_report(

                report_file,

                ai_summary

            )


            if not os.path.exists(report_file):

                raise Exception(
                    "DOCX report was not created"
                )


            print(
                "DOCX Created:",
                report_file
            )



            # ==============================
            # EMAIL WITH SUMMARY
            # ==============================


            message = f"""

Hi Team Lead,


A new AI requirement analysis report has been generated.


========================================
Requirement Summary
========================================


{ai_summary}


========================================


Please download the attached DOCX file for detailed review.


Regards,

Requirement Automation System

"""


            print(
                "Sending Email..."
            )


            send_mail(

                token,

                ADMIN_EMAIL,

                message,

                report_file

            )


            print(
                "Email Sent Successfully"
            )



            save_last_row(index)


            print(
                f"Row {index} completed"
            )



            # ==============================
            # DELETE TEMP FILE
            # ==============================


            try:

                os.remove(report_file)

                print(
                    "Temporary DOCX deleted"
                )


            except Exception:

                pass




        except Exception as error:


            print(
                f"Error processing row {index}:",
                error
            )

            break





# ==============================
# MAIN PROGRAM
# ==============================


print("=" * 60)

print(
    "Requirement Automation Started"
)

print("=" * 60)



print(
    "Authenticating..."
)



token = get_access_token()



print(
    "Authentication Successful"
)



while True:


    try:

        process_new_rows(token)



    except Exception as error:


        print(
            "System Error:",
            error
        )


        if (
            "401" in str(error)
            or
            "Unauthorized" in str(error)
        ):


            print(
                "Refreshing Token..."
            )


            token = get_access_token()


            print(
                "Token Refreshed"
            )



    time.sleep(0.5)