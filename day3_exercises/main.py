# Import function from utils

from utils import add_tax


price = 1000


final_price = add_tax(price)


print("Price with tax:", final_price)