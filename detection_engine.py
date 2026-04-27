import time
from config import (
    MODIFICATION_THRESHOLD,
    TIME_WINDOW,
    ENTROPY_THRESHOLD,
    SUSPICIOUS_EXTENSIONS
)
from entropy import calculate_entropy
from logger import log_warning, log_critical

modification_times = []

def check_ransomware_behavior(path):
    global modification_times
    is_suspicious = False

    # Suspicious extension
    for ext in SUSPICIOUS_EXTENSIONS:
        if path.lower().endswith(ext):
            log_warning(f"Suspicious Extension Detected: {path}")
            print(f"WARNING: Suspicious Extension Detected: {path}")
            is_suspicious = True

    # Entropy check
    entropy = calculate_entropy(path)
    if entropy > ENTROPY_THRESHOLD:
        log_warning(f"High Entropy Detected ({entropy:.2f}): {path}")
        print(f"WARNING: High Entropy Detected ({entropy:.2f}) -> Possible Encryption: {path}")
        is_suspicious = True

    # Bulk modification check
    modification_times.append(time.time())
    modification_times = [
        t for t in modification_times if time.time() - t <= TIME_WINDOW
    ]

    if len(modification_times) > MODIFICATION_THRESHOLD:
        log_critical("POSSIBLE RANSOMWARE ACTIVITY DETECTED")
        print("\nALERT: POSSIBLE RANSOMWARE ACTIVITY DETECTED\n")
        is_suspicious = True

    return is_suspicious