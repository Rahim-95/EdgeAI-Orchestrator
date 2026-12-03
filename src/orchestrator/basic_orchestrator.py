import multiprocessing
import time
import psutil
import csv
import os

from src.services.ids_service import run_ids_service
from src.services.anomaly_service import run_anomaly_service


def run_concurrent_services():

    print("\n=== EDGE ORCHESTRATOR ===")

    # Préparer les mesures CPU
    psutil.cpu_percent(interval=None)

    # Créer le dossier results s'il n'existe pas
    os.makedirs("results", exist_ok=True)

    # Nom du fichier CSV
    csv_file = "results/resource_monitoring.csv"

    # Créer les deux processus
    ids_process = multiprocessing.Process(
        target=run_ids_service,
        name="IDS"
    )

    anomaly_process = multiprocessing.Process(
        target=run_anomaly_service,
        name="ANOMALY"
    )

    start_time = time.perf_counter()

    ids_process.start()
    anomaly_process.start()

    # Récupérer les informations des processus
    ids_monitor = psutil.Process(ids_process.pid)
    anomaly_monitor = psutil.Process(anomaly_process.pid)

    # Initialiser les mesures CPU
    ids_monitor.cpu_percent(interval=None)
    anomaly_monitor.cpu_percent(interval=None)

    print("\n=== RESOURCE MONITORING ===")

    # Préparer les colonnes du CSV
    fieldnames = [
        "time_seconds",
        "global_cpu_percent",
        "available_ram_mib",
        "ids_cpu_percent",
        "ids_ram_mib",
        "anomaly_cpu_percent",
        "anomaly_ram_mib"
    ]

    # Ouvrir le fichier CSV
    with open(csv_file, "w", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        # Variables pour les consommations maximales
        max_cpu_ids = 0
        max_cpu_anomaly = 0

        max_ram_ids = 0
        max_ram_anomaly = 0

        # Surveiller les processus
        while ids_process.is_alive() or anomaly_process.is_alive():

            time.sleep(0.2)

            elapsed_time = time.perf_counter() - start_time

            global_cpu = psutil.cpu_percent(interval=None)

            global_ram = psutil.virtual_memory()

            ids_cpu = 0
            ids_ram = 0

            anomaly_cpu = 0
            anomaly_ram = 0

            # Mesurer IDS uniquement s'il fonctionne encore
            if ids_process.is_alive():

                ids_cpu = ids_monitor.cpu_percent(interval=None)

                ids_ram = ids_monitor.memory_info().rss / (1024 ** 2)

                max_cpu_ids = max(max_cpu_ids, ids_cpu)

                max_ram_ids = max(max_ram_ids, ids_ram)

            # Mesurer Anomaly Detection uniquement s'il fonctionne encore
            if anomaly_process.is_alive():

                anomaly_cpu = anomaly_monitor.cpu_percent(interval=None)

                anomaly_ram = anomaly_monitor.memory_info().rss / (1024 ** 2)

                max_cpu_anomaly = max(max_cpu_anomaly, anomaly_cpu)

                max_ram_anomaly = max(max_ram_anomaly, anomaly_ram)

            # Préparer les données du relevé
            row = {
                "time_seconds": round(elapsed_time, 3),
                "global_cpu_percent": global_cpu,
                "available_ram_mib": round(
                    global_ram.available / (1024 ** 2), 2
                ),
                "ids_cpu_percent": ids_cpu,
                "ids_ram_mib": round(ids_ram, 2),
                "anomaly_cpu_percent": anomaly_cpu,
                "anomaly_ram_mib": round(anomaly_ram, 2)
            }

            # Enregistrer le relevé dans le CSV
            writer.writerow(row)

            # Afficher les mesures
            print(
                f"Temps : {elapsed_time:.2f}s | "
                f"CPU global : {global_cpu:.1f}% | "
                f"IDS : {ids_cpu:.1f}% | "
                f"ANOMALY : {anomaly_cpu:.1f}%"
            )

    # Attendre la fin des processus
    ids_process.join()
    anomaly_process.join()

    total_time = time.perf_counter() - start_time

    print("\n=== EXECUTION SUMMARY ===")

    print(f"Total execution time : {total_time:.2f} seconds")

    print("\n=== MAXIMUM RESOURCE USAGE ===")

    print(f"IDS - Maximum CPU : {max_cpu_ids:.1f} %")
    print(f"IDS - Maximum RAM : {max_ram_ids:.2f} MiB")

    print(f"ANOMALY - Maximum CPU : {max_cpu_anomaly:.1f} %")
    print(f"ANOMALY - Maximum RAM : {max_ram_anomaly:.2f} MiB")

    print(f"\nCSV saved in : {csv_file}")


if __name__ == "__main__":

    multiprocessing.freeze_support()

    run_concurrent_services()
