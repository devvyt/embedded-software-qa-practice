import pytest
import pyvisa
from drivers.sim_driver import DeviceOne


@pytest.fixture(scope="session")
def manager():
    manager = pyvisa.ResourceManager("@sim")
    yield manager
    manager.close()


@pytest.fixture(scope="module")
def device_one_connection(manager):
    resource = manager.open_resource(
        "USB0::0x1111::0x2222::0x1234::0::INSTR",
        read_termination="\n",
        write_termination="\n",
    )
    yield DeviceOne(resource)
    resource.close()


@pytest.fixture(scope="function")
def device_one(device_one_connection):
    device_one_connection.reset()
    return device_one_connection
