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
    
    Returns the presentation if found, None otherwise. Handles None input safely.
    """
    if element is None:
        return None
    return next((p for p in element.presentation if p.diagram is diagram), None)


@drop.register
def drop_message(element: Message, diagram: Diagram, x: float, y: float) -> Presentation | None:
    """Drop a Message element onto a diagram.

    Messages may have either or both of sendEvent and receiveEvent set to
    MessageOccurrenceSpecification. Only existing ends will be connected when
    the Message is dropped.
    """
    send_event = element.sendEvent
    recv_event = element.receiveEvent

    if send_event is not None and not isinstance(send_event, MessageOccurrenceSpecification):
        return None
    if recv_event is not None and not isinstance(recv_event, MessageOccurrenceSpecification):
        return None

    head = send_event.covered if send_event is not None else None
    tail = recv_event.covered if recv_event is not None else None

    return drop_relationship(element, head, tail, diagram, x, y)


def drop_relationship(
    element: Base,
    head_element: Base | None,
    tail_element: Base | None,
    diagram: Diagram,
    x: float,
    y: float,
) -> Presentation | None:
    """Drop a relationship element connecting head and tail elements.

    At least one end must have a presentation on the diagram for the drop to
    succeed. Only existing ends will be connected; missing ends are left
    unconnected.
    """
    item_class = get_diagram_item(type(element))
    if not item_class:
        return None

    head_item = diagram_has_presentation(diagram, head_element)
    tail_item = diagram_has_presentation(diagram, tail_element)
    # At least one end must be present on the diagram
    if head_item is None and tail_item is None:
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
