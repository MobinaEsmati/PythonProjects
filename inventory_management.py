inventory = {
    "laptop": 5,
    "mobile": 10,
    "headphone": 20,
    "keyboard": 8
}
print(inventory)

inventory["mouse"] = 15
del inventory["keyboard"]
inventory["laptop"] = 7
print(inventory)

product_name = input("Product name: ")

if product_name in inventory:
    print("Exists")
    print(inventory[product_name])
else:
    print("Does not exist")