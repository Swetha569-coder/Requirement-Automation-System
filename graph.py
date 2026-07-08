import os
import base64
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
def send_mail(
    token,
    receiver_email,
    message,
    attachment_path=None
):

    url = f"{GRAPH_URL}/me/sendMail"

    attachments = []

    # Attach DOCX report if provided
    if attachment_path and os.path.exists(attachment_path):

        with open(attachment_path, "rb") as file:
            encoded_file = base64.b64encode(
                file.read()
            ).decode("utf-8")

        attachments.append({

            "@odata.type":
            "#microsoft.graph.fileAttachment",

            "name":
            os.path.basename(attachment_path),

            "contentType":
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document",

            "contentBytes":
            encoded_file

        })

    email_data = {

        "message": {

            "subject":
            "New Requirement Submitted - AI Analysis",

            "body": {

                "contentType": "HTML",

                "content": f"""
<html>

<body style="font-family:Calibri;">

<h2 style="color:#0078D4;">
New Requirement Submitted
</h2>

<p>
A new requirement has been received and analyzed.
</p>

<hr>

<pre style="
font-size:14px;
font-family:Calibri;
white-space:pre-wrap;">
{message}
</pre>

<hr>

<h3>
📄 AI Generated Report
</h3>

<p>
The detailed Requirement Analysis Report is attached
to this email.
</p>

<br>

Regards,

<br><br>

<b>Requirement Automation System</b>

</body>

</html>
"""

            },

            "toRecipients": [

                {

                    "emailAddress": {

                        "address": receiver_email

                    }

                }

            ],

            "attachments": attachments

        },

        "saveToSentItems": True

    }

    try:

        response = session.post(

            url,

            headers=get_headers(token),

            json=email_data,

            timeout=30

        )

        response.raise_for_status()

        print("✅ Outlook email sent successfully.")

    except requests.exceptions.RequestException as e:

        print("❌ Failed to send Outlook email.")
        print(e)
        raise