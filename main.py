from eat_tree import EATTree
tree = EATTree()
root = None
# Add products to the AVL tree
products = [
 (50, "Eating Out"),
 (70, "Cooking")
]

for product_id, habit_name in products:
 root = tree.insert(root, product_id, habit_name)
# Display all products in sorted order
print("DO YOU COOK MORE OR EAT OUT MORE?")
tree.display_sorted(root)
# Search For Spending Habit
search_id = int(input("\nEnter A Digit (ID) To Select Your Choice: ") )
result = tree.search(root, search_id)
if result:
 print("You chose:", result.habit_name)
else:
 print("Please Try again")
