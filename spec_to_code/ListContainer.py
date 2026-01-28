import bisect


class ListContainer:
    """
    A container of integers that should support
    addition, removal, and search for the median integer

    Uses a sorted list with bisect for O(log n) search.
    - add: O(n) due to list insertion
    - delete: O(n) due to list removal
    - get_median: O(1)
    """
    def __init__(self):
        self.data = []

    def add(self, value: int) -> None:
        """
        Adds the specified value to the container in sorted order.

        :param value: int
        """
        bisect.insort(self.data, value)

    def delete(self, value: int) -> bool:
        """
        Attempts to delete one item of the specified value from the container

        :param value: int
        :return: True, if the value has been deleted, or
                 False, otherwise.
        """
        idx = bisect.bisect_left(self.data, value)
        if idx < len(self.data) and self.data[idx] == value:
            self.data.pop(idx)
            return True
        return False

    def get_median(self) -> int:
        """
        Finds the container's median integer value, which is
        the middle integer when the all integers are sorted in order.
        If the sorted array has an even length,
        the leftmost integer between the two middle
        integers should be considered as the median.

        :return: The median if the array is not empty, or
        :raise:  a runtime exception, otherwise.
        """
        if not self.data:
            raise RuntimeError("Container is empty")

        mid = (len(self.data) - 1) // 2
        return self.data[mid]

    # -------------------------
    # Level 4: Range Queries
    # -------------------------
    def get_range(self, low: int, high: int) -> list:
        """
        Return all values in [low, high] inclusive, in sorted order.

        :param low: Lower bound (inclusive)
        :param high: Upper bound (inclusive)
        :return: List of values in range
        """
        raise NotImplementedError

    def count_range(self, low: int, high: int) -> int:
        """
        Count elements in [low, high] inclusive.

        :param low: Lower bound (inclusive)
        :param high: Upper bound (inclusive)
        :return: Count of elements in range
        """
        raise NotImplementedError

    # -------------------------
    # Level 5: Percentile/Quartile Support
    # -------------------------
    def get_percentile(self, p: int) -> int:
        """
        Return value at p-th percentile (0-100).
        p=50 should return the median.

        :param p: Percentile (0-100)
        :return: Value at that percentile
        :raise: ValueError if p not in [0, 100], RuntimeError if empty
        """
        raise NotImplementedError

    def get_quartiles(self) -> tuple:
        """
        Return (Q1, Q2/median, Q3) - the three quartiles.

        :return: Tuple of (25th percentile, 50th percentile, 75th percentile)
        :raise: RuntimeError if container is empty
        """
        raise NotImplementedError

    # -------------------------
    # Level 6: K-th Element Access
    # -------------------------
    def get_kth_smallest(self, k: int) -> int:
        """
        Return the k-th smallest element (1-indexed).

        :param k: Position (1-indexed, so k=1 is the minimum)
        :return: The k-th smallest value
        :raise: ValueError if k < 1 or k > size, RuntimeError if empty
        """
        raise NotImplementedError

    def get_kth_largest(self, k: int) -> int:
        """
        Return the k-th largest element (1-indexed).

        :param k: Position (1-indexed, so k=1 is the maximum)
        :return: The k-th largest value
        :raise: ValueError if k < 1 or k > size, RuntimeError if empty
        """
        raise NotImplementedError

    # -------------------------
    # Level 7: Statistics
    # -------------------------
    def get_mean(self) -> float:
        """
        Return the arithmetic mean of all elements.

        :return: Mean value as float
        :raise: RuntimeError if empty
        """
        raise NotImplementedError

    def get_mode(self) -> int:
        """
        Return the most frequent element.
        If multiple modes exist, return the smallest one.

        :return: Most frequent value
        :raise: RuntimeError if empty
        """
        raise NotImplementedError

    def get_min(self) -> int:
        """
        Return the minimum element.

        :return: Minimum value
        :raise: RuntimeError if empty
        """
        raise NotImplementedError

    def get_max(self) -> int:
        """
        Return the maximum element.

        :return: Maximum value
        :raise: RuntimeError if empty
        """
        raise NotImplementedError

    def get_sum(self) -> int:
        """
        Return the sum of all elements.

        :return: Sum of all values (0 if empty)
        """
        raise NotImplementedError

    # -------------------------
    # Level 8: Bulk Operations
    # -------------------------
    def add_all(self, values: list) -> None:
        """
        Add multiple values to the container.

        :param values: List of integers to add
        """
        raise NotImplementedError

    def delete_all(self, value: int) -> int:
        """
        Delete ALL occurrences of the specified value.

        :param value: Value to delete
        :return: Number of elements deleted
        """
        raise NotImplementedError

    def clear(self) -> None:
        """
        Remove all elements from the container.
        """
        raise NotImplementedError

    # -------------------------
    # Level 9: Search Operations
    # -------------------------
    def contains(self, value: int) -> bool:
        """
        Check if value exists in the container.

        :param value: Value to search for
        :return: True if found, False otherwise
        """
        raise NotImplementedError

    def count(self, value: int) -> int:
        """
        Count occurrences of a specific value.

        :param value: Value to count
        :return: Number of occurrences
        """
        raise NotImplementedError

    def find_closest(self, value: int) -> int:
        """
        Find the value in the container closest to the target.
        If two values are equally close, return the smaller one.

        :param value: Target value
        :return: Closest value in container
        :raise: RuntimeError if empty
        """
        raise NotImplementedError

    # -------------------------
    # Level 10: Sliding Window Median
    # -------------------------
    def set_window_size(self, k: int) -> None:
        """
        Set the sliding window size. When set, the container
        will only maintain the last k elements added.

        :param k: Window size (must be > 0)
        :raise: ValueError if k <= 0
        """
        raise NotImplementedError

    def add_to_window(self, value: int) -> int:
        """
        Add a value to the sliding window and return the current median.
        If window is full, the oldest element is removed first.
        Requires set_window_size to be called first.

        :param value: Value to add
        :return: Current median after adding
        :raise: RuntimeError if window size not set
        """
        raise NotImplementedError

    # -------------------------
    # Level 11: Time-Based Operations
    # -------------------------
    def add_with_timestamp(self, value: int, ts: int) -> None:
        """
        Add a value with an associated timestamp.

        :param value: Value to add
        :param ts: Timestamp (must be non-negative)
        :raise: ValueError if ts < 0
        """
        raise NotImplementedError

    def get_median_at(self, ts: int) -> int:
        """
        Get the median considering only elements added at or before timestamp ts.

        :param ts: Timestamp cutoff
        :return: Median of elements with timestamp <= ts
        :raise: RuntimeError if no elements exist at or before ts
        """
        raise NotImplementedError

    # -------------------------
    # Level 12: Undo/Redo Support
    # -------------------------
    def undo(self) -> bool:
        """
        Reverse the last add or delete operation.

        :return: True if undo was successful, False if nothing to undo
        """
        raise NotImplementedError

    def redo(self) -> bool:
        """
        Redo the last undone operation.

        :return: True if redo was successful, False if nothing to redo
        """
        raise NotImplementedError

    # -------------------------
    # Level 13: Weighted Operations
    # -------------------------
    def add_weighted(self, value: int, weight: int) -> None:
        """
        Add a value with a weight. The value conceptually appears
        'weight' times for median calculation purposes.

        :param value: Value to add
        :param weight: Weight (must be > 0)
        :raise: ValueError if weight <= 0
        """
        raise NotImplementedError

    def get_weighted_median(self) -> int:
        """
        Get the weighted median considering all weights.

        :return: Weighted median value
        :raise: RuntimeError if empty
        """
        raise NotImplementedError

    # -------------------------
    # Level 14: History and Merge
    # -------------------------
    def get_running_medians(self) -> list:
        """
        Return list of medians after each add operation in history.
        Only considers add operations (not deletes).

        :return: List of medians [median_after_add1, median_after_add2, ...]
        """
        raise NotImplementedError

    def merge(self, other: 'ListContainer') -> None:
        """
        Merge another ListContainer into this one.
        The other container is not modified.

        :param other: Another ListContainer instance
        """
        raise NotImplementedError

    def size(self) -> int:
        """
        Return the number of elements in the container.

        :return: Number of elements
        """
        raise NotImplementedError
