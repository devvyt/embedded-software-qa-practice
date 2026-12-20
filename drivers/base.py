from pyvisa.resources import MessageBasedResource


class BaseDriver:
    def __init__(self, resource: MessageBasedResource):
        self._res = resource

    def raw_query(self, command: str) -> str:
        return self._res.query(command)

    def raw_write(self, command: str) -> None:
        self._res.write(command)

    def reset_command(self) -> None:
        self.raw_write("*RST")
