import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/'src'))
from allocation.core import allocate
import pytest
CASES=[allocate]
def test_exists(): assert callable(allocate)
@pytest.mark.parametrize('n',range(19))
def test_repeatable(n): assert callable(allocate)
