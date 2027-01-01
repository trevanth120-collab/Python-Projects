
MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "milk": 0,
            "coffee": 18
        },
        "cost": 50
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24
        },
        "cost": 100
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24
        },
        "cost": 120
    }
}

resources = {
    "water": 1000,
    "milk": 500,
    "coffee": 200,
    "money": 0
}


def show_report():
    print("\n===== MACHINE REPORT =====")
    print(f"Water: {resources['water']} ml")
    print(f"Milk: {resources['milk']} ml")
    print(f"Coffee: {resources['coffee']} g")
    print(f"Money: Rs. {resources['money']}")


def check_resources(drink):
    ingredients = MENU[drink]["ingredients"]

    for item in ingredients:
        if ingredients[item] > resources[item]:
            print(f"Sorry, not enough {item}.")
            return False

    return True


def process_coins():
    print("\nPlease insert coins.")

    rupees_10 = int(input("How many Rs. 10 coins? "))
    rupees_5 = int(input("How many Rs. 5 coins? "))
    rupees_2 = int(input("How many Rs. 2 coins? "))
    rupees_1 = int(input("How many Rs. 1 coins? "))

    total = (rupees_10 * 10) + (rupees_5 * 5) + \
            (rupees_2 * 2) + rupees_1

    return total


def make_coffee(drink):
    ingredients = MENU[drink]["ingredients"]

    for item in ingredients:
        resources[item] -= ingredients[item]

    resources["money"] += MENU[drink]["cost"]

    print(f"\nHere is your {drink}. Enjoy! ☕")


def coffee_machine():
    machine_on = True

    print("===== COFFEE MACHINE =====")

    while machine_on:
        choice = input(
            "\nWhat would you like? (espresso/latte/cappuccino): "
        ).lower()

        if choice == "off":
            print("Coffee machine shutting down.")
            machine_on = False

        elif choice == "report":
            show_report()

        elif choice in MENU:

            if check_resources(choice):

                price = MENU[choice]["cost"]
                print(f"Your {choice} costs Rs. {price}.")

                payment = process_coins()

                if payment >= price:
                    change = payment - price

                    if change > 0:
                        print(f"Here is your change: Rs. {change}")

                    make_coffee(choice)

                else:
                    print("Sorry, that's not enough money.")
                    print("Your money has been refunded.")

        else:
            print("Invalid selection. Please try again.")


coffee_machine()
