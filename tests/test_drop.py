"""Tests for the drop functionality."""

from diagram_drop import (
    drop,
    Diagram,
    Lifeline,
    Message,
    MessageItem,
)
from diagram_drop.uml import connect_lifelines


def test_drop_lifeline(diagram):
    """Test dropping a lifeline onto a diagram creates a presentation."""
    lifeline = Lifeline()

    drop(lifeline, diagram, 0, 0)

    assert lifeline.presentation
    assert lifeline.presentation[0] in diagram.ownedPresentation


def test_drop_message(diagram):
    """Test dropping a message with both ends connected."""
    a = Lifeline()
    b = Lifeline()

    a_item = drop(a, diagram, 0, 0)
    b_item = drop(b, diagram, 100, 0)
    msg_item = diagram.create(MessageItem)
    connect_lifelines(msg_item, a_item, b_item)
    message = msg_item.subject

    item = drop(message, diagram, 50, 50)

    assert item
    assert diagram.connections.get_connection(item.head).connected is a.presentation[0]
    assert diagram.connections.get_connection(item.tail).connected is b.presentation[0]


def test_drop_message_send_connected(diagram):
    """Test dropping a message with only the send end connected."""
    a = Lifeline()

    a_item = drop(a, diagram, 0, 0)
    msg_item = diagram.create(MessageItem)
    connect_lifelines(msg_item, send=a_item, received=None)
    message = msg_item.subject

    item = drop(message, diagram, 50, 50)

    assert item
    assert diagram.connections.get_connection(item.head).connected is a.presentation[0]
    assert not diagram.connections.get_connection(item.tail)


def test_drop_message_received_connected(diagram):
    """Test dropping a message with only the receive end connected."""
    b = Lifeline()

    b_item = drop(b, diagram, 0, 0)
    msg_item = diagram.create(MessageItem)
    connect_lifelines(msg_item, send=None, received=b_item)
    message = msg_item.subject

    item = drop(message, diagram, 50, 50)

    assert item
    assert not diagram.connections.get_connection(item.head)
    assert diagram.connections.get_connection(item.tail).connected is b.presentation[0]
