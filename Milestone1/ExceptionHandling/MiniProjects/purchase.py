try:
    filename = input("Enter file name: ")

    file = open(filename, "r")

    lines = file.readlines()
    file.close()

    total_items = len(lines)
    total_amount = 0
    discount = 0

    for i in range(total_items):
        item, price = lines[i].split()
        price = float(price)

        total_amount += price

        # Every 3rd item is free
        if (i + 1) % 3 == 0:
            discount += price

    free_items = total_items // 3
    purchased_items = total_items - free_items
    final_amount = total_amount - discount

    print("Purchased Items :", purchased_items)
    print("Free Items      :", free_items)
    print("Total Amount    :", total_amount)
    print("Discount Amount :", discount)
    print("Final Amount    :", final_amount)

except FileNotFoundError:
    print("Error: File not found.")

except ValueError:
    print("Error: Invalid data in file.")

except Exception as e:
    print("Error:", e)