#NON RECURSIVE METHOD - 
n = int(input("enter a number = "))
a = 0
b = 1
print("Fibonacci Number = ")
for i in range(n):
    print(a, end=" ")
    c = a+b
    a=b
    b=c

#RECURSIVE METHOD - 
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)


n = int(input("Enter the number of terms: "))

print("Fibonacci Series:")

for i in range(n):
    print(fibonacci(i), end=" ")



# VIVA QUESTIONS - 
# Q1. What is the Fibonacci series?
#     It is a series in which each number is the sum of the previous two numbers. It starts with 0 and 1.

# Q2. What are the first five Fibonacci numbers?
# A: 0, 1, 1, 2, 3.

# Q3. What is recursion?
# A: Recursion is a process in which a function calls itself. It must have a stopping condition.

# Q4. What is iteration?
# A: Iteration means repeating a set of instructions using loops like for and while.

# Q5. What is the base condition in recursion?
# A: A base condition stops the recursive function from calling itself repeatedly. In Fibonacci, the base conditions are n = 0 and n = 1.

# Q6. What is the time complexity of iterative Fibonacci?
# A: O(n), because the loop executes n times.

# Q7. What is the time complexity of recursive Fibonacci?
# A: O(2ⁿ), because it makes repeated recursive calls and recalculates values.

# Q8. What is space complexity?
# A: Space complexity is the amount of memory required by an algorithm during execution.

# Q9. Which method is more efficient, recursive or iterative?
# A: The iterative method is more efficient because it takes O(n) time and O(1) extra space.

# Q10. What are the applications of Fibonacci series?
# A: It is used in mathematical problems, algorithm analysis, Fibonacci search and some dynamic programming problems.