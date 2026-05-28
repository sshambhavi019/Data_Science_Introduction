from abc import ABC, abstractmethod


# Abstract Base Class
class Beverage(ABC):

    @abstractmethod
    def show_recipe(self):
        pass

    @abstractmethod
    def display(self):
        pass


# Latte Class
class LatteCoffee(Beverage):

    def show_recipe(self):
        print("\nIngredients -> Espresso + Milk + Foam")

    def display(self):
        print(r"""
========================
       LATTE ☕
========================
   ( (
    ) )
  ........
  |      |
  |      |
   \____/
""")


# Mocha Class
class ChocoMocha(Beverage):

    def show_recipe(self):
        print("\nIngredients -> Chocolate + Espresso + Milk")

    def display(self):
        print(r"""
========================
       MOCHA ☕
========================
   {~~~~}
   |    |
   |    |
   |____|
""")


# Mazza Class
class ColdMazza(Beverage):

    def show_recipe(self):
        print("\nIngredients -> Cold Coffee + Ice + Chocolate")

    def display(self):
        print(r"""
========================
       MAZZA 🥤
========================
    ______
   |      |
   |MAZZA |
   |______|
""")


# Coffee Machine Class
class CafeMachine:

    def make_drink(self, item):
        item.display()
        item.show_recipe()
        print("\n>>> Your drink is served! Enjoy 😄\n")


# Main Program
coffee_shop = CafeMachine()

while True:

    print("\n========== CAFE MENU ==========")
    print("1. Latte")
    print("2. Mocha")
    print("3. Mazza")
    print("4. Quit")

    option = input("\nSelect your drink: ").strip()

    if option == "1":
        coffee_shop.make_drink(LatteCoffee())

    elif option == "2":
        coffee_shop.make_drink(ChocoMocha())

    elif option == "3":
        coffee_shop.make_drink(ColdMazza())

    elif option == "4":
        print("\nCafe Closed ☕")
        break

    else:
        print("\nInvalid choice! Please try again.")