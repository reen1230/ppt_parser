import os
import subprocess
import sys

def test_cli_success():
    """
    Tests the CLI with a valid file.
    """
    sample_pptx_path = os.path.join(os.path.dirname(__file__), '../unit/sample_data/sample.pptx')
    command = [sys.executable, '-m', 'src.ppt_parser', sample_pptx_path]
    
    result = subprocess.run(command, capture_output=True, text=True)
    
    assert result.returncode == 0
    assert 'Hello, World!' in result.stdout
    assert 'python-pptx was here!' in result.stdout

def test_cli_file_not_found():
    """
    Tests the CLI with a non-existent file.
    """
    command = [sys.executable, '-m', 'src.ppt_parser', 'non_existent_file.pptx']
    
    result = subprocess.run(command, capture_output=True, text=True)
    
    assert result.returncode != 0
    assert 'Error: File not found' in result.stderr

def test_cli_corrupted_file():
    """
    Tests the CLI with a corrupted file.
    """
    corrupted_file_path = 'tests/integration/corrupted_file.pptx'
    os.makedirs(os.path.dirname(corrupted_file_path), exist_ok=True)
    with open(corrupted_file_path, 'w') as f:
        f.write('this is not a pptx file')
    
    command = [sys.executable, '-m', 'src.ppt_parser', corrupted_file_path]
    
    result = subprocess.run(command, capture_output=True, text=True)
    
    assert result.returncode != 0
    assert 'An error occurred' in result.stderr