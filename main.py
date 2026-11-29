
from bst import BinarySearchTree


def display_menu():
    print("\n===== BINARY SEARCH TREE =====")
    print("1. Insert a value")
    print("2. Search a value")
    print("3. Display Inorder Traversal")
    print("4. Exit")


def main():
    bst = BinarySearchTree()

    while True:
        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                value = int(input("Enter value to insert: "))
                bst.insert(value)
                print(f"{value} inserted successfully.")

            except ValueError:
                print("Please enter a valid integer.")

        elif choice == "2":
            try:
                value = int(input("Enter value to search: "))

                if bst.search(value):
                    print(f"{value} found in the BST.")
                else:
                    print(f"{value} not found in the BST.")

            except ValueError:
                print("Please enter a valid integer.")

        elif choice == "3":
            print("Inorder Traversal:")

            result = bst.inorder()

            if result:
                print(" -> ".join(map(str, result)))
            else:
                print("The BST is empty.")

        elif choice == "4":
            print("Thank you for using the BST program!")
            break

        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
