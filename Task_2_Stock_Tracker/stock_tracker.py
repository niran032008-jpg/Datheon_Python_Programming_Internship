
# Stock Portfolio Performance Tracker

# Function to calculate stock performance
def calculate_stock_performance(stock_name, purchase_price, current_price, quantity):

    # Calculate total investment
    total_investment = purchase_price * quantity

    # Calculate current portfolio value
    current_value = current_price * quantity

    # Calculate profit or loss
    profit_or_loss = current_value - total_investment

    # Calculate percentage
    percentage = (profit_or_loss / total_investment) * 100

    # Display stock details
    print("\n------ STOCK PORTFOLIO REPORT ------")

    print("Stock Name:", stock_name)
    print("Purchase Price: Rs.", purchase_price)
    print("Current Price: Rs.", current_price)
    print("Quantity:", quantity)

    print("Total Investment: Rs.", total_investment)
    print("Current Value: Rs.", current_value)

    if profit_or_loss > 0:
        print("Profit: Rs.", round(profit_or_loss, 2))
    elif profit_or_loss < 0:
        print("Loss: Rs.", round(abs(profit_or_loss), 2))
    else:
        print("No Profit No Loss")

    print("Percentage:", round(percentage, 2), "%")

    print("------------------------------------")


# Main program
print("WELCOME TO STOCK PORTFOLIO TRACKER")

stock_name = input("Enter Stock Name: ")

purchase_price = float(input("Enter Purchase Price: "))

current_price = float(input("Enter Current Price: "))

quantity = int(input("Enter Number of Shares: "))


# Input validation
if purchase_price <= 0 or current_price <= 0 or quantity <= 0:
    print("Invalid Input! Enter positive values only.")

else:
    calculate_stock_performance(
        stock_name,
        purchase_price,
        current_price,
        quantity
    )

print("\nThank you for using Stock Portfolio Tracker!")

