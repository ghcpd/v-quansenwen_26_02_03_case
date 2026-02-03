# Diagram Drop Library

A minimal library for handling element drop operations onto diagrams. This library provides functionality to create visual representations (presentations) when model elements are dropped onto a diagram canvas.

## Features

- Drop model elements onto diagrams to create visual presentations
- Handle relationship elements that connect two endpoints
- Support for UML-like Messages that connect between Lifelines
- Manage partial connections where only one end is connected

## Installation

```bash
pip install -e .
```

## Usage

```python
from diagram_drop import drop, Diagram, Message, Lifeline

# Create a diagram and elements
diagram = Diagram()
lifeline_a = Lifeline()
lifeline_b = Lifeline()

# Drop elements onto diagram
drop(lifeline_a, diagram, 0, 0)
drop(lifeline_b, diagram, 100, 0)

# Create and drop a message
msg = Message(send_event=lifeline_a, receive_event=lifeline_b)
item = drop(msg, diagram, 50, 50)
```

## Running Tests

```bash
pytest tests/
```

## Project Structure

- `src/diagram_drop/core.py` - Core modeling classes (Diagram, Element, Presentation)
- `src/diagram_drop/drop.py` - Drop functionality with singledispatch
- `src/diagram_drop/uml.py` - UML-specific elements (Lifeline, Message, etc.)
- `tests/test_drop.py` - Test suite
