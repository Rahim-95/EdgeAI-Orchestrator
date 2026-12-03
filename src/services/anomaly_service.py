import time
import math


def run_anomaly_service(number_of_tasks=5):

    print("Anomaly Detection Service started")

    start_time = time.perf_counter()

    for task_id in range(number_of_tasks):

        calculation = 0

        for i in range(1000000):

            calculation += math.sin(i) ** 2

        print(f"ANOMALY - Task {task_id + 1} completed")

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    print(f"Anomaly Detection execution time: {execution_time:.2f} seconds")

    return execution_time


if __name__ == "__main__":

    run_anomaly_service()
