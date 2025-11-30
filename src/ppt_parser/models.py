from dataclasses import dataclass, field
from typing import List, Union

@dataclass
class TextBlock:
    type: str = "text"
    content: str = ""
    properties: dict = field(default_factory=dict)

@dataclass
class Image:
    type: str = "image"
    content: str = ""
    properties: dict = field(default_factory=dict)

@dataclass
class Slide:
    slideNumber: int
    content: List[Union[TextBlock, Image]] = field(default_factory=list)

@dataclass
class Presentation:
    fileName: str
    slides: List[Slide] = field(default_factory=list)
