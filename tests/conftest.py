import pytest
from unittest.mock import Mock

from burger import Burger
from tests import data


@pytest.fixture
def burger():
    return Burger()


@pytest.fixture
def bun():
    b = Mock()
    b.get_name.return_value = data.BUN_NAME
    b.get_price.return_value = float(data.BUN_PRICE)
    return b
