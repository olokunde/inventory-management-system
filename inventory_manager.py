import csv
import os

FILE_NAME = "products.csv"


def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(
                ["Product ID", "Product Name", "Category", "Quantity", "Price"]
            )


def add_product():
    product_id = input("Enter Product ID: ")
    name = input("Enter Product Name: ")
    category = input("Enter Category: ")
    quantity = input("Enter Quantity: ")
    price = input("Enter Price: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([product_id, name, category, quantity, price])

    print("Product added successfully.\n")


def view_products():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)


def search_product():
    product_id = input("Enter Product ID to search: ")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if row[0] == product_id:
                print("\nProduct Found:")
                print(f"ID: {row[0]}")
                print(f"Name: {row[1]}")
                print(f"Category: {row[2]}")
                print(f"Quantity: {row[3]}")
                print(f"Price: {row[4]}")
                return

    print("Product not found.\n")


def update_product():
    product_id = input("Enter Product ID to update: ")

    rows = []

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if row[0] == product_id:
                print("Enter new details:")

                row[1] = input("Product Name: ")
                row[2] = input("Category: ")
                row[3] = input("Quantity: ")
                row[4] = input("Price: ")

            rows.append(row)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    print("Product updated successfully.\n")


def delete_product():
    product_id = input("Enter Product ID to delete: ")

    rows = []

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if row[0] != product_id:
                rows.append(row)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    print("Product deleted successfully.\n")


def low_stock_alert():
    print("\nLow Stock Products (Less than 5)\n")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if int(row[3]) < 5:
                print(
                    f"{row[1]} | Quantity: {row[3]}"
                )


def main():
    create_file()

    while True:
        print("\nInventory Management System")
        print("1. Add Product")
        print("2. View Products")
        print("3. Search Product")
        print("4. Update Product")
        print("5. Delete Product")
        print("6. Low Stock Alert")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_product()

        elif choice == "2":
            view_products()

        elif choice == "3":
            search_product()

        elif choice == "4":
            update_product()

        elif choice == "5":
            delete_product()

        elif choice == "6":
            low_stock_alert()

        elif choice == "7":
            print("Goodbye.")
            break

        else:
            print("Invalid option.")


main()