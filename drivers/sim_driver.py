from typing import Any
from drivers.base import BaseDriver


class DeviceOne(BaseDriver):
    def get_idn(self) -> str:
        return self.raw_query("?IDN")

    def calibrate(self) -> str:
        return self.raw_query("!CAL")

    def reset(self) -> None:
        self.reset_command()
        self.set_frequency(100.0)
        self.set_amplitude(1.0)
        self.set_offset(0.0)
        self.set_output_enabled(0)
        self.set_waveform(0)

    def get_frequency(self) -> float:
        return float(self.raw_query("?FREQ"))

    def set_frequency(self, hertz: Any) -> str:
        return self.raw_query(f"!FREQ {hertz}")

    def get_amplitude(self) -> float:
        return float(self.raw_query("?AMP"))
    
    def set_amplitude(self, volts: Any) -> str:
        return self.raw_query(f"!AMP {volts}")

    def get_offset(self) -> float:
        return float(self.raw_query("?OFF"))
    
    def set_offset(self, volts: Any) -> str:
        return self.raw_query(f"!OFF {volts}")

    def get_output_enabled(self) -> int:
        return int(self.raw_query("?OUT"))
    
    def set_output_enabled(self, state: Any) -> str:
        return self.raw_query(f"!OUT {state}")

    def get_waveform(self) -> int:
        return int(self.raw_query("?WVF"))
    
    def set_waveform(self, mode: Any) -> str:
        return self.raw_query(f"!WVF {mode}")


    
