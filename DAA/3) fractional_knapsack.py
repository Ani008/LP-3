
n = int(input("Enter number of items: "))

weight = []
profit = []

for i in range(n):
    w = int(input("Enter weight: "))
    p = int(input("Enter profit: "))

    weight.append(w)
    profit.append(p)

capacity = int(input("Enter knapsack capacity: "))

# Calculate profit/weight ratio
ratio = []

for i in range(n):
    ratio.append(profit[i] / weight[i])

# Sort items according to ratio
items = []

for i in range(n):
    items.append([ratio[i], weight[i], profit[i]])

items.sort(reverse=True)

total_profit = 0

# Select items using greedy method
for i in range(n):

    if capacity >= items[i][1]:
        capacity = capacity - items[i][1]
        total_profit = total_profit + items[i][2]

    else:
        total_profit = total_profit + items[i][0] * capacity
        break

print("Maximum Profit:", total_profit)

#VIVA QUESTIONS - 


# Q1. What is the Knapsack Problem?
# A: It is an optimization problem in which we select items to maximize profit without exceeding the bag's capacity.

# Q2. What is Fractional Knapsack?
# A: Fractional Knapsack allows us to take a fraction of an item instead of taking the complete item.

# Q3. Which strategy is used in Fractional Knapsack?
# A: It uses the Greedy Strategy. We select items based on the highest profit-to-weight ratio.

# Q4. What is the profit-to-weight ratio?
# A: It is the profit divided by the weight of an item. It helps us identify the most profitable item per unit of weight.

# Q5. What is a Greedy Algorithm?
# A: A Greedy Algorithm selects the best available option at each step to reach an optimal solution.

# Q6. Can we take half an item in Fractional Knapsack?
# A: Yes, we can take any fraction of an item depending on the remaining capacity.

# Q7. What is the time complexity of Fractional Knapsack?
# A: O(n log n), because we sort all items according to their profit-to-weight ratio.

# Q8. What is the space complexity?
# A: O(n), because we store the weights, profits, ratios and items in lists.

# Q9. What is the difference between Fractional and 0/1 Knapsack?
# A: Fractional Knapsack allows taking partial items, whereas 0/1 Knapsack allows only complete items or no item.

# Q10. Is the Greedy Method optimal for Fractional Knapsack?
# A: Yes, selecting items in descending order of profit-to-weight ratio gives the optimal solution for Fractional Knapsack.