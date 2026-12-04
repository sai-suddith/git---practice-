# Problem 4

n = 10

for i in range(n):
    for j in range(5):
        print(i, j)
        
"""
Explanation:

The outer loop iterates n times.
For each outer loop iteration, the inner loop
iterates only 5 times.

Total work = n * 5 = 5n.

We ignore the constant factor 5.

Final Time Complexity = O(n).
"""