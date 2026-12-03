import matplotlib.pyplot as plt
stock = {"Chocolates": 50, "Cookies": 28, "Butter": 40, "Eggs": 19, "Milk": 40, "Sugar": 26}

def sell(title, count):
    if count > stock[title]:
        print("Not enough stock")
    else:
        stock[title] = stock[title] - count

for title in stock:
    count = int(input(f"How many {title} do you want?: "))
    sell(title, count)

for key, value in stock.items():
    print(f"{key}: {value}")


plt.title("Stock after selling items")
plt.bar(stock.keys(), stock.values())
plt.xlabel("Items")
plt.ylabel("Stock")
plt.show()    
