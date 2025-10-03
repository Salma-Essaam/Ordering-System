print("" * 50)
print("Welcome to Burgers Order Application!")
print("-" * 50)

menu = {"beef burger": 5.99, "chicken burger": 4.99, "Salad": 3.99, "Fries": 2.99, "Drink": 1.99}
cart = []


# Function to calculate the total price with 14% tax
def calculate_total(cart):
    total = 0
    for item in cart:
        total += menu[item]
        total_with_tax = total * 1.14
    return total_with_tax


# start screen
while True:
    print("\n[1] Start Order")
    print("[2] Contact Us")
    print("[0] Exit")
    option1 = input("Please select an option: ")

    if option1 == '0':
            print('Exiting.')
            break

    if option1 == '2':
        print('\nOur restaurant\'s information\n.Phone: +02 4256978\n.Address: nasr city')

    elif option1 == '1':
        while True:
            print("\n[1] Beef Burger")
            print("[2] Chicken Burger")
            print("[3] Others")
            print("[0] Go Back")
            option2 = input("Please select an option: ")

            # Go to main menu
            if option2 == '0':
                break

            # Beef Burger
            if option2 == '1':
                sandwiches = ["Beef Burger"]
                print("\n- Beef Burger - $5.99")
                print("\n[1] Add to Cart")
                print("[2] Go Back")
                option3 = input("Please select an option: ")
                if option3 == '1':
                    cart.append("beef burger")
                    print("\nBeef Burger added to Cart!")
                    print("[0] Go Back to Menu")
                    print("[1] Keep Ordering")
                    print("[2] Go to Cart")
                    option4 = input("Please select an option: ")

                    if option4 == '0':
                        break
                    elif option4 == '1':
                        continue
                    elif option4 == '2':
                        print("\nYour Cart:", cart)
                        print("Total: $%.2f" % calculate_total(cart))
                        print("[0] Go Back to Menu")
                        option5 = input("Please select an option: ")

                        if option5 == '0':
                            continue
                           

            # Chicken Burger
            elif option2 == '2':
                sandwiches = ["Chicken Burger"]
                print("\n- Chicken Burger - $4.99")
                print("\n[1] Add to Cart")
                print("[2] Go Back")
                option3 = input("Please select an option: ")

                if option3 == '1':
                    cart.append("chicken burger")
                    print("\nChicken Burger added to Cart!")
                    print("[0] Go Back to Menu")
                    print("[1] Keep Ordering")
                    print("[2] Go to Cart")
                    option4 = input("Please select an option: ")

                    if option4 == '0':
                        break
                    elif option4 == '1':
                        continue
                    elif option4 == '2':
                        print("\nYour Cart:", cart)
                        print("Total: $%.2f" % calculate_total(cart))
                        print("[0] Go Back to Menu")
                        option5 = input("Please select an option: ")

                        if option5 == '0':
                            continue

            # Others
            elif option2 == '3':
                print("\n[1] Salad - $3.99")
                print("[2] Fries - $2.99")
                print("[3] Drink - $1.99")
                print("[0] Go Back")
                option3 = input("Please select an option: ")

                # Salad
                if option3 == '1':
                    sandwiches = ["Salad"]
                    print("\n- Salad - $3.99")
                    print("\n[1] Add to Cart")
                    print("[2] Go Back")
                    option4 = input("Please select an option: ")

                    if option4 == '1':
                        cart.append("salad")
                        print("\nSalad added to Cart!")
                        print("[0] Go Back to Menu")
                        print("[1] Keep Ordering")
                        print("[2] Go to Cart")
                        option5 = input("Please select an option: ")

                        if option5 == '0':
                            break
                        elif option5 == '1':
                            continue
                        elif option5 == '2':
                            print("\nYour Cart:", cart)
                            print("Total: $%.2f" % calculate_total(cart))
                            print("[0] Go Back to Menu")
                            option6 = input("Please select an option: ")

                            if option6 == '0':
                                continue

                # Fries
                elif option3 == '2':
                    sandwiches = ["Fries"]
                    print("\n- Fries - $2.99")
                    print("\n[1] Add to Cart")
                    print("[2] Go Back")
                    option4 = input("Please select an option: ")

                    if option4 == '1':
                        cart.append("Fries")
                        print("\nFries added to Cart!")
                        print("[0] Go Back to Menu")
                        print("[1] Keep Ordering")
                        print("[2] Go to Cart")
                        option5 = input("Please select an option: ")

                        if option5 == '0':
                            break
                        elif option5 == '1':
                            continue
                        elif option5 == '2':
                            print("\nYour Cart:", cart)
                            print("Total: $%.2f" % calculate_total(cart))
                            print("[0] Go Back to Menu")
                            option6 = input("Please select an option: ")

                            if option6 == '0':
                                continue

                # Drink
                elif option3 == '3':
                    sandwiches = ["Drink"]
                    print("\n- Drink - $1.99")
                    print("\n[1] Add to Cart")
                    print("[2] Go Back")
                    option4 = input("Please select an option: ")

                    if option4 == '1':
                        cart.append("Drink")
                        print("\nDrink added to Cart!")
                        print("[0] Go Back to Menu")
                        print("[1] Keep Ordering")
                        print("[2] Go to Cart")
                        option5 = input("Please select an option: ")

                        if option5 == '0':
                            break
                        elif option5 == '1':
                            continue
                        elif option5 == '2':
                            print("\nYour Cart:", cart)
                            print("Total: $%.2f" % calculate_total(cart))
                            print("[0] Go Back to Menu")
                            option6 = input("Please select an option: ")

                            if option6 == '0':
                                continue

                elif option3 == '0':
                    continue
