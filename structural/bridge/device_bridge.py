from abc import ABC, abstractmethod

class Device(ABC):
    @abstractmethod
    def is_enabled(self):
        pass

    @abstractmethod
    def enable(self):
        pass

    @abstractmethod
    def disable(self):
        pass

    @abstractmethod
    def get_volume(self):
        pass

    @abstractmethod
    def set_volume(self, percent):
        pass

class TV(Device):
    def __init__(self):
        self._on = False
        self._volume = 50

    def is_enabled(self):
        return self._on

    def enable(self):
        self._on = True
        print("TV включен")

    def disable(self):
        self._on = False
        print("TV выключен")

    def get_volume(self):
        return self._volume

    def set_volume(self, percent):
        self._volume = percent
        print(f"Громкость TV установлена на {percent}%")

class Radio(Device):
    def __init__(self):
        self._on = False
        self._volume = 30

    def is_enabled(self):
        return self._on

    def enable(self):
        self._on = True
        print("Radio включен")

    def disable(self):
        self._on = False
        print("Radio выключен")

    def get_volume(self):
        return self._volume

    def set_volume(self, percent):
        self._volume = percent
        print(f"Громкость Radio установлена на {percent}%")

class Remote:
    def __init__(self, device: Device):
        self.device = device

    def toggle_power(self):
        if self.device.is_enabled():
            self.device.disable()
        else:
            self.device.enable()

    def volume_down(self):
        self.device.set_volume(self.device.get_volume() - 10)

    def volume_up(self):
        self.device.set_volume(self.device.get_volume() + 10)

class AdvancedRemote(Remote):
    def mute(self):
        self.device.set_volume(0)
        print("Режим mute включен")


def test_bridge():
    print("\n5. Мост (Bridge)")


    tv = TV()
    remote = Remote(tv)
    remote.toggle_power()  # Включаем TV
    remote.volume_up()
    remote.volume_up()
    print()
    radio = Radio()
    advanced_remote = AdvancedRemote(radio)
    advanced_remote.toggle_power()  # Включаем Radio
    advanced_remote.volume_up()
    advanced_remote.mute()