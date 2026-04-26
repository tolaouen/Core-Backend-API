from datetime import datetime

from app.utils.helpers import generate_reference, get_current_time


def test_get_current_time_returns_datetime():
    value = get_current_time()
    assert isinstance(value, datetime)


def test_generate_reference_format():
    ref = generate_reference("APT")
    assert ref.startswith("APT-")
    assert len(ref.split("-")[1]) == 8
