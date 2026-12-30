
stock_prices = {
    "TCS": 3500,
    "INFOSYS": 1500,
    "WIPRO": 500,
    "RELIANCE": 2900,
    "HDFC": 1700
}

portfolio = []

print("Welcome to Stock Portfolio Tracker!")

while True:

    print("\n----- STOCK PORTFOLIO MENU -----")
    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Calculate Total Investment")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        print("\nAvailable Stocks:")

        for stock, price in stock_prices.items():
            print(stock, "- Rs.", price)

        stock_name = input("\nEnter stock name: ").strip().upper()

        if stock_name in stock_prices:

            try:
                quantity = int(input("Enter number of shares: "))

                if quantity > 0:

                    price = stock_prices[stock_name]

                    stock = {
                        "name": stock_name,
                        "quantity": quantity,
                        "price": price
                    }

                    portfolio.append(stock)

                    print("Stock added successfully!")

                else:
                    print("Quantity must be greater than zero!")

            except ValueError:
                print("Please enter a valid quantity!")

        else:
            print("Stock not found! Please enter a valid stock name.")

    elif choice == "2":

        if len(portfolio) == 0:

            print("Your portfolio is empty!")

        else:

            print("\n----- YOUR STOCK PORTFOLIO -----")

            for stock in portfolio:

                total = stock["quantity"] * stock["price"]

                print("Stock Name:", stock["name"])
                print("Quantity:", stock["quantity"])
                print("Price per Share: Rs.", stock["price"])
                print("Total Value: Rs.", total)
                print("--------------------------")

    elif choice == "3":

        if len(portfolio) == 0:

            print("Your portfolio is empty!")

        else:

            total_investment = 0

            for stock in portfolio:

                investment = stock["quantity"] * stock["price"]

                total_investment = total_investment + investment

            print("\nTotal Investment: Rs.", total_investment)

    elif choice == "4":

        print("Thank you for using Stock Portfolio Tracker!")
        print("Have a nice day!")

        break

    else:

        print("Invalid choice! Please enter 1, 2, 3 or 4.")
