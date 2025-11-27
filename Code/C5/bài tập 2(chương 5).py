largest = None
smallest = None

while True:
    value = input("Enter a number: ")
    if value == "done":
        break
    try:
        number = float(value)
    except:
        print("Invalid input")
        continue

    if largest is None or number > largest:
        largest = number
    if smallest is None or number < smallest:
        smallest = number

print("Maximum is", largest)
print("Minimum is", smallest)