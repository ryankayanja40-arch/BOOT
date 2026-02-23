
price = 6700
change =10000 - price 
coin1000 = change // 1000
change %= 1000
coin500 = change // 500
change %= 500
coin200 = change // 200
change %= 200
coin100 = change // 100

print(f"The price of youritem is {6700}")
print("Here's the change that uses")
print(f"1000 shillings:{coin1000}")
print("500 shillings:{coin500}")
print(f"200 shillings: {coin200}")
print(f"100 shillings: {coin100}")