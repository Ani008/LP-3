
n = int(input("Enter number of items: "))

weight = []
profit = []

for i in range(n):
    w = int(input("Enter weight: "))
    p = int(input("Enter profit: "))

    weight.append(w)
    profit.append(p)

capacity = int(input("Enter knapsack capacity: "))

# Create DP table
dp = [[0 for j in range(capacity + 1)] for i in range(n + 1)]

# Fill DP table
for i in range(1, n + 1):
    for w in range(1, capacity + 1):

        if weight[i - 1] <= w:

            dp[i][w] = max(
                profit[i - 1] + dp[i - 1][w - weight[i - 1]],
                dp[i - 1][w]
            )

        else:
            dp[i][w] = dp[i - 1][w]

print("Maximum Profit:", dp[n][capacity])


#VIVA QUESTIONS - 
# Q1. What is the 0/1 Knapsack problem?
# A: It is an optimization problem where we select items to maximize profit within a given capacity. Each item can either be selected or rejected.

# Q2. Why is it called 0/1 Knapsack?
# A: Because each item has only two choices: 0 means not selected and 1 means selected.

# Q3. Which technique is used to solve this problem?
# A: Dynamic Programming is used to solve the 0/1 Knapsack problem by storing previous results.

# Q4. What is Dynamic Programming?
# A: It is a problem-solving technique that breaks a problem into smaller subproblems. It stores their results to avoid repeated calculations.

# Q5. What is a DP table?
# A: A DP table stores previously calculated results. It helps us find the optimal solution efficiently.

# Q6. Can we take a fraction of an item in 0/1 Knapsack?
# A: No, we can either take the complete item or leave it. Partial selection is not allowed.

# Q7. What is the time complexity of 0/1 Knapsack using DP?
# A: O(n × W), where n is the number of items and W is the knapsack capacity.

# Q8. What is the space complexity?
# A: O(n × W), because we store results in a two-dimensional DP table.

# Q9. What is the difference between 0/1 and Fractional Knapsack?
# A: 0/1 Knapsack does not allow partial items, whereas Fractional Knapsack allows partial items.

# Q10. What are the applications of Knapsack problems?
# A: They are used in resource allocation, budget planning, cargo loading and investment selection.