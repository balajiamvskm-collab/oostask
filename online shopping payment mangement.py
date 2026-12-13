from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass

    def display_message(self):
        print("Payment Processing Started")


class UPI(Payment):
    def process_payment(self, amount):
        return amount + (amount * 2 / 100)


class CreditCard(Payment):
    def process_payment(self, amount):
        return amount + (amount * 5 / 100)


class NetBanking(Payment):
    def process_payment(self, amount):
        return amount


amount = 1000

upi = UPI()
credit_card = CreditCard()
net_banking = NetBanking()
payment_mode=input("Enter the payment mode(upi,netbanking,creditcard):")
if payment_mode.lower()== "upi":
    upi.display_message()
    final_amount = upi.process_payment(amount)
    print("UPI final amount:", final_amount)
elif payment_mode.lower() == "creditcard":
    credit_card.display_message()
    final_amount=credit_card.process_payment(amount)
    print("Credit card final amount",final_amount)
elif payment_mode.lower()== "netbanking":
    net_banking.display_message()
    final_amount=net_banking.process_payment(amount)
    print("net banking fianl amount",final_amount)
else:
    print("enter a valid method")
