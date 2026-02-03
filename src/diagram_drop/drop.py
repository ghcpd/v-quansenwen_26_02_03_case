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
    """
    return next((p for p in element.presentation if p.diagram is diagram), None)


@drop.register
def drop_message(element: Message, diagram: Diagram, x: float, y: float) -> Presentation | None:
    """Drop a Message element onto a diagram.
    
    Messages require both sendEvent and receiveEvent to be MessageOccurrenceSpecifications.
    """
    # allow partial connections: sendEvent or receiveEvent may be None
    send = element.sendEvent if isinstance(element.sendEvent, MessageOccurrenceSpecification) else None
    receive = element.receiveEvent if isinstance(element.receiveEvent, MessageOccurrenceSpecification) else None
    return drop_relationship(
        element, send.covered if send else None, receive.covered if receive else None, diagram, x, y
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
    
    Ends with presentations on the diagram will be connected; missing ends are allowed.
    """
    item_class = get_diagram_item(type(element))
    if not item_class:
        return None

    head_item = diagram_has_presentation(diagram, head_element) if head_element else None
    tail_item = diagram_has_presentation(diagram, tail_element) if tail_element else None
    # require at least one end to be present
    if not head_item and not tail_item:
        return None

    item = diagram.create(item_class)
    assert item

    item.matrix.translate(x, y)
    item.subject = element

    if head_item:
        connect(item, item.head, head_item)
    if tail_item:
        connect(item, item.tail, tail_item)

    return item
