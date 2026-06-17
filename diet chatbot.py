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
# COMPOSITION (Helper Class)
# =========================
class DietTracker:

    def __init__(self):
        self.meals = []

    def add_meal(self, meal):
        self.meals.append(meal)

    def show_meals(self):
        return self.meals if self.meals else ["No meals logged"]


# =========================
# DIET BOT (INHERITANCE + POLYMORPHISM)
# =========================
class DietBot(BaseChatbot):

    def __init__(self, name, calories_limit=2000):
        super().__init__(name)

        # ENCAPSULATION
        self.__calories_limit = calories_limit
        self.__total_calories = 0

        # COMPOSITION
        self.tracker = DietTracker()

    # GETTER
    def get_calories(self):
        return self.__total_calories

    # BUSINESS METHODS
    def add_meal(self, food, calories):
        self.__total_calories += calories
        self.tracker.add_meal(f"{food} - {calories} kcal")
        return f"Added {food} ({calories} kcal)"

    def reset(self):
        self.__total_calories = 0
        self.tracker = DietTracker()
        return "Diet reset completed"

    def status(self):
        return f"Total Calories: {self.__total_calories} / {self.__calories_limit}"

    def meal_history(self):
        return "\n".join(self.tracker.show_meals())

    def suggestion(self):
        if self.__total_calories < self.__calories_limit:
            return "You are within limit. You can eat light healthy food."
        else:
            return "Calorie limit exceeded. Prefer fruits or water intake."

    # POLYMORPHISM
    def respond(self, message):
        parts = message.lower().split()

        if parts[0] == "add":
            if len(parts) >= 3:
                food = parts[1]
                try:
                    calories = int(parts[2])
                    return self.add_meal(food, calories)
                except ValueError:
                    return f"Error: '{parts[2]}' is not a valid number. Use: add <food> <calories>"
            return "Use: add <food> <calories>"

        elif parts[0] == "status":
            return self.status()

        elif parts[0] == "history":
            return self.meal_history()

        elif parts[0] == "suggest":
            return self.suggestion()

        elif parts[0] == "reset":
            return self.reset()

        elif parts[0] == "info":
            return f"Bot: {self.get_name()} | Diet Tracking Active"

        else:
            return "Commands: add <food> <calories> | status | history | suggest | reset | info"


# =========================
# OBJECT CREATION
# =========================
bot = DietBot("Smart Diet Assistant", 1800)

print("=== DIET BOT STARTED ===")

# =========================
# RUN LOOP
# =========================
while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("System Closed")
        break

    print(bot.greet())
    print(bot.respond(user_input))
    print(f"Status: {bot.status()}")
    print("-" * 50)