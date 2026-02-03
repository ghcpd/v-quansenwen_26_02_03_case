"""UML-specific elements for the diagram drop library."""

from __future__ import annotations
from diagram_drop.core import Element, Presentation, Diagram


class Lifeline(Element):
    """UML Lifeline element representing a participant in an interaction."""
    pass


class MessageOccurrenceSpecification(Element):
    """UML MessageOccurrenceSpecification representing a message event on a lifeline."""

    def __init__(self):
        super().__init__()
        self._covered: Lifeline | None = None

    @property
    def covered(self) -> Lifeline | None:
        return self._covered

    @covered.setter
    def covered(self, value: Lifeline | None) -> None:
        self._covered = value


class Message(Element):
    """UML Message element representing a communication between lifelines."""

    def __init__(self):
        super().__init__()
        self._sendEvent: MessageOccurrenceSpecification | None = None
        self._receiveEvent: MessageOccurrenceSpecification | None = None

    @property
    def sendEvent(self) -> MessageOccurrenceSpecification | None:
        return self._sendEvent

    @sendEvent.setter
    def sendEvent(self, value: MessageOccurrenceSpecification | None) -> None:
        self._sendEvent = value

    @property
    def receiveEvent(self) -> MessageOccurrenceSpecification | None:
        return self._receiveEvent

    @receiveEvent.setter
    def receiveEvent(self, value: MessageOccurrenceSpecification | None) -> None:
        self._receiveEvent = value


class LifelineItem(Presentation):
    """Visual representation of a Lifeline on a diagram."""
    pass


class MessageItem(Presentation):
    """Visual representation of a Message on a diagram."""
    pass


# Registry for element types to presentation types
_element_to_item_map: dict[type[Element], type[Presentation]] = {
    Lifeline: LifelineItem,
    Message: MessageItem,
}


def get_diagram_item(element_cls: type[Element]) -> type[Presentation] | None:
    """Get the presentation type for an element type."""
    return _element_to_item_map.get(element_cls)


def connect_lifelines(
    line: MessageItem, 
    send: LifelineItem | None = None, 
    received: LifelineItem | None = None
) -> None:
    """Connect a message item to lifeline items and set up the message subject.
    
    This creates the Message and MessageOccurrenceSpecification elements.
    """
    if not line.subject:
        message = Message()
        line.subject = message
    else:
        message = line.subject
    
    if send and send.subject:
        if not message.sendEvent:
            event = MessageOccurrenceSpecification()
            event.covered = send.subject
            message.sendEvent = event

    if received and received.subject:
        if not message.receiveEvent:
            event = MessageOccurrenceSpecification()
            event.covered = received.subject
            message.receiveEvent = event
