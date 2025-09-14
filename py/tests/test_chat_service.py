from core.chat_service import handle_message
from infra.inmemory_history import InMemoryHistory
import pytest


@pytest.fixture
def history():
    return InMemoryHistory()


@pytest.fixture
def thread_id():
    return "test-thread"


def test_handle_message_default(history, thread_id):
    got = handle_message({}, history=history, thread_id=thread_id)
    assert got.message == "Hello, world!"


def test_handle_message_name(history, thread_id):
    got = handle_message({"name": "Blaine"}, history=history, thread_id=thread_id)
    assert got.message == "Hello, Blaine!"
