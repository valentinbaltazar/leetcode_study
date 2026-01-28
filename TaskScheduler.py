"""
SPEC: Priority Task Scheduler

Level 1: Basic Queue
- add_task(task_id, priority): Add task with priority (higher = more urgent)
- get_next(): Return and remove highest priority task_id
              Return None if empty

Level 2: Task Updates
- update_priority(task_id, new_priority): Update existing task's priority
- remove_task(task_id): Remove task from queue

Level 3: Scheduled Tasks
- add_scheduled(task_id, priority, ready_time): Task only becomes available at ready_time
- get_next(current_time): Only return tasks where ready_time <= current_time

Level 4: Task Dependencies
- add_dependency(task_id, depends_on_id): task_id cannot run until depends_on_id completes
- complete_task(task_id): Mark task as completed (different from just removing)
- get_next returns only tasks with all dependencies completed
"""

import unittest

class TestTaskScheduler(unittest.TestCase):
    def test_level1_basic_queue(self):
        scheduler = TaskScheduler()
        scheduler.add_task("low", 1)
        scheduler.add_task("high", 10)
        scheduler.add_task("med", 5)
        self.assertEqual(scheduler.get_next(), "high")
        self.assertEqual(scheduler.get_next(), "med")
        self.assertEqual(scheduler.get_next(), "low")
        self.assertIsNone(scheduler.get_next())
    
    def test_level2_updates(self):
        scheduler = TaskScheduler()
        scheduler.add_task("a", 1)
        scheduler.add_task("b", 2)
        scheduler.update_priority("a", 10)
        self.assertEqual(scheduler.get_next(), "a")
        scheduler.add_task("c", 5)
        scheduler.remove_task("c")
        self.assertEqual(scheduler.get_next(), "b")
    
    def test_level3_scheduled_tasks(self):
        scheduler = TaskScheduler()
        scheduler.add_scheduled("future", 10, ready_time=5)
        scheduler.add_task("now", 1)
        # "future" has higher priority but isn't ready yet
        self.assertEqual(scheduler.get_next(current_time=0), "now")
        # No tasks available
        self.assertIsNone(scheduler.get_next(current_time=0))
        # "future" becomes available at time 5
        self.assertEqual(scheduler.get_next(current_time=5), "future")

    def test_level3_multiple_scheduled(self):
        scheduler = TaskScheduler()
        scheduler.add_scheduled("a", 3, ready_time=10)
        scheduler.add_scheduled("b", 5, ready_time=2)
        scheduler.add_scheduled("c", 1, ready_time=2)
        # At time 2, b and c are ready; b has higher priority
        self.assertEqual(scheduler.get_next(current_time=2), "b")
        self.assertEqual(scheduler.get_next(current_time=2), "c")
        # a still not ready at time 2
        self.assertIsNone(scheduler.get_next(current_time=2))
        # a ready at time 10
        self.assertEqual(scheduler.get_next(current_time=10), "a")

    def test_level4_dependencies(self):
        scheduler = TaskScheduler()
        scheduler.add_task("build", 5)
        scheduler.add_task("test", 10)
        # "test" depends on "build"
        scheduler.add_dependency("test", "build")
        # "test" has higher priority but its dependency isn't complete
        self.assertEqual(scheduler.get_next(), "build")
        # "test" still blocked
        scheduler.complete_task("build")
        # Now "test" is unblocked
        self.assertEqual(scheduler.get_next(), "test")

    def test_level4_multiple_dependencies(self):
        scheduler = TaskScheduler()
        scheduler.add_task("a", 1)
        scheduler.add_task("b", 2)
        scheduler.add_task("c", 10)
        scheduler.add_dependency("c", "a")
        scheduler.add_dependency("c", "b")
        # c is blocked by both a and b
        self.assertEqual(scheduler.get_next(), "b")
        scheduler.complete_task("b")
        # c still blocked by a
        self.assertEqual(scheduler.get_next(), "a")
        scheduler.complete_task("a")
        # c now unblocked
        self.assertEqual(scheduler.get_next(), "c")


if __name__ == '__main__':
    unittest.main()
