from dataclasses import dataclass, field
from datetime import datetime
from typing import List


@dataclass
class Owner:
    """Represents a pet owner."""
    owner_id: int
    owner_name: str
    contact_info: str
    pets: List['Pet'] = field(default_factory=list)
    notifications: List['Notification'] = field(default_factory=list)


@dataclass
class Pet:
    """Represents a pet."""
    pet_id: int
    pet_name: str
    breed: str
    owner_id: int
    schedule: 'Schedule' = None


@dataclass
class Schedule:
    """Represents a pet's daily schedule."""
    schedule_id: int
    pet_id: int
    walking_time: datetime = None
    feeding_time: datetime = None
    grooming_appointment: datetime = None
    reminders: List['Reminder'] = field(default_factory=list)


@dataclass
class Reminder:
    """Represents a reminder for pet care tasks."""
    reminder_id: int
    schedule_id: int
    reminder_type: str
    reminder_time: datetime
    notification: 'Notification' = None


@dataclass
class Notification:
    """Represents a notification sent to an owner."""
    notification_id: int
    owner_id: int
    message: str
    created_at: datetime = field(default_factory=datetime.now)


# Main PawPal System class
class PawPalSystem:
    """Main system for managing pet care schedules and notifications."""

    def __init__(self):
        self.owners: List[Owner] = []
        self.pets: List[Pet] = []
        self.schedules: List[Schedule] = []
        self.reminders: List[Reminder] = []
        self.notifications: List[Notification] = []

    def add_owner(self, owner: Owner) -> None:
        """Add a new owner to the system."""
        pass

    def add_pet(self, pet: Pet) -> None:
        """Add a new pet to the system."""
        pass

    def add_schedule(self, schedule: Schedule) -> None:
        """Add a new schedule to the system."""
        pass

    def add_reminder(self, reminder: Reminder) -> None:
        """Add a new reminder to the system."""
        pass

    def send_notification(self, notification: Notification) -> None:
        """Send a notification to an owner."""
        pass
