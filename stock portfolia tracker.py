d={
    "APL" : 180,
    "TSLA":250,
    "INFOSYS":100,
    "TESLA":50,
    
}

total=0

n=int(input("enter the number of stocks"))

for i in range(n):
    stock_name=input("enter the name of stock").upper()
    stock_quantity=int(input("enter the stock quantity"))
    total = total + d[stock_name]*stock_quantity

print(f"total investment={total}")

file=open("investment.txt","w")
file.write(f"total investment={total}")
file.close()
