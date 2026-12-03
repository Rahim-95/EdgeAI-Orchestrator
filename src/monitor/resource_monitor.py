import psutil
import time


def get_system_resources():

    cpu_usage = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory()

    ram_used = memory.used / (1024 ** 2)
    ram_available = memory.available / (1024 ** 2)

    return {
        "cpu_usage": cpu_usage,
        "ram_used": ram_used,
        "ram_available": ram_available
    }


if __name__ == "__main__":

    while True:

        resources = get_system_resources()

        print("\n--- EDGE DEVICE MONITOR ---")

        print(f"CPU Usage: {resources['cpu_usage']} %")

        print(f"RAM Used: {resources['ram_used']:.2f} MB")

        print(f"RAM Available: {resources['ram_available']:.2f} MB")

        time.sleep(2)
