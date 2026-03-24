import os
import time
import argparse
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
    parser = argparse.ArgumentParser(description="FIM Ransomware Detection System")
    parser.add_argument('--path', default=MONITOR_PATH, help='Directory to monitor (default: from config)')
    parser.add_argument('--baseline-only', action='store_true', help='Only create baseline, do not start monitoring')
    
    args = parser.parse_args()
    monitor_path = args.path
    
    create_baseline(monitor_path)
    
    if not args.baseline_only:
        event_handler = MonitorHandler()
        observer = Observer()
        observer.schedule(event_handler, monitor_path, recursive=True)
        observer.start()

        print(f"Monitoring started on {monitor_path}...\n")

        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            observer.stop()

        observer.join()