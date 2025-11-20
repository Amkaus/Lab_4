from abc import ABC, abstractmethod

# Интерфейс стратегии
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

# Конкретные стратегии
class CreditCardPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Оплата {amount} руб. кредитной картой"

class PayPalPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Оплата {amount} руб. через PayPal"

class BitcoinPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Оплата {amount} руб. биткоинами"

class ShoppingCart:
    def __init__(self):
        self.items = []
        self.payment_strategy = None

    def add_item(self, item, price):
        self.items.append((item, price))

    def set_payment_strategy(self, strategy: PaymentStrategy):
        self.payment_strategy = strategy

    def checkout(self):
        if not self.payment_strategy:
            return "Не выбран способ оплаты"

        total = sum(price for _, price in self.items)
        result = self.payment_strategy.pay(total)
        self.items = []
        return result

def test_strategy():
    print("1. Стратегия (Strategy)")
    cart = ShoppingCart()
    cart.add_item("Ноутбук", 50000)
    cart.add_item("Мышь", 1500)

    # Оплата кредитной картой
    cart.set_payment_strategy(CreditCardPayment())
    print(cart.checkout())

    # Оплата через PayPal
    cart.add_item("Клавиатура", 3000)
    cart.set_payment_strategy(PayPalPayment())
    print(cart.checkout())

    # Оплата биткоинами
    cart.add_item("Монитор", 20000)
    cart.set_payment_strategy(BitcoinPayment())
    print(cart.checkout())