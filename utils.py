import os


def count_files(path):
    """Count all files under the given path recursively."""
    if not path or not os.path.exists(path):
        return 0

    total = 0
    for root, _, files in os.walk(path):
        total += len(files)

    return total
