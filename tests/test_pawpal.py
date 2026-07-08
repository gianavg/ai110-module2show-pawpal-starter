"""
Unit tests for PawPal+ system.
Tests core functionality of Task and Pet classes.
"""

import unittest
from datetime import datetime, timedelta
import sys
import os

# Add parent directory to path to import pawpal_system
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from pawpal_system import (
    Scheduler, Owner, Pet, Task, 
    TaskType, TaskFrequency, TaskStatus
)


class TestTaskCompletion(unittest.TestCase):
    """Test suite for Task completion functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.task = Task(
            task_id=1,
            task_name="Morning Walk",
            task_type=TaskType.WALKING,
            duration_minutes=30,
            priority=4,
            scheduled_time=datetime.now(),
            frequency=TaskFrequency.DAILY,
            status=TaskStatus.PENDING
        )
    
    def test_task_initial_status_is_pending(self):
        """Verify that newly created tasks have PENDING status."""
        self.assertEqual(self.task.status, TaskStatus.PENDING)
    
    def test_mark_completed_changes_status(self):
        """Verify that calling mark_completed() changes task status to COMPLETED."""
        # Before: Task should be pending
        self.assertEqual(self.task.status, TaskStatus.PENDING)
        self.assertIsNone(self.task.completed_at)
        
        # Call mark_completed()
        self.task.mark_completed()
        
        # After: Task should be completed with timestamp
        self.assertEqual(self.task.status, TaskStatus.COMPLETED)
        self.assertIsNotNone(self.task.completed_at)
        self.assertIsInstance(self.task.completed_at, datetime)
    
    def test_mark_completed_sets_timestamp(self):
        """Verify that mark_completed() sets the completed_at timestamp."""
        time_before = datetime.now()
        self.task.mark_completed()
        time_after = datetime.now()
        
        # Verify timestamp is set and within reasonable bounds
        self.assertIsNotNone(self.task.completed_at)
        self.assertGreaterEqual(self.task.completed_at, time_before)
        self.assertLessEqual(self.task.completed_at, time_after)
    
    def test_mark_overdue_changes_status(self):
        """Verify that calling mark_overdue() changes task status to OVERDUE."""
        self.assertEqual(self.task.status, TaskStatus.PENDING)
        
        self.task.mark_overdue()
        
        self.assertEqual(self.task.status, TaskStatus.OVERDUE)
    
    def test_mark_overdue_only_changes_pending_tasks(self):
        """Verify that mark_overdue() only affects PENDING tasks."""
        # Complete the task first
        self.task.mark_completed()
        self.assertEqual(self.task.status, TaskStatus.COMPLETED)
        
        # Try to mark as overdue
        self.task.mark_overdue()
        
        # Status should remain COMPLETED
        self.assertEqual(self.task.status, TaskStatus.COMPLETED)


class TestTaskAddition(unittest.TestCase):
    """Test suite for adding tasks to pets."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.scheduler = Scheduler()
        self.owner = self.scheduler.add_owner(
            owner_name="Test Owner",
            contact_info="test@example.com"
        )
        self.pet = self.scheduler.add_pet(
            owner=self.owner,
            pet_name="Buddy",
            breed="Labrador"
        )
    
    def test_pet_starts_with_zero_tasks(self):
        """Verify that newly created pets have no tasks."""
        self.assertEqual(self.pet.get_task_count(), 0)
        self.assertTrue(self.pet.is_task_list_empty())
    
    def test_adding_single_task_increases_count(self):
        """Verify that adding a task to a pet increases its task count by 1."""
        initial_count = self.pet.get_task_count()
        self.assertEqual(initial_count, 0)
        
        # Add a task
        task = self.scheduler.add_task_to_pet(
            pet=self.pet,
            task_name="Feeding",
            task_type=TaskType.FEEDING,
            duration_minutes=15,
            priority=5,
            scheduled_time=datetime.now()
        )
        
        # Verify count increased
        new_count = self.pet.get_task_count()
        self.assertEqual(new_count, 1)
        self.assertEqual(new_count, initial_count + 1)
    
    def test_adding_multiple_tasks_increases_count(self):
        """Verify that adding multiple tasks correctly updates task count."""
        self.assertEqual(self.pet.get_task_count(), 0)
        
        # Add first task
        self.scheduler.add_task_to_pet(
            pet=self.pet,
            task_name="Morning Walk",
            task_type=TaskType.WALKING,
            duration_minutes=30,
            priority=4,
            scheduled_time=datetime.now().replace(hour=7)
        )
        self.assertEqual(self.pet.get_task_count(), 1)
        
        # Add second task
        self.scheduler.add_task_to_pet(
            pet=self.pet,
            task_name="Feeding",
            task_type=TaskType.FEEDING,
            duration_minutes=15,
            priority=5,
            scheduled_time=datetime.now().replace(hour=8)
        )
        self.assertEqual(self.pet.get_task_count(), 2)
        
        # Add third task
        self.scheduler.add_task_to_pet(
            pet=self.pet,
            task_name="Grooming",
            task_type=TaskType.GROOMING,
            duration_minutes=45,
            priority=2,
            scheduled_time=datetime.now().replace(hour=14)
        )
        self.assertEqual(self.pet.get_task_count(), 3)
    
    def test_added_task_is_in_pet_tasks_list(self):
        """Verify that added tasks appear in the pet's task list."""
        task = self.scheduler.add_task_to_pet(
            pet=self.pet,
            task_name="Feeding",
            task_type=TaskType.FEEDING,
            duration_minutes=15,
            priority=5,
            scheduled_time=datetime.now()
        )
        
        # Verify task is in the pet's tasks list
        self.assertIn(task, self.pet.tasks)
    
    def test_pet_not_empty_after_adding_task(self):
        """Verify that is_task_list_empty() returns False after adding a task."""
        self.assertTrue(self.pet.is_task_list_empty())
        
        self.scheduler.add_task_to_pet(
            pet=self.pet,
            task_name="Feeding",
            task_type=TaskType.FEEDING,
            duration_minutes=15,
            priority=5,
            scheduled_time=datetime.now()
        )
        
        self.assertFalse(self.pet.is_task_list_empty())
    
    def test_added_task_has_correct_properties(self):
        """Verify that added task has the correct properties."""
        task_name = "Medication"
        task_type = TaskType.MEDICATION
        duration = 10
        priority = 5
        scheduled = datetime.now()
        
        task = self.scheduler.add_task_to_pet(
            pet=self.pet,
            task_name=task_name,
            task_type=task_type,
            duration_minutes=duration,
            priority=priority,
            scheduled_time=scheduled
        )
        
        self.assertEqual(task.task_name, task_name)
        self.assertEqual(task.task_type, task_type)
        self.assertEqual(task.duration_minutes, duration)
        self.assertEqual(task.priority, priority)


class TestSchedulingOrder(unittest.TestCase):
    """Tests for more useful scheduling order in the daily view."""

    def test_same_time_tasks_are_sorted_by_priority(self):
        """Higher-priority tasks should appear first when times are the same."""
        scheduler = Scheduler()
        owner = scheduler.add_owner("Test Owner", "test@example.com")
        pet = scheduler.add_pet(owner=owner, pet_name="Buddy", breed="Labrador")

        same_time = datetime.now().replace(hour=8, minute=0, second=0, microsecond=0)
        low_priority = scheduler.add_task_to_pet(
            pet=pet,
            task_name="Grooming",
            task_type=TaskType.GROOMING,
            duration_minutes=20,
            priority=2,
            scheduled_time=same_time
        )
        high_priority = scheduler.add_task_to_pet(
            pet=pet,
            task_name="Medication",
            task_type=TaskType.MEDICATION,
            duration_minutes=10,
            priority=5,
            scheduled_time=same_time
        )

        ordered = scheduler.get_daily_schedule(pet)

        self.assertEqual(ordered[0], high_priority)
        self.assertEqual(ordered[1], low_priority)


class TestSortingAndFiltering(unittest.TestCase):
    """Tests for sorting tasks by time and filtering them by status or pet name."""

    def setUp(self):
        self.scheduler = Scheduler()
        self.owner = self.scheduler.add_owner("Test Owner", "test@example.com")
        self.pet = self.scheduler.add_pet(owner=self.owner, pet_name="Buddy", breed="Labrador")

    def test_sort_by_time_orders_tasks_by_scheduled_time(self):
        """Tasks should be sorted by their scheduled_time from earliest to latest."""
        later = self.scheduler.add_task_to_pet(
            pet=self.pet,
            task_name="Evening Feed",
            task_type=TaskType.FEEDING,
            duration_minutes=15,
            priority=5,
            scheduled_time=datetime.now().replace(hour=19, minute=0, second=0, microsecond=0)
        )
        earlier = self.scheduler.add_task_to_pet(
            pet=self.pet,
            task_name="Morning Walk",
            task_type=TaskType.WALKING,
            duration_minutes=30,
            priority=4,
            scheduled_time=datetime.now().replace(hour=7, minute=0, second=0, microsecond=0)
        )

        ordered = self.scheduler.sort_by_time(self.pet.tasks)

        self.assertEqual(ordered[0], earlier)
        self.assertEqual(ordered[1], later)

    def test_filter_tasks_by_status_and_pet_name(self):
        """Filtering should support status and pet-name based selection."""
        completed_task = self.scheduler.add_task_to_pet(
            pet=self.pet,
            task_name="Medication",
            task_type=TaskType.MEDICATION,
            duration_minutes=10,
            priority=5,
            scheduled_time=datetime.now().replace(hour=8, minute=0, second=0, microsecond=0)
        )
        pending_task = self.scheduler.add_task_to_pet(
            pet=self.pet,
            task_name="Brushing",
            task_type=TaskType.GROOMING,
            duration_minutes=15,
            priority=2,
            scheduled_time=datetime.now().replace(hour=10, minute=0, second=0, microsecond=0)
        )
        self.scheduler.mark_task_complete(completed_task)

        filtered_by_status = self.scheduler.filter_tasks(self.pet.tasks, status=TaskStatus.COMPLETED)
        filtered_by_pet = self.scheduler.filter_tasks(self.pet.tasks, pet_name="Buddy")

        self.assertEqual(filtered_by_status, [completed_task])
        self.assertEqual(filtered_by_pet, [completed_task, pending_task])


class TestRecurringTasks(unittest.TestCase):
    """Tests that completing recurring tasks creates the next occurrence."""

    def test_daily_task_creates_next_day_instance(self):
        """Completing a daily task should add a new pending task for the next day."""
        scheduler = Scheduler()
        owner = scheduler.add_owner("Test Owner", "test@example.com")
        pet = scheduler.add_pet(owner=owner, pet_name="Buddy", breed="Labrador")

        original = scheduler.add_task_to_pet(
            pet=pet,
            task_name="Breakfast",
            task_type=TaskType.FEEDING,
            duration_minutes=10,
            priority=5,
            scheduled_time=datetime.now().replace(hour=8, minute=0, second=0, microsecond=0),
            frequency=TaskFrequency.DAILY
        )

        scheduler.mark_task_complete(original)

        pending_tasks = [task for task in pet.tasks if task.status == TaskStatus.PENDING]
        self.assertEqual(len(pending_tasks), 1)
        self.assertEqual(pending_tasks[0].task_name, "Breakfast")
        self.assertEqual(pending_tasks[0].frequency, TaskFrequency.DAILY)
        self.assertEqual(pending_tasks[0].scheduled_time.date(), (original.completed_at + timedelta(days=1)).date())

    def test_weekly_task_creates_next_week_instance(self):
        """Completing a weekly task should add a new pending task for the next week."""
        scheduler = Scheduler()
        owner = scheduler.add_owner("Test Owner", "test@example.com")
        pet = scheduler.add_pet(owner=owner, pet_name="Buddy", breed="Labrador")

        original = scheduler.add_task_to_pet(
            pet=pet,
            task_name="Grooming",
            task_type=TaskType.GROOMING,
            duration_minutes=20,
            priority=3,
            scheduled_time=datetime.now().replace(hour=10, minute=0, second=0, microsecond=0),
            frequency=TaskFrequency.WEEKLY
        )

        scheduler.mark_task_complete(original)

        pending_tasks = [task for task in pet.tasks if task.status == TaskStatus.PENDING]
        self.assertEqual(len(pending_tasks), 1)
        self.assertEqual(pending_tasks[0].scheduled_time.date(), (original.completed_at + timedelta(days=7)).date())


class TestFocusedScenarios(unittest.TestCase):
    """A small set of end-to-end tests for the most important behaviors."""

    def test_daily_schedule_orders_tasks_by_time(self):
        """A normal daily setup should produce a clear chronological schedule."""
        scheduler = Scheduler()
        owner = scheduler.add_owner("Test Owner", "test@example.com")
        pet = scheduler.add_pet(owner=owner, pet_name="Buddy", breed="Labrador")

        scheduler.add_task_to_pet(
            pet=pet,
            task_name="Evening Feed",
            task_type=TaskType.FEEDING,
            duration_minutes=15,
            priority=5,
            scheduled_time=datetime.now().replace(hour=19, minute=0, second=0, microsecond=0)
        )
        scheduler.add_task_to_pet(
            pet=pet,
            task_name="Morning Walk",
            task_type=TaskType.WALKING,
            duration_minutes=30,
            priority=4,
            scheduled_time=datetime.now().replace(hour=7, minute=0, second=0, microsecond=0)
        )
        scheduler.add_task_to_pet(
            pet=pet,
            task_name="Afternoon Play",
            task_type=TaskType.ENRICHMENT,
            duration_minutes=20,
            priority=3,
            scheduled_time=datetime.now().replace(hour=15, minute=0, second=0, microsecond=0)
        )

        ordered = scheduler.get_daily_schedule(pet)
        self.assertEqual([task.task_name for task in ordered], ["Morning Walk", "Afternoon Play", "Evening Feed"])
        self.assertEqual(pet.get_task_count(), 3)

    def test_earlier_today_task_is_added_as_pending(self):
        """A task scheduled for an earlier time today should still be added successfully."""
        scheduler = Scheduler()
        owner = scheduler.add_owner("Test Owner", "test@example.com")
        pet = scheduler.add_pet(owner=owner, pet_name="Buddy", breed="Labrador")

        past_time = datetime.now() - timedelta(minutes=10)
        task = scheduler.add_task_to_pet(
            pet=pet,
            task_name="Late Task",
            task_type=TaskType.FEEDING,
            duration_minutes=10,
            priority=3,
            scheduled_time=past_time
        )

        self.assertEqual(task.status, TaskStatus.PENDING)

    def test_same_time_tasks_generate_conflict_warning(self):
        """Tasks scheduled at the same time should be treated as a conflict."""
        scheduler = Scheduler()
        owner = scheduler.add_owner("Test Owner", "test@example.com")
        pet = scheduler.add_pet(owner=owner, pet_name="Buddy", breed="Labrador")

        same_time = datetime.now().replace(hour=8, minute=0, second=0, microsecond=0)
        scheduler.add_task_to_pet(
            pet=pet,
            task_name="Medication",
            task_type=TaskType.MEDICATION,
            duration_minutes=10,
            priority=5,
            scheduled_time=same_time
        )
        scheduler.add_task_to_pet(
            pet=pet,
            task_name="Grooming",
            task_type=TaskType.GROOMING,
            duration_minutes=20,
            priority=2,
            scheduled_time=same_time
        )

        warnings = scheduler.detect_conflicts(pet.tasks)
        self.assertEqual(len(warnings), 1)
        self.assertIn("overlap", warnings[0])

    def test_recurring_daily_task_creates_next_pending_instance(self):
        """Completing a recurring daily task should create the next pending occurrence."""
        scheduler = Scheduler()
        owner = scheduler.add_owner("Test Owner", "test@example.com")
        pet = scheduler.add_pet(owner=owner, pet_name="Buddy", breed="Labrador")

        original = scheduler.add_task_to_pet(
            pet=pet,
            task_name="Breakfast",
            task_type=TaskType.FEEDING,
            duration_minutes=10,
            priority=5,
            scheduled_time=datetime.now().replace(hour=8, minute=0, second=0, microsecond=0),
            frequency=TaskFrequency.DAILY
        )

        scheduler.mark_task_complete(original)

        pending_tasks = [task for task in pet.tasks if task.status == TaskStatus.PENDING]
        self.assertEqual(len(pending_tasks), 1)
        self.assertEqual(pending_tasks[0].task_name, "Breakfast")
        self.assertEqual(pending_tasks[0].scheduled_time, original.scheduled_time + timedelta(days=1))


class TestIntegration(unittest.TestCase):
    """Integration tests combining Task and Pet functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.scheduler = Scheduler()
        self.owner = self.scheduler.add_owner(
            owner_name="Integration Test Owner",
            contact_info="integration@test.com"
        )
    
    def test_complete_workflow(self):
        """Test complete workflow: create owner, pet, add tasks, complete tasks."""
        # Create pet
        pet = self.scheduler.add_pet(
            owner=self.owner,
            pet_name="Charlie",
            breed="Beagle"
        )
        self.assertEqual(pet.get_task_count(), 0)
        
        # Add tasks
        task1 = self.scheduler.add_task_to_pet(
            pet=pet,
            task_name="Walk",
            task_type=TaskType.WALKING,
            duration_minutes=30,
            priority=4,
            scheduled_time=datetime.now()
        )
        task2 = self.scheduler.add_task_to_pet(
            pet=pet,
            task_name="Feed",
            task_type=TaskType.FEEDING,
            duration_minutes=15,
            priority=5,
            scheduled_time=datetime.now()
        )
        
        self.assertEqual(pet.get_task_count(), 2)
        self.assertEqual(len(pet.get_pending_tasks()), 2)
        
        # Complete first task
        self.scheduler.mark_task_complete(task1)
        self.assertEqual(task1.status, TaskStatus.COMPLETED)
        self.assertEqual(len(pet.get_pending_tasks()), 1)
        self.assertEqual(len(pet.get_completed_tasks()), 1)
        
        # Complete second task
        self.scheduler.mark_task_complete(task2)
        self.assertEqual(task2.status, TaskStatus.COMPLETED)
        self.assertEqual(len(pet.get_pending_tasks()), 0)
        self.assertEqual(len(pet.get_completed_tasks()), 2)


if __name__ == '__main__':
    unittest.main()
