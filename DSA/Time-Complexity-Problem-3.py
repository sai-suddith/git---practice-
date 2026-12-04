# Problem 3

n = 10

for i in range(n):
    print(i)

for j in range(n):
    for k in range(n):
        print(j, k)
        
"""
Explanation:

First loop:
The loop iterates n times.
Time Complexity = O(n).

Second section:
There are nested loops. For each outer loop iteration,
the inner loop also runs n times.

Total work = n * n = n².
Time Complexity = O(n²).

Combining both separate sections:

O(n + n²)

We ignore the lower-order term n and keep the
dominant term n².

Final Time Complexity = O(n²).
"""