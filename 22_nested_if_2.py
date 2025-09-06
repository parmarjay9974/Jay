purchase_price = int(input("enter product purchase price"))
sales_price = int(input("enter product sales price"))
difference = sales_price - purchase_price
if difference == 0:
    print("no profit no loss")
else:
    if difference>0:
        print("profit is",difference)
        print("you have done good job")
        print("you can become a business man")

    if difference<0:
        print("loss is",difference)
        print("you need to develope business skill")
        print("or you can do job")

print("good bye...!")