from airflow.sdk import dag, task, asset
from pendulum import datetime
import os
from assets_13 import fetch_data

@asset(

    schedule= fetch_data,
    # this is optional but good to include for clarity about the asset's

    uri = "opt/airflow/logs/data/data_processed.log",
    name = "process_data"
)

def fetch_data(self):
    ## ensure directory exixts

    os.makedirs(os.path.dirname(self.uri), exist_ok= True)

    #simulate data fetching by writing to a file

    with open(self.uri, 'w') as f:
        f.write(f"data processed successfully ")
    print(f"Data processed to {self.uri}")


