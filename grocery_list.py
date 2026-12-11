# PJ Bryan
# CMP-131-80230
# Week 13-14
# Lab 01
# Grocery List
# 12/11/2026

def main():
  print("GROCERY LIST MANAGER")

  # Create an empty grocery list
  groceryList = []
  menuChoice = ""

  # Menu loop
  while menuChoice != "4":
    print()
    print("1. Add an item")
    print("2. View the list")
    print("3. Remove an item")
    print("4. Exit")
    print()
    menuChoice = input("Enter your choice: ")

    # Option 1: Add an item
    if menuChoice == "1":
      itemName = input("Enter the grocery item: ")
      itemName = itemName.strip()
      if itemName == "":
        print("Error: The item name cannot be empty.")
      else:
        groceryList.append(itemName)
        print(itemName, "was added to the grocery list.")

    # Option 2: View the list
    elif menuChoice == "2":
      if len(groceryList) == 0:
        print("The grocery list is currently empty.")
      else:
        print("\nGROCERY LIST\n")
        itemNumber = 1
        for itemName in groceryList:
          print(str(itemNumber) + ". " + itemName)
          itemNumber = itemNumber + 1

    # Option 3: Remove an item
    elif menuChoice == "3":
      if len(groceryList) == 0:
        print("The grocery list is empty. There are no items to remove.")
      else:
        print("\nGROCERY LIST\n")
        itemNumber = 1
        for itemName in groceryList:
          print(str(itemNumber) + ". " + itemName)
          itemNumber = itemNumber + 1

        userEntry = input("\nEnter the number of the item to remove: ")
        itemCount = len(groceryList)

        # Check that the entry is a number
        if userEntry.isdigit() == False:
          print("Invalid item number. Please enter a number from 1 through", itemCount)
        # Check that the number is in range
        elif int(userEntry) < 1 or int(userEntry) > itemCount:
          print("Invalid item number. Please enter a number from 1 through", itemCount)
        else:
          # Subtract 1 because list positions start at 0
          removedItem = groceryList[int(userEntry) - 1]
          groceryList.remove(removedItem)
          print(removedItem, "was removed from the grocery list.")

    # Option 4: Exit
    elif menuChoice == "4":
      print("Thank you for using the Grocery List Manager.")

    # Invalid choice
    else:
      print("Invalid menu selection. Please enter a number from 1 through 4.")

# Start the program
main()