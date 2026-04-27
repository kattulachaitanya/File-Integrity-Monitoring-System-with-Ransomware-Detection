import os
import time
from watchdog.events import FileSystemEventHandler
from hashing import calculate_hash
from database import insert_or_update_file, get_file_hash
from detection_engine import check_ransomware_behavior
from logger import log_info, log_warning, log_critical

change_log = []
file_change_count = 0
MAX_LOG_ENTRIES = 50


def record_change(event_type, path, dest_path=None):
    global file_change_count
    file_change_count += 1
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    if dest_path:
        message = f"{event_type}: {path} → {dest_path}"
    else:
        message = f"{event_type}: {path}"

    change_log.append({
        "time": timestamp,
        "message": message,
        "suspicious": False,
        "read": False
    })

    if len(change_log) > MAX_LOG_ENTRIES:
        change_log.pop(0)


def get_recent_changes():
    return list(change_log)


class MonitorHandler(FileSystemEventHandler):

    def process_file(self, path):
        file_hash = calculate_hash(path)
        if not file_hash:
            return

        old_hash = get_file_hash(path)

        if old_hash:
            if old_hash != file_hash:
                log_warning(f"File Modified: {path}")
                print(f"File Modified: {path}")
                record_change("Modified", path)
        else:
            log_info(f"New File Created: {path}")
            print(f"New File: {path}")
            record_change("Created", path)

        insert_or_update_file(path, file_hash)

        suspicious = check_ransomware_behavior(path)
        if change_log:
            change_log[-1]['suspicious'] = suspicious

    def on_modified(self, event):
        if not event.is_directory:
            self.process_file(event.src_path)

    def on_created(self, event):
        if not event.is_directory:
            self.process_file(event.src_path)

    def on_deleted(self, event):
        if not event.is_directory:
            log_warning(f"File Deleted: {event.src_path}")
            print(f"File Deleted: {event.src_path}")
            record_change("Deleted", event.src_path)

    def on_moved(self, event):
        if not event.is_directory:
            log_warning(f"File Renamed: {event.src_path} → {event.dest_path}")
            print(f"File Renamed: {event.src_path} → {event.dest_path}")
            record_change("Moved", event.src_path, event.dest_path)