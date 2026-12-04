# Problem 2: Analyse the time complexity

n = 10

for i in range(n):
    for j in range(n):
        print(i, j)
        
"""
Explanation:

The outer loop iterates n times.
For each iteration of the outer loop, the inner loop
also iterates n times.

Therefore, total iterations = n * n = n².

Time Complexity = O(n²).
"""