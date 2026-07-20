bill = int(input("Bill: "))
paid = int(input("Paid: "))

for x in range(1):
    if paid < 0:
        continue
    elif paid == bill:
        print("No due")
    elif paid > bill:
        pass
    else:
        break

def due_amount(bill, paid):
    return bill - paid

print("Due:", due_amount(bill, paid))
