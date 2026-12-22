# DSA Cheatsheet — Foundations (Day 3)

A quick reference for core data structures, algorithms, and Big-O complexities.

---

## 1. Big-O Notation (Fastest → Slowest)

| Complexity | Name | Example |
| :--- | :--- | :--- |
| **O(1)** | Constant | Array index access, HashMap lookup, Stack push/pop |
| **O(log n)** | Logarithmic | Binary search |
| **O(n)** | Linear | Single loop through an array |
| **O(n log n)** | Linearithmic | Merge sort, Quick sort (avg), Python `sort()` (Timsort) |
| **O(n²)** | Quadratic | Nested loops, Bubble/Insertion/Selection sort |
| **O(2ⁿ)** | Exponential | Naive recursive Fibonacci, generating all subsets |
| **O(n!)** | Factorial | Generating all permutations |

**Rules of thumb:**
- Drop constants: `O(2n)` → `O(n)`
- Drop non-dominant terms: `O(n² + n)` → `O(n²)`
- Different inputs = different variables: two separate loops over `a` and `b` is `O(a + b)`, nested is `O(a * b)`.

---

## 2. Core Data Structures

### Arrays (Python `list`)
Contiguous memory block storing elements by index.
- **Access by index:** `O(1)`
- **Search (unsorted):** `O(n)`
- **Append to end:** `O(1)` amortized
- **Insert / Delete at start or middle:** `O(n)` (elements must shift)
- **Common patterns:** Two Pointers, Sliding Window, Prefix Sum.

### HashMaps (Python `dict` / `set`)
Key-value storage using a hash function for fast lookups.
- **Insert / Lookup / Delete:** `O(1)` average, `O(n)` worst-case (hash collisions)
- **Space:** `O(n)`
- **Common patterns:** Frequency counting (`collections.Counter`), checking duplicates, complementing pairs (e.g., Two Sum).

### Stacks (LIFO — Last In, First Out)
Use a Python `list` with `.append()` and `.pop()`.
- **Push (`append`):** `O(1)`
- **Pop (`pop`):** `O(1)`
- **Peek (`stack[-1]`):** `O(1)`
- **Common patterns:** Valid parentheses, undo/redo, DFS, monotonic stack (next greater element).

### Queues (FIFO — First In, First Out)
Use `collections.deque` (never `list.pop(0)`, which is `O(n)`).
- **Enqueue (`append`):** `O(1)`
- **Dequeue (`popleft`):** `O(1)`
- **Peek (`queue[0]`):** `O(1)`
- **Common patterns:** BFS (shortest path in unweighted graphs/trees), task scheduling, sliding window maximum.

---

## 3. Core Algorithms

### Sorting

| Algorithm | Best | Average | Worst | Space | Stable? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bubble / Insertion** | O(n) | O(n²) | O(n²) | O(1) | Yes |
| **Selection** | O(n²) | O(n²) | O(n²) | O(1) | No |
| **Merge Sort** | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| **Quick Sort** | O(n log n) | O(n log n) | O(n²) | O(log n) | No |
| **Timsort (Python built-in)** | O(n) | O(n log n) | O(n log n) | O(n) | Yes |

- **Python tip:** `arr.sort()` sorts in-place; `sorted(arr)` returns a new list. Use `key=lambda x: ...` for custom sorting.

### Binary Search
Works on **sorted** arrays (or any monotonic search space).
- **Time:** `O(log n)` | **Space:** `O(1)` iterative

```python
def binary_search(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

### Recursion

A function calling itself to break a problem into smaller subproblems.

Two mandatory parts:
Base case: Stops the recursion (prevents RecursionError / stack overflow).

Recursive step: Moves closer to the base case.Space complexity: O(depth) due to the call stack.

Optimization: Add memoization ```(@functools.lru_cache)``` when subproblems overlap (Dynamic Programming).

```Python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n: int) -> int:
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

```

### Quick Pattern Picker

If the problem mentions...Try..."Sorted array" or "find target in O(log n)"Binary Search or Two Pointers"Pairs summing to X" or "duplicates" / "frequency"HashMap / Set"Matching brackets" / "nested" / "next greater"Stack"Shortest path" / "level-order"Queue (BFS)"Subarray" / "substring" with conditionSliding Window or Prefix Sum"All combinations / permutations / subsets"Recursion (Backtracking)