# Big-O Notation



Big-O notation describes how the amount of work an algorithm requires grows as the input size increases.

It helps us understand and compare the efficiency of different algorithms, especially when working with large amounts of data.

## Linear Search — O(n)

Linear search checks items one after another until it finds the target or reaches the end of the collection.

Its performance depends on the position of the target.

For example, searching through 1,000,000 items could require up to 1,000,000 comparisons in the worst case.

## Binary Search — O(log n)

Binary search works by repeatedly dividing a sorted collection into two halves.

It checks the middle item and eliminates half of the remaining search area depending on whether the target is smaller or larger.

For 1,000,000 items, binary search needs at most approximately 20 comparisons.

**Important:** Binary search requires the collection to be sorted before searching.

## Comparing the Two Approaches

| Number of items | Linear Search | Binary Search |
|---|---:|---:|
| 10 | 10 | 4 |
| 100 | 100 | 7 |
| 1,000 | 1,000 | 10 |
| 100,000 | 100,000 | 17 |
| 1,000,000 | 1,000,000 | 20 |

These are worst-case comparison counts, rounded up for binary search.

## Conclusion

Linear search is simple and works on both sorted and unsorted collections, but it can become slow when the collection is large.

Binary search is much faster for large collections because it eliminates half of the remaining possibilities at every step. However, it requires sorted data.

This shows why choosing an appropriate algorithm matters when writing efficient programs.