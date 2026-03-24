import os
from watchdog.events import FileSystemEventHandler
from hashing import calculate_hash
from database import insert_or_update_file, get_file_hash
from detection_engine import check_ransomware_behavior
from logger import log_info, log_warning, log_critical

class MonitorHandler(FileSystemEventHandler):

    def process_file(self, path):
        file_hash = calculate_hash(path)
        if not file_hash:
            return

        old_hash = get_file_hash(path)

        if old_hash:
            if old_hash != file_hash:
                log_warning(f"File Modified: {path}")
                print(f"[!] File Modified: {path}")
        else:
            log_info(f"New File Created: {path}")
            print(f"[+] New File: {path}")


        insert_or_update_file(path, file_hash)

        check_ransomware_behavior(path)

    def on_modified(self, event):
        if not event.is_directory:
            self.process_file(event.src_path)

    def on_created(self, event):
        if not event.is_directory:
            self.process_file(event.src_path)

    def on_deleted(self, event):
        if not event.is_directory:
            log_warning(f"File Deleted: {event.src_path}")
            print(f"[!] File Deleted: {event.src_path}")

    def on_moved(self, event):
        if not event.is_directory:
            log_warning(f"File Renamed: {event.src_path} → {event.dest_path}")
            print(f"[!] File Renamed: {event.src_path} → {event.dest_path}")