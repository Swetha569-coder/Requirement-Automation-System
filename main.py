from auth import get_access_token
from graph import get_table_rows, send_mail, check_user
import os
import time


DRIVE_ID = "932167F12A3818EB"

FILE_ID = "932167F12A3818EB!s43f447c95b9a4e539586071d87b6452d"

ADMIN_EMAIL = "swethachandrashekaran@outlook.com"

LAST_ROW_FILE = "last_row.txt"



def process_new_rows():


    token = get_access_token()


    rows = get_table_rows(
        token,
        DRIVE_ID,
        FILE_ID,
        "RequirementTable"
    )


    all_rows = rows["value"]

    current_rows = len(all_rows)



    if os.path.exists(LAST_ROW_FILE):

        with open(LAST_ROW_FILE,"r") as f:

            last_row = int(f.read())

    else:

        last_row = 0



    print(
        "Excel rows:",
        current_rows,
        "Processed:",
        last_row
    )



    if current_rows > last_row:


        for row in all_rows[last_row:]:


            data = row["values"][0]


            name = data[6]

            requirement = data[7]

            department = data[8]

            user_email = data[9]

            category = data[10]

            priority = data[12]



            message = f"""

New Requirement Submitted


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

"""


            print(
                "Sending email for:",
                name
            )


            send_mail(
                token,
                ADMIN_EMAIL,
                message
            )



        with open(LAST_ROW_FILE,"w") as f:

            f.write(str(current_rows))



        print(
            "Updated last row:",
            current_rows
        )



    else:

        print(
            "No new Excel data"
        )





print("Automation started...")


while True:


    try:

        process_new_rows()


    except Exception as e:

        print(e)



    time.sleep(5)