"""Drop functionality for placing elements onto diagrams."""

from __future__ import annotations
from functools import singledispatch

from diagram_drop.core import (
    Base,
    Diagram,
    Element,
    Presentation,
    connect,
)
from diagram_drop.uml import (
    Lifeline,
    Message,
    MessageOccurrenceSpecification,
    get_diagram_item,
)


@singledispatch
def drop(element: Base, diagram: Diagram, x: float, y: float) -> Presentation | None:
    """Drop an element onto a diagram at position (x, y).
    
    Returns the created presentation item, or None if the element cannot be dropped.
    """
    if item_class := get_diagram_item(type(element)):
        item = diagram.create(item_class)
        assert item

        item.matrix.translate(x, y)
        item.subject = element

        return item
    return None


@drop.register
def drop_presentation(element: Presentation, diagram: Diagram, x: float, y: float):
    """Presentations cannot be directly dropped."""
    return None


def diagram_has_presentation(diagram: Diagram, element: Base | None) -> Presentation | None:
    """Check if element has a presentation in the given diagram.
    
    Returns the presentation if found, None otherwise.
    Safely handles None element input.
    """
    if element is None:
        return None
    return next((p for p in element.presentation if p.diagram is diagram), None)


@drop.register
def drop_message(element: Message, diagram: Diagram, x: float, y: float) -> Presentation | None:
    """Drop a Message element onto a diagram.
    
    Messages can have one or both ends connected via sendEvent and/or receiveEvent.
    Supports partial connections where only one end is connected.
    """
    # Get the covered lifelines from the events, handling None gracefully
    send_covered = (
        element.sendEvent.covered 
        if isinstance(element.sendEvent, MessageOccurrenceSpecification) 
        else None
    )
    receive_covered = (
        element.receiveEvent.covered 
        if isinstance(element.receiveEvent, MessageOccurrenceSpecification) 
        else None
    )
    
    return drop_relationship(
        element, send_covered, receive_covered, diagram, x, y
    )


def drop_relationship(
    element: Base,
    head_element: Base | None,
    tail_element: Base | None,
    diagram: Diagram,
    x: float,
    y: float,
) -> Presentation | None:
    """Drop a relationship element connecting head and tail elements.
    
    Supports partial connections where at least one end has a presentation on the diagram.
    If only one end is provided (the other is None), only that end will be connected.
    """
    item_class = get_diagram_item(type(element))
    if not item_class:
        return None

    head_item = diagram_has_presentation(diagram, head_element)
    tail_item = diagram_has_presentation(diagram, tail_element)
    
    # At least one end must be connected for the relationship to be droppable
    if not head_item and not tail_item:
        return None

    item = diagram.create(item_class)
    assert item

    item.matrix.translate(x, y)
    item.subject = element

    # Connect only the ends that have presentations
    if head_item:
        connect(item, item.head, head_item)
    if tail_item:
        connect(item, item.tail, tail_item)

    return item
