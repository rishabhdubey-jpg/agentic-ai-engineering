# 3. Lists

# Given nums = [4, 7, 10, 3, 8, 15, 2], print the sum, the largest number, and a new list containing the squares of only the even numbers.
# Hint: use a for loop with if, or try a list comprehension: [x*x for x in nums if x % 2 == 0].

nums = [4, 7, 10, 3, 8, 15, 2]
print(sum(nums))
print(max(nums))
print([x * x for x in nums if x % 2 == 0])