from airflow.sdk import dag, task, asset
from pendulum import datetime
import os


@asset(

    schedule= '@daily',
    # this is optional but good to include for clarity about the asset's

    uri = "opt/airflow/logs/data/data_extract.log",
    name = "fetch_data"
)

def fetch_data(self):
    ## ensure directory exixts

    os.makedirs(os.path.dirname(self.uri), exist_ok= True)

    #simulate data fetching by writing to a file

    with open(self.uri, 'w') as f:
        f.write(f"data fetched successfully ")
    print(f"Data written to {self.uri}")


