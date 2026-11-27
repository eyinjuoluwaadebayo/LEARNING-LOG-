# Search Speed Comparison

## Introduction

This project compares the performance of Linear Search and Binary Search using different list sizes.

Both algorithms search for a target value and return its index if found. They return `-1` if the target does not exist.

## 1. Linear Search

Linear Search checks each item one after another until it finds the target or reaches the end of the list.

- Time complexity: O(n)
- It works with sorted and unsorted lists.
- Its worst-case performance increases as the list grows.

## 2. Binary Search

Binary Search repeatedly divides the search area into two halves until it finds the target or determines that it is missing.

- Time complexity: O(log n)
- It requires the list to be sorted.
- It is generally much faster than Linear Search for large sorted collections.

## 3. Benchmark Results

The program measures the average search time for three different list sizes.

| Number of items | Linear Search | Binary Search |
|---:|---:|---:|
| 1,000 | 0.00003210 seconds | 0.00000117 seconds |
| 100,000 | 0.00503934 seconds | 0.00000953 seconds |
| 1,000,000 | 0.03916648 seconds | 0.00000286 seconds |

These are the results from one run on my computer. Actual timings may vary between runs.

## 4. Testing

Pytest was used to test both search functions.

The tests cover:
- Empty lists.
- Lists containing one item.
- Missing values.
- First and last items.
- Middle items.

All 2 test functions passed.

## 5. Conclusion

The benchmark demonstrates that Binary Search can locate items much faster than Linear Search when working with sorted data.

Linear Search is useful when data is unsorted or when a simple search is sufficient.

Binary Search is more efficient for large sorted collections because it eliminates half of the remaining search area at each step.

This project demonstrates why algorithm selection matters when developing efficient programs.