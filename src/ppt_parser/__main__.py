import argparse
import sys
from .core import parse_pptx_to_json

def main():
    """
    Main function for the CLI.
    """
    parser = argparse.ArgumentParser(description='Parse a .pptx file and output its content as JSON.')
    parser.add_argument('file_path', help='The path to the .pptx file.')
    args = parser.parse_args()

    try:
        json_output = parse_pptx_to_json(args.file_path)
        print(json_output)
    except FileNotFoundError:
        print(f"Error: File not found at {args.file_path}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
