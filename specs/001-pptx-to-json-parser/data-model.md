# Data Model: PPTX to JSON Parser

This document defines the JSON output structure for the parsed PPTX data.

## Root Object

The root of the JSON object will be a single object containing metadata and a list of slides.

```json
{
  "fileName": "presentation.pptx",
  "slides": [
    // ... array of Slide objects
  ]
}
```

## Slide Object

Each slide object represents a single slide and contains its number and a list of content objects.

```json
{
  "slideNumber": 1,
  "content": [
    // ... array of Content objects
  ]
}
```

## Content Object

A polymorphic object that can be either a `TextBlock` or an `Image`. A `type` field will be used to distinguish between them.

### TextBlock

Represents a block of text.

```json
{
  "type": "text",
  "content": "This is a text block.",
  "properties": {
    "x": 100,
    "y": 100,
    "width": 200,
    "height": 50
  }
}
```

### Image

Represents an image. The image data is encoded in Base64.

```json
{
  "type": "image",
  "content": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII=",
  "properties": {
    "x": 300,
    "y": 200,
    "width": 400,
    "height": 300,
    "format": "png"
  }
}
```
