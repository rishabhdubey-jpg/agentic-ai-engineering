# 5. Sets

# Given a = [1, 2, 3, 4, 4, 5] and b = [4, 5, 6, 7, 7], print the unique items in a, and the items that appear in both lists.
# Hint: set(a) and the & operator.

a = [1, 2, 3, 4, 4, 5]
b = [4, 5, 6, 7, 7]
print(set(a))
print(set(a) & set(b))