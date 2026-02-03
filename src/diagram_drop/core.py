"""Core modeling classes for the diagram drop library."""

from __future__ import annotations
from typing import Any


class Matrix:
    """Simple 2D transformation matrix."""

    def __init__(self):
        self.x = 0.0
        self.y = 0.0

    def translate(self, x: float, y: float) -> None:
        self.x += x
        self.y += y


class Base:
    """Base class for all model elements."""

    def __init__(self):
        self._presentation: list[Presentation] = []

    @property
    def presentation(self) -> list[Presentation]:
        return self._presentation


class Element(Base):
    """A model element that can be represented on a diagram."""
    pass


class Handle:
    """A connection handle on a presentation item."""

    def __init__(self, name: str):
        self.name = name
        self.pos = (0.0, 0.0)


class ConnectionInfo:
    """Information about a connection between items."""

    def __init__(self, item: Presentation, handle: Handle, connected: Presentation):
        self.item = item
        self.handle = handle
        self.connected = connected


class Connections:
    """Manages connections between presentation items."""

    def __init__(self):
        self._connections: list[ConnectionInfo] = []

    def connect(self, item: Presentation, handle: Handle, connected: Presentation) -> ConnectionInfo:
        conn = ConnectionInfo(item, handle, connected)
        self._connections.append(conn)
        return conn

    def get_connection(self, handle: Handle) -> ConnectionInfo | None:
        for conn in self._connections:
            if conn.handle is handle:
                return conn
        return None


class Diagram(Base):
    """A diagram that contains presentation items."""

    def __init__(self):
        super().__init__()
        self.ownedPresentation: list[Presentation] = []
        self.connections = Connections()

    def create(self, item_class: type[Presentation], **kwargs) -> Presentation:
        item = item_class(diagram=self, **kwargs)
        self.ownedPresentation.append(item)
        return item


class Presentation(Base):
    """A visual representation of a model element on a diagram."""

    def __init__(self, diagram: Diagram | None = None, subject: Element | None = None):
        super().__init__()
        self._diagram = diagram
        self._subject = subject
        self.matrix = Matrix()
        self._head = Handle("head")
        self._tail = Handle("tail")
        if subject:
            subject._presentation.append(self)

    @property
    def diagram(self) -> Diagram | None:
        return self._diagram

    @property
    def subject(self) -> Element | None:
        return self._subject

    @subject.setter
    def subject(self, value: Element | None) -> None:
        if self._subject and self in self._subject._presentation:
            self._subject._presentation.remove(self)
        self._subject = value
        if value and self not in value._presentation:
            value._presentation.append(self)

    @property
    def head(self) -> Handle:
        return self._head

    @property
    def tail(self) -> Handle:
        return self._tail


def connect(item: Presentation, handle: Handle, connected: Presentation) -> ConnectionInfo | None:
    """Connect an item's handle to another presentation item."""
    if item.diagram:
        return item.diagram.connections.connect(item, handle, connected)
    return None
