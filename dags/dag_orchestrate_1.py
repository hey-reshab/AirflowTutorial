from airflow.sdk import dag, task
import os

@dag(
    dag_id = "first_orchestrate_dag"
)

def first_orchestrate_dag():

    @task.python
    def first_task():
        print("this is the first task")

    @task.python
    def second_task():
        print("this is the second task")

    @task.python
    def third_task():
        os.makedirs(os.path.dirname("/opt/airflow/logs/data"), exist_ok = True)

        with open("/opt/airflow/logs/data/output_1.txt",'w') as f:
            f.write(f"Data Processed successfully ")
    


    
    first = first_task()
    second = second_task()
    third = third_task()

    first >> second >> third

# instantiating the DAG

first_orchestrate_dag()