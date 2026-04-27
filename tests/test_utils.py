import os
import shutil
import tempfile
from utils import count_files


def test_count_files_nested_directory():
    temp_dir = tempfile.mkdtemp()
    try:
        with open(os.path.join(temp_dir, 'file1.txt'), 'w') as f:
            f.write('hello')

        nested = os.path.join(temp_dir, 'nested')
        os.makedirs(nested, exist_ok=True)
        with open(os.path.join(nested, 'file2.txt'), 'w') as f:
            f.write('world')

        assert count_files(temp_dir) == 2
    finally:
        shutil.rmtree(temp_dir)


def test_count_files_nonexistent_path():
    assert count_files('C:/path/that/does/not/exist') == 0
