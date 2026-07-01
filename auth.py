import msal
import os

from config import CLIENT_ID, AUTHORITY, SCOPES


CACHE_FILE = "msal_cache.bin"



def load_cache():

    cache = msal.SerializableTokenCache()


    if os.path.exists(CACHE_FILE):

        with open(CACHE_FILE, "r") as f:

            cache.deserialize(f.read())


    return cache




def save_cache(cache):

    if cache.has_state_changed:

        with open(CACHE_FILE, "w") as f:

            f.write(cache.serialize())




def get_access_token():


    cache = load_cache()



    app = msal.PublicClientApplication(

        CLIENT_ID,

        authority=AUTHORITY,

        token_cache=cache

    )



    accounts = app.get_accounts()



    if accounts:


        print("Using saved login...")


        print("Logged in account:")

        print(accounts[0].get("username"))



        result = app.acquire_token_silent(

            SCOPES,

            account=accounts[0]

        )



    else:


        print("Starting Microsoft login...")



        flow = app.initiate_device_flow(

            scopes=SCOPES

        )



        if "user_code" not in flow:

            raise Exception("Device flow failed")



        print("\n==============================")

        print(flow["message"])

        print("==============================\n")



        result = app.acquire_token_by_device_flow(flow)




    save_cache(cache)



    if "access_token" in result:


        print("Token received successfully")


        return result["access_token"]



    else:


        print("Authentication Error:")

        print(result)


        raise Exception(
            "Authentication failed"
        )