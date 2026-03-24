import os
import tempfile
import pytest
from hashing import calculate_hash

def test_calculate_hash():
    # Create a temporary file with known content
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
        f.write("test content for hashing")
        temp_path = f.name
    
    try:
        hash_val = calculate_hash(temp_path)
        assert hash_val is not None
        assert len(hash_val) == 64  # SHA-256 hex length
        assert hash_val.isalnum()  # Should be hexadecimal
    finally:
        os.unlink(temp_path)

def test_calculate_hash_nonexistent_file():
    # Test with non-existent file
    hash_val = calculate_hash("/nonexistent/file.txt")
    assert hash_val is None