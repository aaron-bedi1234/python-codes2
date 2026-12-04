items = ["pencil","eraser","notebook","shapener","glue"]
stock= [12,0,8,5,3]

inventory={item: count for item, count in zip(items,stock)}
print("full invntory",inventory)

instock=[item for item in items if inventory[item]>0]
print("item in stock",instock)

chosen=input("what do you want to buy")

if chosen not in inventory or inventory[chosen]==0:
    print(chosen,"its out of stock closing down now")
    exit()

prices=[10,5,40,15,20]
markup=int(input("enter the markup amount to add to every price "))
markedup=list(map(lambda p: p+markup,prices))
print("marked up prices:",markedup)
itemindex=items.index(chosen)
price=markedup[itemindex]
print("price of",chosen,"after markup",price)
inventory[chosen]=inventory[chosen]-1
print(chosen,"purchased remaining stock",inventory[chosen])
