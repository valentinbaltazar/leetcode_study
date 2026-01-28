# test_list_container.py
import unittest

from ListContainer import ListContainer


class TestListContainerBasics(unittest.TestCase):
    """Level 1: Basic add and get_median operations"""

    def setUp(self):
        self.container = ListContainer()

    def test_add_single_element(self):
        self.container.add(5)
        self.assertEqual(self.container.get_median(), 5)

    def test_add_multiple_odd_count(self):
        for val in [3, 1, 2]:
            self.container.add(val)
        # Sorted: [1, 2, 3] -> median is 2
        self.assertEqual(self.container.get_median(), 2)

    def test_add_multiple_even_count(self):
        for val in [4, 1, 3, 2]:
            self.container.add(val)
        # Sorted: [1, 2, 3, 4] -> left-biased median is 2
        self.assertEqual(self.container.get_median(), 2)

    def test_median_with_duplicates(self):
        for val in [5, 5, 5, 5, 5]:
            self.container.add(val)
        self.assertEqual(self.container.get_median(), 5)

    def test_median_empty_raises(self):
        with self.assertRaises(Exception):
            self.container.get_median()

    def test_negative_values(self):
        for val in [-3, -1, -2]:
            self.container.add(val)
        # Sorted: [-3, -2, -1] -> median is -2
        self.assertEqual(self.container.get_median(), -2)

    def test_mixed_positive_negative(self):
        for val in [-5, 0, 5, 10, -10]:
            self.container.add(val)
        # Sorted: [-10, -5, 0, 5, 10] -> median is 0
        self.assertEqual(self.container.get_median(), 0)


class TestListContainerDelete(unittest.TestCase):
    """Level 2: Delete operations"""

    def setUp(self):
        self.container = ListContainer()

    def test_delete_existing_element(self):
        for val in [1, 2, 3]:
            self.container.add(val)
        self.assertTrue(self.container.delete(2))
        # Sorted: [1, 3] -> left-biased median is 1
        self.assertEqual(self.container.get_median(), 1)

    def test_delete_nonexistent_element(self):
        for val in [1, 2, 3]:
            self.container.add(val)
        self.assertFalse(self.container.delete(99))
        # Container unchanged
        self.assertEqual(self.container.get_median(), 2)

    def test_delete_from_empty(self):
        self.assertFalse(self.container.delete(1))

    def test_delete_one_of_duplicates(self):
        for val in [5, 5, 5]:
            self.container.add(val)
        self.assertTrue(self.container.delete(5))
        # Still two 5s remaining
        self.assertEqual(self.container.get_median(), 5)
        self.assertTrue(self.container.delete(5))
        # One 5 remaining
        self.assertEqual(self.container.get_median(), 5)

    def test_delete_updates_median(self):
        for val in [1, 2, 3, 4, 5]:
            self.container.add(val)
        # Sorted: [1, 2, 3, 4, 5] -> median is 3
        self.assertEqual(self.container.get_median(), 3)

        self.container.delete(1)
        # Sorted: [2, 3, 4, 5] -> left-biased median is 3
        self.assertEqual(self.container.get_median(), 3)

        self.container.delete(2)
        # Sorted: [3, 4, 5] -> median is 4
        self.assertEqual(self.container.get_median(), 4)

    def test_delete_last_element_then_median_raises(self):
        self.container.add(42)
        self.assertTrue(self.container.delete(42))
        with self.assertRaises(Exception):
            self.container.get_median()


class TestListContainerEdgeCases(unittest.TestCase):
    """Level 3: Edge cases and stress scenarios"""

    def setUp(self):
        self.container = ListContainer()

    def test_two_elements_even(self):
        self.container.add(10)
        self.container.add(20)
        # Sorted: [10, 20] -> left-biased median is 10
        self.assertEqual(self.container.get_median(), 10)

    def test_large_numbers(self):
        for val in [1000000, -1000000, 0]:
            self.container.add(val)
        # Sorted: [-1000000, 0, 1000000] -> median is 0
        self.assertEqual(self.container.get_median(), 0)

    def test_add_delete_add_sequence(self):
        self.container.add(5)
        self.container.add(10)
        self.container.delete(5)
        self.container.add(3)
        # Contains: [3, 10] -> left-biased median is 3
        self.assertEqual(self.container.get_median(), 3)

    def test_repeated_operations(self):
        # Add 1-10
        for i in range(1, 11):
            self.container.add(i)
        # Sorted: [1,2,3,4,5,6,7,8,9,10] -> left-biased median is 5
        self.assertEqual(self.container.get_median(), 5)

        # Delete evens
        for i in [2, 4, 6, 8, 10]:
            self.assertTrue(self.container.delete(i))
        # Sorted: [1,3,5,7,9] -> median is 5
        self.assertEqual(self.container.get_median(), 5)

    def test_all_same_values(self):
        for _ in range(100):
            self.container.add(7)
        self.assertEqual(self.container.get_median(), 7)

        for _ in range(50):
            self.container.delete(7)
        self.assertEqual(self.container.get_median(), 7)

    def test_descending_order_insert(self):
        for val in [5, 4, 3, 2, 1]:
            self.container.add(val)
        # Sorted: [1, 2, 3, 4, 5] -> median is 3
        self.assertEqual(self.container.get_median(), 3)


class TestLevel4RangeQueries(unittest.TestCase):
    """Level 4: Range query operations"""

    def setUp(self):
        self.container = ListContainer()
        for val in [1, 3, 5, 7, 9, 11, 13, 15]:
            self.container.add(val)

    def test_get_range_middle(self):
        # Get values in [5, 11]
        result = self.container.get_range(5, 11)
        self.assertEqual(result, [5, 7, 9, 11])

    def test_get_range_full(self):
        result = self.container.get_range(1, 15)
        self.assertEqual(result, [1, 3, 5, 7, 9, 11, 13, 15])

    def test_get_range_empty(self):
        result = self.container.get_range(100, 200)
        self.assertEqual(result, [])

    def test_get_range_single_element(self):
        result = self.container.get_range(5, 5)
        self.assertEqual(result, [5])

    def test_get_range_no_exact_matches(self):
        # Range [4, 6] should still return 5
        result = self.container.get_range(4, 6)
        self.assertEqual(result, [5])

    def test_count_range_middle(self):
        count = self.container.count_range(5, 11)
        self.assertEqual(count, 4)

    def test_count_range_empty(self):
        count = self.container.count_range(100, 200)
        self.assertEqual(count, 0)

    def test_count_range_full(self):
        count = self.container.count_range(0, 100)
        self.assertEqual(count, 8)

    def test_count_range_with_duplicates(self):
        container = ListContainer()
        for val in [5, 5, 5, 10, 10]:
            container.add(val)
        self.assertEqual(container.count_range(5, 5), 3)
        self.assertEqual(container.count_range(5, 10), 5)


class TestLevel5PercentileQuartile(unittest.TestCase):
    """Level 5: Percentile and quartile operations"""

    def setUp(self):
        self.container = ListContainer()
        # Add values 1-100
        for val in range(1, 101):
            self.container.add(val)

    def test_get_percentile_median(self):
        # 50th percentile should be median
        self.assertEqual(self.container.get_percentile(50), self.container.get_median())

    def test_get_percentile_0(self):
        # 0th percentile should be minimum
        self.assertEqual(self.container.get_percentile(0), 1)

    def test_get_percentile_100(self):
        # 100th percentile should be maximum
        self.assertEqual(self.container.get_percentile(100), 100)

    def test_get_percentile_25(self):
        result = self.container.get_percentile(25)
        # Should be around 25
        self.assertTrue(24 <= result <= 26)

    def test_get_percentile_invalid(self):
        with self.assertRaises(ValueError):
            self.container.get_percentile(-1)
        with self.assertRaises(ValueError):
            self.container.get_percentile(101)

    def test_get_percentile_empty(self):
        container = ListContainer()
        with self.assertRaises(RuntimeError):
            container.get_percentile(50)

    def test_get_quartiles(self):
        q1, q2, q3 = self.container.get_quartiles()
        # Q1 ~ 25, Q2 ~ 50, Q3 ~ 75
        self.assertTrue(24 <= q1 <= 26)
        self.assertTrue(49 <= q2 <= 51)
        self.assertTrue(74 <= q3 <= 76)

    def test_get_quartiles_small_set(self):
        container = ListContainer()
        for val in [1, 2, 3, 4, 5]:
            container.add(val)
        q1, q2, q3 = container.get_quartiles()
        self.assertEqual(q2, 3)  # median

    def test_get_quartiles_empty(self):
        container = ListContainer()
        with self.assertRaises(RuntimeError):
            container.get_quartiles()


class TestLevel6KthElement(unittest.TestCase):
    """Level 6: K-th smallest/largest element operations"""

    def setUp(self):
        self.container = ListContainer()
        for val in [10, 20, 30, 40, 50]:
            self.container.add(val)

    def test_get_kth_smallest_first(self):
        self.assertEqual(self.container.get_kth_smallest(1), 10)

    def test_get_kth_smallest_last(self):
        self.assertEqual(self.container.get_kth_smallest(5), 50)

    def test_get_kth_smallest_middle(self):
        self.assertEqual(self.container.get_kth_smallest(3), 30)

    def test_get_kth_smallest_invalid(self):
        with self.assertRaises(ValueError):
            self.container.get_kth_smallest(0)
        with self.assertRaises(ValueError):
            self.container.get_kth_smallest(6)

    def test_get_kth_largest_first(self):
        self.assertEqual(self.container.get_kth_largest(1), 50)

    def test_get_kth_largest_last(self):
        self.assertEqual(self.container.get_kth_largest(5), 10)

    def test_get_kth_largest_middle(self):
        self.assertEqual(self.container.get_kth_largest(3), 30)

    def test_get_kth_largest_invalid(self):
        with self.assertRaises(ValueError):
            self.container.get_kth_largest(0)
        with self.assertRaises(ValueError):
            self.container.get_kth_largest(6)

    def test_kth_empty_container(self):
        container = ListContainer()
        with self.assertRaises((ValueError, RuntimeError)):
            container.get_kth_smallest(1)
        with self.assertRaises((ValueError, RuntimeError)):
            container.get_kth_largest(1)


class TestLevel7Statistics(unittest.TestCase):
    """Level 7: Statistical operations"""

    def setUp(self):
        self.container = ListContainer()
        for val in [10, 20, 30, 40, 50]:
            self.container.add(val)

    def test_get_mean(self):
        self.assertEqual(self.container.get_mean(), 30.0)

    def test_get_mean_with_negatives(self):
        container = ListContainer()
        for val in [-10, 0, 10]:
            container.add(val)
        self.assertEqual(container.get_mean(), 0.0)

    def test_get_mean_empty(self):
        container = ListContainer()
        with self.assertRaises(RuntimeError):
            container.get_mean()

    def test_get_mode_single_mode(self):
        container = ListContainer()
        for val in [1, 2, 2, 3, 3, 3]:
            container.add(val)
        self.assertEqual(container.get_mode(), 3)

    def test_get_mode_tie_returns_smallest(self):
        container = ListContainer()
        for val in [1, 1, 2, 2, 3, 3]:
            container.add(val)
        # All tied, return smallest
        self.assertEqual(container.get_mode(), 1)

    def test_get_mode_empty(self):
        container = ListContainer()
        with self.assertRaises(RuntimeError):
            container.get_mode()

    def test_get_min(self):
        self.assertEqual(self.container.get_min(), 10)

    def test_get_min_with_negatives(self):
        container = ListContainer()
        for val in [5, -10, 0, 100]:
            container.add(val)
        self.assertEqual(container.get_min(), -10)

    def test_get_min_empty(self):
        container = ListContainer()
        with self.assertRaises(RuntimeError):
            container.get_min()

    def test_get_max(self):
        self.assertEqual(self.container.get_max(), 50)

    def test_get_max_empty(self):
        container = ListContainer()
        with self.assertRaises(RuntimeError):
            container.get_max()

    def test_get_sum(self):
        self.assertEqual(self.container.get_sum(), 150)

    def test_get_sum_empty(self):
        container = ListContainer()
        self.assertEqual(container.get_sum(), 0)

    def test_get_sum_with_negatives(self):
        container = ListContainer()
        for val in [-10, -5, 0, 5, 10]:
            container.add(val)
        self.assertEqual(container.get_sum(), 0)


class TestLevel8BulkOperations(unittest.TestCase):
    """Level 8: Bulk operations"""

    def setUp(self):
        self.container = ListContainer()

    def test_add_all(self):
        self.container.add_all([5, 3, 1, 4, 2])
        self.assertEqual(self.container.get_median(), 3)

    def test_add_all_empty_list(self):
        self.container.add_all([])
        with self.assertRaises(RuntimeError):
            self.container.get_median()

    def test_add_all_to_existing(self):
        self.container.add(10)
        self.container.add_all([1, 2, 3])
        # [1, 2, 3, 10] -> left-biased median is 2
        self.assertEqual(self.container.get_median(), 2)

    def test_delete_all_single_value(self):
        for val in [1, 2, 2, 2, 3]:
            self.container.add(val)
        count = self.container.delete_all(2)
        self.assertEqual(count, 3)
        # Remaining: [1, 3]
        self.assertEqual(self.container.get_median(), 1)

    def test_delete_all_nonexistent(self):
        self.container.add(1)
        count = self.container.delete_all(99)
        self.assertEqual(count, 0)

    def test_delete_all_from_empty(self):
        count = self.container.delete_all(1)
        self.assertEqual(count, 0)

    def test_clear(self):
        for val in [1, 2, 3, 4, 5]:
            self.container.add(val)
        self.container.clear()
        with self.assertRaises(RuntimeError):
            self.container.get_median()

    def test_clear_already_empty(self):
        self.container.clear()  # Should not raise
        with self.assertRaises(RuntimeError):
            self.container.get_median()


class TestLevel9SearchOperations(unittest.TestCase):
    """Level 9: Search operations"""

    def setUp(self):
        self.container = ListContainer()
        for val in [1, 3, 3, 5, 7, 9]:
            self.container.add(val)

    def test_contains_true(self):
        self.assertTrue(self.container.contains(3))
        self.assertTrue(self.container.contains(1))
        self.assertTrue(self.container.contains(9))

    def test_contains_false(self):
        self.assertFalse(self.container.contains(2))
        self.assertFalse(self.container.contains(100))

    def test_contains_empty(self):
        container = ListContainer()
        self.assertFalse(container.contains(1))

    def test_count_existing(self):
        self.assertEqual(self.container.count(3), 2)
        self.assertEqual(self.container.count(1), 1)

    def test_count_nonexistent(self):
        self.assertEqual(self.container.count(100), 0)

    def test_count_empty(self):
        container = ListContainer()
        self.assertEqual(container.count(1), 0)

    def test_find_closest_exact_match(self):
        self.assertEqual(self.container.find_closest(5), 5)

    def test_find_closest_between_values(self):
        # Between 3 and 5, closer to 3
        self.assertEqual(self.container.find_closest(4), 3)  # or 5, depends on tie rule

    def test_find_closest_tie_returns_smaller(self):
        container = ListContainer()
        for val in [10, 20]:
            container.add(val)
        # 15 is equidistant from 10 and 20, return smaller
        self.assertEqual(container.find_closest(15), 10)

    def test_find_closest_below_min(self):
        self.assertEqual(self.container.find_closest(-100), 1)

    def test_find_closest_above_max(self):
        self.assertEqual(self.container.find_closest(100), 9)

    def test_find_closest_empty(self):
        container = ListContainer()
        with self.assertRaises(RuntimeError):
            container.find_closest(5)


class TestLevel10SlidingWindow(unittest.TestCase):
    """Level 10: Sliding window median operations"""

    def setUp(self):
        self.container = ListContainer()

    def test_set_window_size(self):
        self.container.set_window_size(3)
        # Should not raise

    def test_set_window_size_invalid(self):
        with self.assertRaises(ValueError):
            self.container.set_window_size(0)
        with self.assertRaises(ValueError):
            self.container.set_window_size(-1)

    def test_add_to_window_basic(self):
        self.container.set_window_size(3)
        self.assertEqual(self.container.add_to_window(1), 1)  # [1]
        self.assertEqual(self.container.add_to_window(3), 1)  # [1, 3] -> median 1
        self.assertEqual(self.container.add_to_window(2), 2)  # [1, 2, 3] -> median 2

    def test_add_to_window_slides(self):
        self.container.set_window_size(3)
        self.container.add_to_window(1)
        self.container.add_to_window(2)
        self.container.add_to_window(3)
        # Window: [1, 2, 3] -> median 2
        self.assertEqual(self.container.add_to_window(10), 3)
        # Window: [2, 3, 10] -> median 3

    def test_add_to_window_without_size_set(self):
        with self.assertRaises(RuntimeError):
            self.container.add_to_window(1)

    def test_sliding_window_size_one(self):
        self.container.set_window_size(1)
        self.assertEqual(self.container.add_to_window(5), 5)
        self.assertEqual(self.container.add_to_window(10), 10)
        self.assertEqual(self.container.add_to_window(3), 3)


class TestLevel11TimeBased(unittest.TestCase):
    """Level 11: Time-based operations"""

    def setUp(self):
        self.container = ListContainer()

    def test_add_with_timestamp(self):
        self.container.add_with_timestamp(10, ts=1)
        self.container.add_with_timestamp(20, ts=2)
        self.container.add_with_timestamp(30, ts=3)
        # Should not raise

    def test_add_with_timestamp_invalid(self):
        with self.assertRaises(ValueError):
            self.container.add_with_timestamp(10, ts=-1)

    def test_get_median_at(self):
        self.container.add_with_timestamp(10, ts=1)
        self.container.add_with_timestamp(30, ts=2)
        self.container.add_with_timestamp(20, ts=3)

        # At ts=1: only [10] -> median 10
        self.assertEqual(self.container.get_median_at(1), 10)
        # At ts=2: [10, 30] -> left-biased median 10
        self.assertEqual(self.container.get_median_at(2), 10)
        # At ts=3: [10, 20, 30] -> median 20
        self.assertEqual(self.container.get_median_at(3), 20)

    def test_get_median_at_no_elements(self):
        self.container.add_with_timestamp(10, ts=5)
        with self.assertRaises(RuntimeError):
            self.container.get_median_at(4)  # No elements at or before ts=4

    def test_get_median_at_empty(self):
        with self.assertRaises(RuntimeError):
            self.container.get_median_at(10)


class TestLevel12UndoRedo(unittest.TestCase):
    """Level 12: Undo/Redo operations"""

    def setUp(self):
        self.container = ListContainer()

    def test_undo_add(self):
        self.container.add(10)
        self.container.add(20)
        self.assertEqual(self.container.get_median(), 10)

        self.assertTrue(self.container.undo())
        # After undo, only [10] remains
        self.assertEqual(self.container.get_median(), 10)

        self.assertTrue(self.container.undo())
        # After undo, empty
        with self.assertRaises(RuntimeError):
            self.container.get_median()

    def test_undo_delete(self):
        self.container.add(10)
        self.container.add(20)
        self.container.delete(10)
        self.assertEqual(self.container.get_median(), 20)

        self.assertTrue(self.container.undo())
        # After undo, [10, 20] restored
        self.assertEqual(self.container.get_median(), 10)

    def test_undo_nothing(self):
        self.assertFalse(self.container.undo())

    def test_redo_after_undo(self):
        self.container.add(10)
        self.container.add(20)
        self.container.undo()  # removes 20
        self.assertEqual(self.container.get_median(), 10)

        self.assertTrue(self.container.redo())
        # After redo, [10, 20] restored
        self.assertEqual(self.container.get_median(), 10)

    def test_redo_nothing(self):
        self.assertFalse(self.container.redo())

    def test_redo_cleared_after_new_operation(self):
        self.container.add(10)
        self.container.undo()
        self.container.add(20)  # New operation clears redo stack
        self.assertFalse(self.container.redo())


class TestLevel13WeightedOperations(unittest.TestCase):
    """Level 13: Weighted operations"""

    def setUp(self):
        self.container = ListContainer()

    def test_add_weighted(self):
        self.container.add_weighted(10, weight=3)
        # Conceptually [10, 10, 10]
        self.assertEqual(self.container.get_weighted_median(), 10)

    def test_add_weighted_invalid(self):
        with self.assertRaises(ValueError):
            self.container.add_weighted(10, weight=0)
        with self.assertRaises(ValueError):
            self.container.add_weighted(10, weight=-1)

    def test_get_weighted_median(self):
        self.container.add_weighted(1, weight=1)
        self.container.add_weighted(10, weight=5)
        self.container.add_weighted(100, weight=1)
        # Conceptually: [1, 10, 10, 10, 10, 10, 100]
        # Median index (7-1)//2 = 3 -> value is 10
        self.assertEqual(self.container.get_weighted_median(), 10)

    def test_get_weighted_median_empty(self):
        with self.assertRaises(RuntimeError):
            self.container.get_weighted_median()

    def test_weighted_even_total_weight(self):
        self.container.add_weighted(1, weight=2)
        self.container.add_weighted(10, weight=2)
        # Conceptually: [1, 1, 10, 10] -> left-biased median is 1
        self.assertEqual(self.container.get_weighted_median(), 1)


class TestLevel14HistoryAndMerge(unittest.TestCase):
    """Level 14: History and merge operations"""

    def setUp(self):
        self.container = ListContainer()

    def test_get_running_medians(self):
        self.container.add(5)
        self.container.add(2)
        self.container.add(8)
        medians = self.container.get_running_medians()
        # After add(5): [5] -> median 5
        # After add(2): [2, 5] -> left-biased median 2
        # After add(8): [2, 5, 8] -> median 5
        self.assertEqual(medians, [5, 2, 5])

    def test_get_running_medians_empty(self):
        self.assertEqual(self.container.get_running_medians(), [])

    def test_get_running_medians_ignores_deletes(self):
        self.container.add(5)
        self.container.add(10)
        self.container.delete(5)
        self.container.add(15)
        # Running medians: [5, 5, 10]
        # Note: third is computed on [5, 10, 15] after add(15)
        medians = self.container.get_running_medians()
        self.assertEqual(len(medians), 3)

    def test_merge(self):
        self.container.add(1)
        self.container.add(5)

        other = ListContainer()
        other.add(3)
        other.add(7)

        self.container.merge(other)
        # Merged: [1, 3, 5, 7] -> left-biased median is 3
        self.assertEqual(self.container.get_median(), 3)

    def test_merge_does_not_modify_other(self):
        self.container.add(1)

        other = ListContainer()
        other.add(10)

        self.container.merge(other)
        # Other should still have its original value
        self.assertEqual(other.get_median(), 10)

    def test_merge_empty_into_existing(self):
        self.container.add(5)
        other = ListContainer()
        self.container.merge(other)
        self.assertEqual(self.container.get_median(), 5)

    def test_merge_into_empty(self):
        other = ListContainer()
        other.add(10)
        self.container.merge(other)
        self.assertEqual(self.container.get_median(), 10)

    def test_size(self):
        self.assertEqual(self.container.size(), 0)
        self.container.add(1)
        self.assertEqual(self.container.size(), 1)
        self.container.add(2)
        self.container.add(3)
        self.assertEqual(self.container.size(), 3)
        self.container.delete(2)
        self.assertEqual(self.container.size(), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
