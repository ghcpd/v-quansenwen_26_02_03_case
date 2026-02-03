"""Test configuration and fixtures."""

import pytest
from diagram_drop.core import Diagram
from diagram_drop.uml import Lifeline, Message, MessageItem


@pytest.fixture
def diagram():
    """Create a fresh diagram for testing."""
    return Diagram()
