from abc import ABC, abstractmethod

# =========================
# ABSTRACTION (Base Class)
# =========================
class BaseChatbot(ABC):

    def __init__(self, name):
        self.__name = name   # ENCAPSULATION

    def get_name(self):
        return self.__name

    def greet(self):
        return f"Hello! I am {self.__name}"

    @abstractmethod
    def respond(self, message):
        pass


# =========================
# SUPPORT CLASS (Composition - helper object)
# =========================
class TransactionManager:

    def __init__(self):
        self.history = []

    def add(self, msg):
        self.history.append(msg)

    def show(self):
        return self.history if self.history else ["No transactions"]


# =========================
# FINANCE BOT (INHERITANCE + POLYMORPHISM)
# =========================
class FinanceBot(BaseChatbot):

    def __init__(self, name, balance=0):
        super().__init__(name)

        # ENCAPSULATION
        self.__balance = balance

        # COMPOSITION (HAS-A relationship)
        self.transactions = TransactionManager()

    # ENCAPSULATION (getter)
    def get_balance(self):
        return self.__balance

    # BUSINESS METHODS
    def deposit(self, amount):
        self.__balance += amount
        self.transactions.add(f"Deposited ₹{amount}")
        return f"₹{amount} deposited"

    def withdraw(self, amount):
        if amount > self.__balance:
            return "Insufficient balance"
        self.__balance -= amount
        self.transactions.add(f"Withdraw ₹{amount}")
        return f"₹{amount} withdrawn"

    def balance_info(self):
        return f"Balance: ₹{self.__balance}"

    def history(self):
        return "\n".join(self.transactions.show())

    # POLYMORPHISM (same method, different behavior)
    def respond(self, message):
        parts = message.lower().split()

        if parts[0] == "balance":
            return self.balance_info()

        elif parts[0] == "deposit":
            return self.deposit(int(parts[1])) if len(parts) > 1 else "deposit <amount>"

        elif parts[0] == "withdraw":
            return self.withdraw(int(parts[1])) if len(parts) > 1 else "withdraw <amount>"

        elif parts[0] == "history":
            return self.history()

        elif parts[0] == "info":
            return f"Bot Name: {self.get_name()} | Balance System Active"

        else:
            return "Commands: balance | deposit <amt> | withdraw <amt> | history | info"


# =========================
# OBJECT (CLASS → OBJECT)
# =========================
bot = FinanceBot("Smart Finance Bot", 5000)

print("=== OOP FINANCE BOT STARTED ===")

# =========================
# RUN SYSTEM
# =========================
while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("System Closed")
        break

    # POLYMORPHISM IN ACTION
    print(bot.greet())
    print(bot.respond(user_input))
    print("-" * 50)
    
    
from abc import ABC, abstractmethod
# =========================
# ABSTRACTION (Base Class)
# =========================
class BaseChatbot(ABC):

    def __init__(self, name):
        self.__name = name   # ENCAPSULATION

    def get_name(self):
        return self.__name

    def greet(self):
        return f"Hello! I am {self.__name}"

    @abstractmethod
    def respond(self, message):
        pass
    
# =========================
# SUPPORT CLASS (Composition - helper object)
# =========================
class healthManager:

    def __init__(self):
        self.history = []

    def add(self, msg):
        self.history.append(msg)

    def show(self):
        return self.history if self.history else ["No healthreport"]