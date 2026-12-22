price_per_notebook = 45
budget = 500

price_7_notebook = price_per_notebook*7
print("price of 7 notebooks :",price_7_notebook)

max_books = budget // price_per_notebook 
print("max no of notebooks which can be bought :",max_books)

rem_money = budget % price_per_notebook
print("remaining money after max books :",rem_money)