import pytest
import pyvisa


@pytest.fixture(scope="session")
def manager():
    manager = pyvisa.ResourceManager("@sim")
    yield manager
    manager.close()
