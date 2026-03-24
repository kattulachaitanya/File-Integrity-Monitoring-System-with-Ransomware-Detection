import os
import tempfile
import pytest
from entropy import calculate_entropy

def test_calculate_entropy():
    # Create a temporary file with known content
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
        f.write("This is a test file with some content.")
        temp_path = f.name
    
    try:
        entropy = calculate_entropy(temp_path)
        assert entropy >= 0
        assert entropy <= 8  # Max entropy for bytes
    finally:
        os.unlink(temp_path)

def test_calculate_entropy_empty_file():
    # Test with empty file
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
        temp_path = f.name
    
    try:
        entropy = calculate_entropy(temp_path)
        assert entropy == 0
    finally:
        os.unlink(temp_path)

def test_calculate_entropy_nonexistent_file():
    # Test with non-existent file
    entropy = calculate_entropy("/nonexistent/file.txt")
    assert entropy == 0