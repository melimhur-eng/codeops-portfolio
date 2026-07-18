# Function to add tax

def add_tax(price, rate=0.15):

    tax = price * rate

    total_price = price + tax

    return total_price