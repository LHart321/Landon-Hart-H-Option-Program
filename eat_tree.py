from node import Node
class EATTree:

#Defining the height
 def height(self, node):
   if node is None:
   return 0
 return node.height
#Defining the balance
 def get_balance(self, node):
   if node is None:
 return 0
 return self.height(node.left) - self.height(node.right)
  
#Rotating the tree to the right
 def rotate_right(self, y):
   x = y.left
   subtree = x.right
   x.right = y
   y.left = subtree
   y.height = 1 + max(
   self.height(y.left), self.height(y.right)
   )
   x.height = 1 + max(
   self.height(x.left), self.height(x.right)
   )
  return x

#Rotating the tree to the left
 def rotate_left(self, x):
   y = x.right
   subtree = y.left
   y.left = x
   x.right = subtree

  x.height = 1 + max(
   self.height(x.left), self.height(x.right)
   )
   y.height = 1 + max(
   self.height(y.left), self.height(y.right)
   )
 return y

#Inserting values to the left or right

 def insert(self, node, habit_id, habit_name):
   if node is None:
 return Node(habit_id, habit_name)
   if habit_id < node.habit_id:
   node.left = self.insert(
   node.left, habit_id, habit_name
   )
   elif habit_id > node.habit_id:
   node.right = self.insert(
   node.right, habit_id, habit_name
   )
   else:
 #Update the name if the ID already exists
 node.habit_name = habit_name
 return node

# Updating the height
 node.height = 1 + max(
 self.height(node.left), self.height(node.right)
 )

 # Checking to see if the node is unbalanced
 balance = self.get_balance(node)

 # Left-left case
 if balance > 1 and habit_id < node.left.product_id:
   return self.rotate_right(node)

 # Right-right case
 if balance < -1 and habit_id > node.right.habit_id:
 return self.rotate_left(node)

 # Left-right case
 if balance > 1 and habit_id > node.left.habit_id:
 node.left = self.rotate_left(node.left)
 return self.rotate_right(node)

# Right-left case
 if balance < -1 and habit_id < node.right.habit_id:
 node.right = self.rotate_right(node.right)
 return self.rotate_left(node)
 return node

#searching for a value
 def search(self, node, habit_id):
 if node is None or node.habit_id == habit_id:
 return node
 if habit_id < node.habit_id:
 return self.search(node.left, habit_id)
 return self.search(node.right, habit_id)

#Display the values (in order)
 def display_sorted(self, node):
 if node is not None:
 self.display_sorted(node.left)
 print(
 f"ID: {node.habit_id} | "
 f"Product: {node.habit_name}"
 )
 self.display_sorted(node.right)

