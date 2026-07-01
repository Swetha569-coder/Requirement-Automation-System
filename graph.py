import requests


GRAPH_URL = "https://graph.microsoft.com/v1.0"



# Create headers for Microsoft Graph API
def get_headers(token):

    return {

        "Authorization": f"Bearer {token}",

        "Content-Type": "application/json"

    }




# Check logged in Microsoft account
def check_user(token):

    url = f"{GRAPH_URL}/me"


    response = requests.get(

        url,

        headers=get_headers(token)

    )


    print("\nSender Account Details:")

    print(response.json())


    response.raise_for_status()




# Get files from OneDrive
def list_files(token):

    url = f"{GRAPH_URL}/me/drive/root/children"


    response = requests.get(

        url,

        headers=get_headers(token)

    )


    response.raise_for_status()


    return response.json()




# Get Excel worksheets
def list_worksheets(token, drive_id, file_id):

    url = (
        f"{GRAPH_URL}/drives/{drive_id}"
        f"/items/{file_id}/workbook/worksheets"
    )


    response = requests.get(

        url,

        headers=get_headers(token)

    )


    response.raise_for_status()


    return response.json()




# Get Excel tables
def list_tables(token, drive_id, file_id):

    url = (
        f"{GRAPH_URL}/drives/{drive_id}"
        f"/items/{file_id}/workbook/tables"
    )


    response = requests.get(

        url,

        headers=get_headers(token)

    )


    print("Status:", response.status_code)

    print("Response:")

    print(response.text)


    response.raise_for_status()


    return response.json()




# Read rows from Excel table
def get_table_rows(token, drive_id, file_id, table_name):


    url = (
        f"{GRAPH_URL}/drives/{drive_id}"
        f"/items/{file_id}"
        f"/workbook/tables/{table_name}/rows"
    )


    response = requests.get(

        url,

        headers=get_headers(token)

    )


    print("Rows Status:", response.status_code)


    response.raise_for_status()


    return response.json()




# Send email through Outlook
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




    response = requests.post(

        url,

        headers=get_headers(token),

        json=email_data

    )



    print("Mail Status:", response.status_code)



    if response.status_code == 202:

        print("Email sent successfully")


    else:

        print(response.text)



    response.raise_for_status()