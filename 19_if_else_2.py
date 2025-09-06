first_product_price = int(input("enter 1st product's price"))
first_product_weight = int(input("enter 1st product's weight(gram)"))

second_product_price = int(input("enter second product's price"))
second_product_weight = int(input("enter second product's weight(grams)"))

ppg1 = first_product_price / first_product_weight
ppg2 = second_product_price / second_product_weight

print("first product price per gram",ppg1)
print("second product price per gram",ppg2)

if ppg1<ppg2:
    print("first product is cheaper")
else:
    print("second product is cheper")