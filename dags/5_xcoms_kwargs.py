from airflow.sdk import dag, task

@dag(
    dag_id = "xcoms_dag_kwargs"
)

def xcoms_dag_kwargs():

    @task.python
    def first_task(**kwargs):

        ## extracting 'ti' task instance from kwargs to push xcoms manually

        ti = kwargs['ti']
        print("Extracting data .... this is the first task")
        fetched_data = {"data": [1,2,3,4,5]}
        ti.xcom_push(key = 'return_result', value = fetched_data)
       

    @task.python
    def second_task(**kwargs):

        ti = kwargs['ti']

        #pulling xcoms pushed by the first task

        fetched_data = ti.xcom_pull(task_ids = 'first_task' , key = 'return_result')['data']

        
        transformed_data = fetched_data * 2
        transformed_data_dict = {'transf_date' : transformed_data}
        ti.xcom_push(key = 'return_result', value = transformed_data_dict)


    @task.python
    def third_task(**kwargs):
        ti = kwargs['ti']
        
        load_data = ti.xcom_pull(task_ids = 'second_task' , key = 'return_result')['transf_date']
        return load_data

    
    first = first_task()
    second = second_task()
    third = third_task()


    first >> second >> third

# instantiating the DAG

xcoms_dag_kwargs()