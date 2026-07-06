# Requirement Automation System
# Optimized Main Automation Workflow

from auth import get_access_token
from graph import get_table_rows, send_mail

import os
import time
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

DRIVE_ID = os.getenv("DRIVE_ID")
FILE_ID = os.getenv("FILE_ID")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL")

TABLE_NAME = "RequirementTable"
LAST_ROW_FILE = "last_row.txt"


def get_last_row():
    if os.path.exists(LAST_ROW_FILE):
        with open(LAST_ROW_FILE, "r") as f:
            return int(f.read())
    return 0


def save_last_row(row_number):
    with open(LAST_ROW_FILE, "w") as f:
        f.write(str(row_number))


def process_new_rows(token):

    last_row = get_last_row()

    # Retry a few times before concluding that no new data exists
    for attempt in range(3):

        print(
            f"\n[{datetime.now().strftime('%H:%M:%S')}] Checking Excel... (Attempt {attempt+1})"
        )

        rows = get_table_rows(
            token,
            DRIVE_ID,
            FILE_ID,
            TABLE_NAME
        )

        all_rows = rows["value"]
        current_rows = len(all_rows)

        print(
            f"Excel Rows : {current_rows} | Processed : {last_row}"
        )

        if current_rows > last_row:
            break

        # Wait briefly and retry
        time.sleep(0.3)

    if current_rows <= last_row:
        print("No new requirement found.")
        return

    print(
        f"New Rows Detected : {current_rows-last_row}"
    )

    for index, row in enumerate(
        all_rows[last_row:],
        start=last_row + 1
    ):

        data = row["values"][0]

        name = data[6]
        requirement = data[7]
        department = data[8]
        user_email = data[9]
        category = data[10]
        priority = data[12]

        message = f"""
Hi TL,

A new requirement has been submitted.

Name:
{name}

User Email:
{user_email}

Requirement:
{requirement}

Department:
{department}

Category:
{category}

Priority:
{priority}

Date:
{Date}

Regards,
Requirement Automation System
"""

        print(
            f"[{datetime.now().strftime('%H:%M:%S')}] Sending Email..."
        )

        send_mail(
            token,
            ADMIN_EMAIL,
            message
        )

        save_last_row(index)

        print(
            f"[{datetime.now().strftime('%H:%M:%S')}] Email Sent Successfully"
        )

        print(
            f"Row {index} marked as processed."
        )


print("=" * 60)
print("Requirement Automation Started")
print("=" * 60)

print("Authenticating...")

token = get_access_token()

print("Authentication Successful")

while True:

    try:

        process_new_rows(token)

    except Exception as e:

        print("Error:", e)

        if "401" in str(e) or "Unauthorized" in str(e):

            print("Refreshing Token...")

            token = get_access_token()

            print("Token Refreshed.")

    time.sleep(0.5)