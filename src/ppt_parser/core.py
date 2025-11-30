import json
import os
import base64
from pptx import Presentation as PptxPresentation
from .models import Presentation, Slide, TextBlock, Image
from dataclasses import asdict

def parse_pptx_to_json(file_path: str) -> str:
    """
    Parses a .pptx file and returns its content as a JSON string.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found at {file_path}")

    try:
        prs = PptxPresentation(file_path)
    except Exception as e:
        raise ValueError(f"Could not parse presentation file: {e}") from e
    presentation = Presentation(fileName=os.path.basename(file_path))

    for i, slide in enumerate(prs.slides):
        slide_model = Slide(slideNumber=i + 1)
        for shape in slide.shapes:
            if shape.has_text_frame:
                text_frame = shape.text_frame
                for paragraph in text_frame.paragraphs:
                    for run in paragraph.runs:
                        slide_model.content.append(TextBlock(content=run.text))
            if hasattr(shape, 'image'):
                image = shape.image
                image_bytes = image.blob
                encoded_image = base64.b64encode(image_bytes).decode('utf-8')
                image_model = Image(
                    content=encoded_image,
                    properties={
                        'format': image.ext,
                        'width': shape.width.emu,
                        'height': shape.height.emu,
                    }
                )
                slide_model.content.append(image_model)
        presentation.slides.append(slide_model)

    return json.dumps(asdict(presentation), indent=2)
