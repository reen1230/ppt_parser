import json
import os
from src.ppt_parser.core import parse_pptx_to_json

def test_parse_pptx_to_json():
    """
    Tests the core parsing logic.
    """
    sample_pptx_path = os.path.join(os.path.dirname(__file__), 'sample_data/sample.pptx')
    
    # Check if the sample file exists
    assert os.path.exists(sample_pptx_path), f"Sample file not found at {sample_pptx_path}"

    # Call the function to be tested
    json_output = parse_pptx_to_json(sample_pptx_path)
    
    # Parse the JSON output
    data = json.loads(json_output)
    
    # Assertions to validate the JSON structure and content
    assert data['fileName'] == 'sample.pptx'
    assert len(data['slides']) == 2
    
    # Check slide 1
    slide1 = data['slides'][0]
    assert slide1['slideNumber'] == 1
    assert len(slide1['content']) == 2
    assert slide1['content'][0]['type'] == 'text'
    assert slide1['content'][0]['content'] == 'Hello, World!'
    assert slide1['content'][1]['type'] == 'text'
    assert slide1['content'][1]['content'] == 'python-pptx was here!'
    
    # Check slide 2
    slide2 = data['slides'][1]
    assert slide2['slideNumber'] == 2
    assert len(slide2['content']) == 1
    assert slide2['content'][0]['type'] == 'image'
    assert slide2['content'][0]['content'] is not None
    assert slide2['content'][0]['properties']['width'] == 762000
