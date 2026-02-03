"""Diagram Drop Library - Handles element drop operations onto diagrams."""

from diagram_drop.core import (
    Base,
    Diagram,
    Element,
    Presentation,
    ConnectionInfo,
)
from diagram_drop.uml import (
    Lifeline,
    Message,
    MessageOccurrenceSpecification,
    LifelineItem,
    MessageItem,
)
from diagram_drop.drop import drop, drop_relationship, diagram_has_presentation

__all__ = [
    "Base",
    "Diagram",
    "Element",
    "Presentation",
    "ConnectionInfo",
    "Lifeline",
    "Message",
    "MessageOccurrenceSpecification",
    "LifelineItem",
    "MessageItem",
    "drop",
    "drop_relationship",
    "diagram_has_presentation",
]
