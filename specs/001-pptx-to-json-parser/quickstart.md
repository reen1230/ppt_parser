# Quickstart: PPTX to JSON Parser

This guide explains how to set up and run the PPTX to JSON parser.

## Prerequisites

- Python 3.11 or later
- `pip` for installing dependencies

## Setup

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd ppt_parser
    ```

2.  **Create a virtual environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
    *(Note: A `requirements.txt` file will be created during implementation)*

## Usage

To parse a `.pptx` file, run the following command:

```bash
python -m src.ppt_parser "path/to/your/presentation.pptx"
```

The JSON output will be printed to the console.

### Example

```bash
python -m src.ppt_parser "sample-data/example.pptx" > output.json
```

This will parse the `example.pptx` file and save the JSON output to `output.json`.
