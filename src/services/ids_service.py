import time
import math

def run_ids_service(number_of_tasks=5):

    print("IDS Service started")

    start_time = time.perf_counter()

    for task_id in range(number_of_tasks):

        calculation = 0

        for i in range(500000):

            calculation += math.sqrt(i)

        print(f"IDS - Task {task_id + 1} completed")

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    print(f"IDS execution time: {execution_time:.2f} seconds")

    return execution_time

if __name__ == "__main__":

    run_ids_service()
