from abc import ABC, abstractmethod

# Интерфейс изображения
class Image(ABC):
    @abstractmethod
    def display(self):
        pass

class RealImage(Image):
    def __init__(self, filename):
        self.filename = filename
        self.load_from_disk()

    def load_from_disk(self):
        print(f"Загрузка изображения {self.filename}")

    def display(self):
        print(f"Отображение изображения {self.filename}")

class ProxyImage(Image):
    def __init__(self, filename):
        self.filename = filename
        self.real_image = None

    def display(self):
        if self.real_image is None:
            self.real_image = RealImage(self.filename)
        self.real_image.display()


def test_proxy():
    print("4. Прокси (Proxy)")

    image1 = ProxyImage("photo1.jpg")
    image2 = ProxyImage("photo2.jpg")

    image1.display()  # Загружается здесь
    image1.display()  # Уже загружено
    image2.display()  # Загружается здесь