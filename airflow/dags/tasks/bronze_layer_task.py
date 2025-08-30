import requests
import time
from scripts.db_utils import DbUtils

def fetch_breweries_and_save_in_db(api_url, table_name, per_page=1000, max_retries=3, retry_wait=2):

    page = 1

    #Loop to get all data from API
    while True:

        #Config the API URL adding the parameters per_page and page
        url = f"{api_url}?per_page={per_page}&page={page}"
        
        #Try to obtain the data according to the max_retries
        for attempt in range(max_retries):
            try:

                #If its correct, break the retry loop
                response = requests.get(url, timeout=10)
                response.raise_for_status()
                data = response.json()
                break
            except (requests.ConnectionError, requests.Timeout) as e:

                #If the error is a connection error or timeout, log it and retry
                print(f"Erro de conexão na página {page}, tentativa {attempt+1}: {e}")
                time.sleep(retry_wait)
            except Exception as e:
                print(f"Erro inesperado na página {page}: {e}")
        else:
            print(f"Falha ao acessar {url} após {max_retries} tentativas.")
            break

        if not data:
            break

        #Insert the data into the database
        DbUtils().insert_row(table_name, data)

        #Increment the page number
        page += 1


def bronze_layer_task(api_url, table_name):
    fetch_breweries_and_save_in_db(api_url, table_name)