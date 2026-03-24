import os
import time
from watchdog.observers import Observer
from monitor import MonitorHandler
from config import MONITOR_PATH
from hashing import calculate_hash
from database import insert_or_update_file

def create_baseline(path):
    print("Creating baseline...")

    for root, dirs, files in os.walk(path):
        for file in files:
            full_path = os.path.join(root, file)
            file_hash = calculate_hash(full_path)
            if file_hash:
                insert_or_update_file(full_path, file_hash)

    print("Baseline created.\n")

if __name__ == "__main__":
    create_baseline(MONITOR_PATH)

    event_handler = MonitorHandler()
    observer = Observer()
    observer.schedule(event_handler, MONITOR_PATH, recursive=True)
    observer.start()

    print(f"Monitoring started on {MONITOR_PATH}...\n")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()