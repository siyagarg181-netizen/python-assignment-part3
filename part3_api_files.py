import requests

# ---------------- API FETCH ----------------
url = "https://dummyjson.com/products?limit=5"

response = requests.get(url)
data = response.json()

print("\n--- API DATA ---")
for product in data["products"]:
    print(product["title"], "-", product["price"])

# ---------------- FILE WRITE ----------------
with open("python_notes.txt", "w") as file:
    for product in data["products"]:
        file.write(product["title"] + "\n")

print("\nData saved to python_notes.txt")

# ---------------- FILE READ ----------------
print("\n--- FILE CONTENT ---")
with open("python_notes.txt", "r") as file:
    content = file.read()
    print(content)

# ---------------- ERROR HANDLING ----------------
try:
    x = int(input("\nEnter a number: "))
    result = 100 / x
    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero!")
    with open("error_log.txt", "a") as file:
        file.write("Attempted division by zero\n")

except ValueError:
    print("Invalid input!")
    with open("error_log.txt", "a") as file:
        file.write("Invalid number entered\n")