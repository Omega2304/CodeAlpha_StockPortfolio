stock_prices = {
    "AAPL": 180, 
    "TSLA": 250,
    "AMZN": 370,
    "GGLE": 967,
    "MSFT": 579,
}

def get_user_input():
    portfolio = {}

    while True:
        stock_name = input("Enter the stock symbol (or 'done' to finish): ").upper()
        if stock_name == 'DONE':
            break
        if stock_name in stock_prices:
            try:
                quantity = int(input(f"Enter the quantity of shares for {stock_name}: "))
                if quantity < 0:
                    print("Quantity cannot be negative. Please enter a valid number.")
                else:
                    portfolio[stock_name] = quantity
            except ValueError:
                print("Invalid input. Please enter a valid integer for quantity.")
        else:
            print("Stock not found..") 
    return portfolio       

def investment_calculation(portfolio):
    total_value = 0
    for stock, quantity in portfolio.items():
        total_value += stock_prices[stock] * quantity
    return total_value

def save_to_file(total_value):
    with open("portfolio_value.txt", "w") as file:
        file.write(f"Total Investment Value: ${total_value:.2f}\n")    

def main():
    print("Welcome to the Stock Portfolio Tracker!")
    portfolio = get_user_input()
    total_investment = investment_calculation(portfolio)
    print(f"Total Investment Value: ${total_investment:.2f}")
    
    save_option = input("Would you like to save the result to a file? (yes/no): ").lower()
    if save_option == 'yes':
        save_to_file(total_investment)
        print("The result has been saved to portfolio_value.txt.")

main()
