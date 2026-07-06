import requests

GRAPH_URL = "https://graph.microsoft.com/v1.0"

# Reuse one HTTP connection
session = requests.Session()


# ----------------------------
# Create Graph API Headers
# ----------------------------
def get_headers(token):
    return {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }


# ----------------------------
# Check Logged-in User
# ----------------------------
def check_user(token):

    url = f"{GRAPH_URL}/me"

    response = session.get(
        url,
        headers=get_headers(token),
        timeout=15
    )

    response.raise_for_status()

    print("\nSender Account:")
    print(response.json())


# ----------------------------
# List OneDrive Files
# ----------------------------
def list_files(token):

    url = f"{GRAPH_URL}/me/drive/root/children"

    response = session.get(
        url,
        headers=get_headers(token),
        timeout=15
    )

    response.raise_for_status()

    return response.json()


# ----------------------------
# List Worksheets
# ----------------------------
def list_worksheets(token, drive_id, file_id):

    url = (
        f"{GRAPH_URL}/drives/{drive_id}"
        f"/items/{file_id}/workbook/worksheets"
    )

    response = session.get(
        url,
        headers=get_headers(token),
        timeout=15
    )

    response.raise_for_status()

    return response.json()


# ----------------------------
# List Excel Tables
# ----------------------------
def list_tables(token, drive_id, file_id):

    url = (
        f"{GRAPH_URL}/drives/{drive_id}"
        f"/items/{file_id}/workbook/tables"
    )

    response = session.get(
        url,
        headers=get_headers(token),
        timeout=15
    )

    response.raise_for_status()

    return response.json()


# ----------------------------
# Read Table Rows
# ----------------------------
def get_table_rows(token, drive_id, file_id, table_name):

    url = (
        f"{GRAPH_URL}/drives/{drive_id}"
        f"/items/{file_id}"
        f"/workbook/tables/{table_name}/rows"
    )

    response = session.get(
        url,
        headers=get_headers(token),
        timeout=15
    )

    response.raise_for_status()

    return response.json()


# ----------------------------
# Send Outlook Email
# ----------------------------
def send_mail(token, receiver_email, message):

    url = f"{GRAPH_URL}/me/sendMail"

    email_data = {

        "message": {

            "subject": "New Requirement Submitted",

            "body": {

                "contentType": "HTML",

                "content": f"""
<h2>New Requirement Submitted</h2>

<p>
{message.replace(chr(10), "<br>")}
</p>

<br>

<p>
Regards,<br>
Requirement Automation System
</p>
"""

            },

            "toRecipients": [

                {
                    "emailAddress": {
                        "address": receiver_email
                    }
                }

            ]

        },

        "saveToSentItems": True

    }

    response = session.post( 
        url,
        headers=get_headers(token),
        json=email_data,
        timeout=20
    )

    response.raise_for_status()

    print("Email sent successfully.")