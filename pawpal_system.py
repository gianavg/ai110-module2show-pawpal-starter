"""
PawPal+ System - Core classes for pet care scheduling and management.
Implements Owner, Pet, Task, Schedule entities and Scheduler orchestration.
"""

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import List, Optional
from enum import Enum


class TaskType(Enum):
    """Types of pet care tasks - extensible for custom tasks."""
    WALKING = "walking"
    FEEDING = "feeding"
    GROOMING = "grooming"
    MEDICATION = "medication"
    ENRICHMENT = "enrichment"
    CUSTOM = "custom"


class TaskFrequency(Enum):
    """How often a task repeats."""
    ONCE = "once"
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"
    AS_NEEDED = "as_needed"


class TaskStatus(Enum):
    """Completion status of a task."""
    PENDING = "pending"
    COMPLETED = "completed"
    OVERDUE = "overdue"
    SKIPPED = "skipped"


@dataclass(eq=False)
class Task:
    """Represents a single activity (description, time, frequency, completion status)."""
    task_id: int
    task_name: str
    task_type: TaskType
    duration_minutes: int
    priority: int  # 1-5, where 5 is highest priority
    scheduled_time: datetime
    frequency: TaskFrequency = TaskFrequency.ONCE
    status: TaskStatus = TaskStatus.PENDING
    completed_at: Optional[datetime] = None
    pet: Optional['Pet'] = None

    def get_priority_label(self) -> str:
        """Return human-readable priority label."""
        labels = {1: "Low", 2: "Medium", 3: "High", 4: "Very High", 5: "Critical"}
        return labels.get(self.priority, "Unknown")

    def is_overdue(self, current_time: datetime) -> bool:
        """Check if task should have already been completed."""
        return current_time > self.scheduled_time and self.status == TaskStatus.PENDING

    def mark_completed(self) -> None:
        """Mark task as completed."""
        self.status = TaskStatus.COMPLETED
        self.completed_at = datetime.now()

    def mark_overdue(self) -> None:
        """Mark task as overdue."""
        if self.status == TaskStatus.PENDING:
            self.status = TaskStatus.OVERDUE

    def is_recurring(self) -> bool:
        """Check if this task repeats."""
        return self.frequency != TaskFrequency.ONCE

    def get_end_time(self) -> datetime:
        """Calculate when this task should end."""
        from datetime import timedelta
        return self.scheduled_time + timedelta(minutes=self.duration_minutes)

    def __str__(self) -> str:
        return f"{self.task_name} ({self.task_type.value}) - {self.scheduled_time.strftime('%I:%M %p')} [{self.get_priority_label()}] ({self.status.value})"


@dataclass(eq=False)
class Owner:
    """Manages a pet owner and multiple pets."""
    owner_id: int
    owner_name: str
    contact_info: str
    pets: List['Pet'] = field(default_factory=list)

    def add_pet(self, pet: 'Pet') -> None:
        """Add a pet to this owner."""
        pet.owner = self
        self.pets.append(pet)

    def remove_pet(self, pet_id: int) -> bool:
        """Remove a pet by ID."""
        for i, pet in enumerate(self.pets):
            if pet.pet_id == pet_id:
                self.pets.pop(i)
                return True
        return False

    def get_pet(self, pet_id: int) -> Optional['Pet']:
        """Get a specific pet by ID."""
        for pet in self.pets:
            if pet.pet_id == pet_id:
                return pet
        return None

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks across all owned pets."""
        all_tasks = []
        for pet in self.pets:
            all_tasks.extend(pet.tasks)
        return all_tasks

    def get_all_tasks_by_status(self, status: TaskStatus) -> List[Task]:
        """Get all tasks with a specific status across all pets."""
        return [t for t in self.get_all_tasks() if t.status == status]

    def get_pending_tasks(self) -> List[Task]:
        """Get all pending tasks across all pets."""
        return self.get_all_tasks_by_status(TaskStatus.PENDING)

    def get_overdue_tasks(self) -> List[Task]:
        """Get all overdue tasks across all pets."""
        return self.get_all_tasks_by_status(TaskStatus.OVERDUE)

    def get_completed_tasks(self) -> List[Task]:
        """Get all completed tasks across all pets."""
        return self.get_all_tasks_by_status(TaskStatus.COMPLETED)

    def get_pet_count(self) -> int:
        """Get number of pets owned."""
        return len(self.pets)

    def is_contact_valid(self) -> bool:
        """Check if contact info looks valid (basic check)."""
        return "@" in self.contact_info or any(c.isdigit() for c in self.contact_info)

    def __str__(self) -> str:
        return f"{self.owner_name} ({self.contact_info}) - {self.get_pet_count()} pet(s)"


@dataclass(eq=False)
class Pet:
    """Stores pet details and a list of tasks."""
    pet_id: int
    pet_name: str
    breed: str
    owner: Optional[Owner] = None
    tasks: List[Task] = field(default_factory=list)

    def add_task(self, task: Task) -> None:
        """Add a task to this pet."""
        self.tasks.append(task)

    def remove_task(self, task_id: int) -> bool:
        """Remove a task by ID."""
        for i, task in enumerate(self.tasks):
            if task.task_id == task_id:
                self.tasks.pop(i)
                return True
        return False

    def get_task(self, task_id: int) -> Optional[Task]:
        """Retrieve a specific task by ID."""
        for task in self.tasks:
            if task.task_id == task_id:
                return task
        return None

    def get_tasks_by_type(self, task_type: TaskType) -> List[Task]:
        """Get all tasks of a specific type."""
        return [t for t in self.tasks if t.task_type == task_type]

    def get_tasks_by_status(self, status: TaskStatus) -> List[Task]:
        """Get all tasks with a specific status."""
        return [t for t in self.tasks if t.status == status]

    def get_pending_tasks(self) -> List[Task]:
        """Get all pending tasks."""
        return self.get_tasks_by_status(TaskStatus.PENDING)

    def get_completed_tasks(self) -> List[Task]:
        """Get all completed tasks."""
        return self.get_tasks_by_status(TaskStatus.COMPLETED)

    def get_overdue_tasks(self) -> List[Task]:
        """Get all overdue tasks."""
        return self.get_tasks_by_status(TaskStatus.OVERDUE)

    def get_high_priority_tasks(self) -> List[Task]:
        """Get all high-priority tasks (priority >= 4)."""
        return [t for t in self.tasks if t.priority >= 4]

    def get_tasks_sorted_by_time(self) -> List[Task]:
        """Get all tasks sorted by scheduled time."""
        return sorted(self.tasks, key=lambda t: t.scheduled_time)

    def get_tasks_sorted_by_priority(self) -> List[Task]:
        """Get all tasks sorted by priority (highest first)."""
        return sorted(self.tasks, key=lambda t: t.priority, reverse=True)

    def get_total_duration(self) -> int:
        """Calculate total time needed for all pending tasks in minutes."""
        return sum(t.duration_minutes for t in self.get_pending_tasks())

    def get_task_count(self) -> int:
        """Get number of tasks."""
        return len(self.tasks)

    def is_task_list_empty(self) -> bool:
        """Check if pet has no tasks."""
        return len(self.tasks) == 0

    def get_full_name(self) -> str:
        """Get pet's full identifier."""
        return f"{self.pet_name} the {self.breed}"

    def is_owner_assigned(self) -> bool:
        """Check if pet has an owner assigned."""
        return self.owner is not None

    def mark_all_tasks_complete(self) -> None:
        """Mark all tasks as completed."""
        for task in self.tasks:
            task.mark_completed()

    def __str__(self) -> str:
        owner_name = self.owner.owner_name if self.owner else "No Owner"
        return f"{self.pet_name} ({self.breed}) - Owner: {owner_name} ({self.get_task_count()} tasks)"


@dataclass(eq=False)
class Reminder:
    """Represents a reminder for a specific task."""
    reminder_id: int
    task: Task = None
    pet: Optional[Pet] = None
    reminder_time: datetime = None
    status: TaskStatus = TaskStatus.PENDING
    sent_at: Optional[datetime] = None


@dataclass(eq=False)
class Notification:
    """Represents a notification sent to an owner."""
    notification_id: int
    owner: Optional[Owner] = None
    reminders: List[Reminder] = field(default_factory=list)
    message: str = ""
    created_at: datetime = field(default_factory=datetime.now)
    acknowledged: bool = False


class Scheduler:
    """The 'Brain' that retrieves, organizes, and manages tasks across pets."""

    def __init__(self):
        self.owners: List[Owner] = []
        self.reminders: List[Reminder] = []
        self.notifications: List[Notification] = []
        # ID generators for auto-incrementing
        self._next_owner_id = 1
        self._next_pet_id = 1
        self._next_task_id = 1
        self._next_reminder_id = 1
        self._next_notification_id = 1

    # ============ Owner Operations ============
    def add_owner(self, owner_name: str, contact_info: str) -> Owner:
        """Create and add a new owner to the system."""
        owner = Owner(
            owner_id=self._next_owner_id,
            owner_name=owner_name,
            contact_info=contact_info
        )
        self._next_owner_id += 1
        self.owners.append(owner)
        return owner

    def get_owner(self, owner_id: int) -> Optional[Owner]:
        """Retrieve an owner by ID."""
        for owner in self.owners:
            if owner.owner_id == owner_id:
                return owner
        return None

    def get_all_owners(self) -> List[Owner]:
        """Get all owners in the system."""
        return self.owners

    # ============ Pet Operations ============
    def add_pet(self, owner: Owner, pet_name: str, breed: str) -> Pet:
        """Create and add a new pet to an owner."""
        pet = Pet(
            pet_id=self._next_pet_id,
            pet_name=pet_name,
            breed=breed,
            owner=owner
        )
        self._next_pet_id += 1
        owner.add_pet(pet)
        return pet

    def get_pet(self, pet_id: int) -> Optional[Pet]:
        """Retrieve a pet by ID."""
        for owner in self.owners:
            for pet in owner.pets:
                if pet.pet_id == pet_id:
                    return pet
        return None

    def get_all_pets(self) -> List[Pet]:
        """Get all pets across all owners."""
        all_pets = []
        for owner in self.owners:
            all_pets.extend(owner.pets)
        return all_pets

    # ============ Task Operations ============
    def add_task_to_pet(self, pet: Pet, task_name: str, task_type: TaskType,
                       duration_minutes: int, priority: int, scheduled_time: datetime,
                       frequency: TaskFrequency = TaskFrequency.ONCE) -> Task:
        """Add a task to a pet."""
        task = Task(
            task_id=self._next_task_id,
            task_name=task_name,
            task_type=task_type,
            duration_minutes=duration_minutes,
            priority=priority,
            scheduled_time=scheduled_time,
            frequency=frequency,
            pet=pet
        )
        self._next_task_id += 1
        pet.add_task(task)
        return task

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks across all pets and owners."""
        return [task for pet in self.get_all_pets() for task in pet.tasks]

    def get_all_tasks_by_status(self, status: TaskStatus) -> List[Task]:
        """Get all tasks with a specific status across all pets."""
        return [t for t in self.get_all_tasks() if t.status == status]

    def get_pending_tasks(self) -> List[Task]:
        """Get all pending tasks across the system."""
        return self.get_all_tasks_by_status(TaskStatus.PENDING)

    def get_overdue_tasks(self) -> List[Task]:
        """Get all overdue tasks across the system."""
        return self.get_all_tasks_by_status(TaskStatus.OVERDUE)

    def get_completed_tasks(self) -> List[Task]:
        """Get all completed tasks across the system."""
        return self.get_all_tasks_by_status(TaskStatus.COMPLETED)

    def get_high_priority_tasks(self) -> List[Task]:
        """Get all high-priority tasks (priority >= 4) across the system."""
        return [t for t in self.get_all_tasks() if t.priority >= 4]

    def get_tasks_sorted_by_time(self) -> List[Task]:
        """Get all tasks sorted by scheduled time."""
        return sorted(self.get_all_tasks(), key=lambda t: t.scheduled_time)

    def get_tasks_sorted_by_priority(self) -> List[Task]:
        """Get all tasks sorted by priority (highest first)."""
        return sorted(self.get_all_tasks(), key=lambda t: t.priority, reverse=True)

    def sort_by_time(self, tasks: List[Task]) -> List[Task]:
        """Return a list of tasks ordered from earliest to latest scheduled time.

        This uses the task's scheduled_time attribute as the sorting key, which
        makes the daily schedule easier for the owner to read.
        """
        return sorted(tasks, key=lambda task: task.scheduled_time)

    def filter_tasks(self, tasks: List[Task], status: Optional[TaskStatus] = None,
                     pet_name: Optional[str] = None) -> List[Task]:
        """Filter tasks by completion status and/or pet name.

        The method can be used to quickly isolate pending items, completed items,
        or tasks associated with a specific pet.
        """
        filtered_tasks = tasks
        if status is not None:
            filtered_tasks = [task for task in filtered_tasks if task.status == status]
        if pet_name is not None:
            filtered_tasks = [
                task for task in filtered_tasks
                if task.pet is not None and task.pet.pet_name.lower() == pet_name.lower()
            ]
        return filtered_tasks

    def get_daily_schedule(self, pet: Pet) -> List[Task]:
        """Get all tasks for a pet sorted by time, then by priority for same-time tasks."""
        return sorted(
            pet.tasks,
            key=lambda task: (task.scheduled_time, -task.priority, task.task_name)
        )

    def get_total_daily_time(self, pet: Pet) -> int:
        """Calculate total time needed for all pet's pending tasks."""
        return pet.get_total_duration()

    def detect_conflicts(self, tasks: List[Task]) -> List[str]:
        """Return lightweight warnings for tasks that share the same scheduled time.

        This performs a simple, readable check that helps the owner spot obvious
        scheduling conflicts without interrupting the app flow.
        """
        warnings: List[str] = []
        sorted_tasks = sorted(tasks, key=lambda task: task.scheduled_time)

        for index in range(1, len(sorted_tasks)):
            previous_task = sorted_tasks[index - 1]
            current_task = sorted_tasks[index]

            if previous_task.scheduled_time == current_task.scheduled_time:
                pet_names = [
                    task.pet.pet_name if task.pet is not None else "Unknown"
                    for task in (previous_task, current_task)
                ]
                warnings.append(
                    f"Warning: '{previous_task.task_name}' and '{current_task.task_name}' overlap at {current_task.scheduled_time.strftime('%I:%M %p')} for {', '.join(pet_names)}."
                )

        return warnings

    # ============ Task Completion ============
    def mark_task_complete(self, task: Task) -> None:
        """Mark a task as completed and create the next occurrence for recurring tasks.

        Daily and weekly tasks automatically generate a new pending task for the
        next scheduled interval after the current one is completed.
        """
        task.mark_completed()

        if task.is_recurring() and task.frequency in {TaskFrequency.DAILY, TaskFrequency.WEEKLY}:
            next_time = task.scheduled_time + timedelta(days=1 if task.frequency == TaskFrequency.DAILY else 7)
            new_task = Task(
                task_id=self._next_task_id,
                task_name=task.task_name,
                task_type=task.task_type,
                duration_minutes=task.duration_minutes,
                priority=task.priority,
                scheduled_time=next_time,
                frequency=task.frequency,
                status=TaskStatus.PENDING,
                pet=task.pet
            )
            self._next_task_id += 1
            if task.pet is not None:
                task.pet.add_task(new_task)

    def mark_task_overdue(self, task: Task) -> None:
        """Mark a task as overdue."""
        task.mark_overdue()

    def update_overdue_tasks(self, current_time: datetime) -> List[Task]:
        """Update all pending tasks past their scheduled time to overdue."""
        updated = []
        for task in self.get_pending_tasks():
            if task.is_overdue(current_time):
                task.mark_overdue()
                updated.append(task)
        return updated

    # ============ Reminder Operations ============
    def create_reminder(self, task: Task, pet: Pet, reminder_time: datetime) -> Reminder:
        """Create a reminder for a specific task."""
        reminder = Reminder(
            reminder_id=self._next_reminder_id,
            task=task,
            pet=pet,
            reminder_time=reminder_time,
            status=TaskStatus.PENDING
        )
        self._next_reminder_id += 1
        self.reminders.append(reminder)
        return reminder

    def get_due_reminders(self, current_time: datetime) -> List[Reminder]:
        """Get all reminders due before a specific time."""
        return [r for r in self.reminders 
                if r.status == TaskStatus.PENDING and r.reminder_time <= current_time]

    # ============ Reporting & Analytics ============
    def get_owner_task_summary(self, owner: Owner) -> dict:
        """Get a summary of tasks for an owner."""
        all_tasks = owner.get_all_tasks()
        return {
            "total_tasks": len(all_tasks),
            "pending": len(owner.get_pending_tasks()),
            "completed": len(owner.get_completed_tasks()),
            "overdue": len(owner.get_overdue_tasks()),
            "high_priority": sum(1 for task in all_tasks if task.priority >= 4)
        }

    def get_pet_task_summary(self, pet: Pet) -> dict:
        """Get a summary of tasks for a pet."""
        return {
            "pet_name": pet.pet_name,
            "total_tasks": pet.get_task_count(),
            "pending": len(pet.get_pending_tasks()),
            "completed": len(pet.get_completed_tasks()),
            "overdue": len(pet.get_overdue_tasks()),
            "high_priority": len(pet.get_high_priority_tasks()),
            "total_duration_minutes": pet.get_total_duration()
        }

    def __str__(self) -> str:
        return f"Scheduler - {len(self.owners)} owner(s), {len(self.get_all_pets())} pet(s), {len(self.get_all_tasks())} task(s)"
