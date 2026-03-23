from airflow.sdk import dag, task

@dag(
    dag_id = "versioned_dag"
)

def versioned_dag():

    @task.python
    def first_task():
        print("this is the first task")

    @task.python
    def second_task():
        print("this is the second task")

    @task.python
    def third_task():
        print("this is the third task. Dag Completed")

    @task.python
    def fourth_task():
        print("this is the fourth task. DAG version 2.0!")

    
    first = first_task()
    second = second_task()
    third = third_task()
    fourth = fourth_task()

    first >> second >> third >> fourth

# instantiating the DAG

versioned_dag()