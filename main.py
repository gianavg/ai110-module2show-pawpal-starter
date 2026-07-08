"""
PawPal+ Main Script
Demonstrates the pet care scheduling system with sample data.
"""

from datetime import datetime, timedelta
from pawpal_system import Scheduler, Owner, Pet, Task, TaskType, TaskFrequency, TaskStatus


def main():
    """Main execution - create sample data and display today's schedule."""
    
    # Create scheduler instance
    scheduler = Scheduler()
    
    # ============ Create Owner ============
    owner = scheduler.add_owner(
        owner_name="Sarah Johnson",
        contact_info="sarah.j@email.com"
    )
    print(f"✓ Owner created: {owner}\n")
    
    # ============ Create Pets ============
    pet1 = scheduler.add_pet(
        owner=owner,
        pet_name="Max",
        breed="Golden Retriever"
    )
    print(f"✓ Pet 1 created: {pet1}")
    
    pet2 = scheduler.add_pet(
        owner=owner,
        pet_name="Luna",
        breed="Siamese Cat"
    )
    print(f"✓ Pet 2 created: {pet2}\n")
    
    # ============ Get Today's Date ============
    today = datetime.now()
    
    # ============ Add Tasks for Max (Dog) ============
    print(f"Adding tasks for {pet1.get_full_name()}:")
    
    morning_walk = scheduler.add_task_to_pet(
        pet=pet1,
        task_name="Morning Walk",
        task_type=TaskType.WALKING,
        duration_minutes=30,
        priority=4,
        scheduled_time=today.replace(hour=7, minute=0, second=0, microsecond=0),
        frequency=TaskFrequency.DAILY
    )
    print(f"  ✓ {morning_walk}")
    
    feeding = scheduler.add_task_to_pet(
        pet=pet1,
        task_name="Breakfast",
        task_type=TaskType.FEEDING,
        duration_minutes=15,
        priority=5,
        scheduled_time=today.replace(hour=8, minute=0, second=0, microsecond=0),
        frequency=TaskFrequency.DAILY
    )
    print(f"  ✓ {feeding}")
    
    afternoon_walk = scheduler.add_task_to_pet(
        pet=pet1,
        task_name="Afternoon Walk",
        task_type=TaskType.WALKING,
        duration_minutes=30,
        priority=3,
        scheduled_time=today.replace(hour=14, minute=30, second=0, microsecond=0),
        frequency=TaskFrequency.DAILY
    )
    print(f"  ✓ {afternoon_walk}")
    
    evening_feed = scheduler.add_task_to_pet(
        pet=pet1,
        task_name="Dinner",
        task_type=TaskType.FEEDING,
        duration_minutes=15,
        priority=5,
        scheduled_time=today.replace(hour=18, minute=0, second=0, microsecond=0),
        frequency=TaskFrequency.DAILY
    )
    print(f"  ✓ {evening_feed}\n")
    
    # ============ Add Tasks for Luna (Cat) ============
    print(f"Adding tasks for {pet2.get_full_name()}:")
    
    feeding_morning = scheduler.add_task_to_pet(
        pet=pet2,
        task_name="Morning Meal",
        task_type=TaskType.FEEDING,
        duration_minutes=10,
        priority=5,
        scheduled_time=today.replace(hour=7, minute=30, second=0, microsecond=0),
        frequency=TaskFrequency.DAILY
    )
    print(f"  ✓ {feeding_morning}")
    
    grooming = scheduler.add_task_to_pet(
        pet=pet2,
        task_name="Brushing",
        task_type=TaskType.GROOMING,
        duration_minutes=20,
        priority=2,
        scheduled_time=today.replace(hour=11, minute=0, second=0, microsecond=0),
        frequency=TaskFrequency.WEEKLY
    )
    print(f"  ✓ {grooming}")
    
    feeding_evening = scheduler.add_task_to_pet(
        pet=pet2,
        task_name="Evening Meal",
        task_type=TaskType.FEEDING,
        duration_minutes=10,
        priority=5,
        scheduled_time=today.replace(hour=19, minute=0, second=0, microsecond=0),
        frequency=TaskFrequency.DAILY
    )
    print(f"  ✓ {feeding_evening}\n")
    
    # ============ Add a few tasks out of order to demonstrate sorting ============
    late_task = scheduler.add_task_to_pet(
        pet=pet1,
        task_name="Evening Checkup",
        task_type=TaskType.CUSTOM,
        duration_minutes=10,
        priority=3,
        scheduled_time=today.replace(hour=20, minute=0, second=0, microsecond=0),
        frequency=TaskFrequency.ONCE
    )
    early_task = scheduler.add_task_to_pet(
        pet=pet1,
        task_name="Midday Snack",
        task_type=TaskType.FEEDING,
        duration_minutes=5,
        priority=4,
        scheduled_time=today.replace(hour=12, minute=15, second=0, microsecond=0),
        frequency=TaskFrequency.DAILY
    )

    # Complete one task so filtering has a visible result
    scheduler.mark_task_complete(early_task)

    # ============ Add conflicting tasks to demonstrate warning detection ============
    conflict_task_1 = scheduler.add_task_to_pet(
        pet=pet1,
        task_name="Medication Check",
        task_type=TaskType.MEDICATION,
        duration_minutes=10,
        priority=5,
        scheduled_time=today.replace(hour=8, minute=0, second=0, microsecond=0),
        frequency=TaskFrequency.ONCE
    )
    conflict_task_2 = scheduler.add_task_to_pet(
        pet=pet2,
        task_name="Vet Reminder",
        task_type=TaskType.CUSTOM,
        duration_minutes=15,
        priority=4,
        scheduled_time=today.replace(hour=8, minute=0, second=0, microsecond=0),
        frequency=TaskFrequency.ONCE
    )

    # ============ Display Today's Schedule ============
    print("\n" + "="*60)
    print("📅 TODAY'S PET CARE SCHEDULE")
    print("="*60)
    print(f"Date: {today.strftime('%A, %B %d, %Y')}\n")
    
    # Display owner summary
    owner_summary = scheduler.get_owner_task_summary(owner)
    print(f"Owner: {owner.owner_name}")
    print(f"Contact: {owner.contact_info}")
    print(f"Total Tasks Today: {owner_summary['total_tasks']}")
    print(f"  • Pending: {owner_summary['pending']}")
    print(f"  • Completed: {owner_summary['completed']}")
    print(f"  • High Priority: {owner_summary['high_priority']}\n")
    
    # Display each pet's schedule
    for pet in owner.pets:
        pet_summary = scheduler.get_pet_task_summary(pet)
        print(f"--- {pet.get_full_name()} ---")
        print(f"Total Tasks: {pet_summary['total_tasks']} | Total Time: {pet_summary['total_duration_minutes']} min")
        print(f"Status: Pending={pet_summary['pending']}, Completed={pet_summary['completed']}")
        
        # Get sorted tasks by time
        sorted_tasks = scheduler.get_daily_schedule(pet)
        for task in sorted_tasks:
            time_str = task.scheduled_time.strftime('%I:%M %p')
            end_time = task.get_end_time().strftime('%I:%M %p')
            priority_indicator = "🔴" if task.priority >= 4 else "🟡" if task.priority == 3 else "🟢"
            print(f"  {priority_indicator} {time_str}-{end_time} | {task.task_name} ({task.duration_minutes}min) - {task.task_type.value}")
        print()

    # ============ Demonstrate sorting and filtering ============
    print("="*60)
    print("🧠 SORTING & FILTERING DEMO")
    print("="*60)
    print("Sorted by time:")
    for task in scheduler.sort_by_time(pet1.tasks):
        print(f"  - {task.task_name}: {task.scheduled_time.strftime('%I:%M %p')}")

    print("\nFiltered to completed tasks:")
    for task in scheduler.filter_tasks(pet1.tasks, status=TaskStatus.COMPLETED):
        print(f"  - {task.task_name} ({task.status.value})")

    print("\nFiltered to tasks for Max:")
    for task in scheduler.filter_tasks(pet1.tasks, pet_name="Max"):
        print(f"  - {task.task_name}")
    print()
    
    # ============ Display System Statistics ============
    print("="*60)
    print("⚠️  CONFLICT CHECK")
    print("="*60)
    for warning in scheduler.detect_conflicts(scheduler.get_all_tasks()):
        print(warning)
    print()

    print("="*60)
    print("📊 SYSTEM STATISTICS")
    print("="*60)
    all_tasks = scheduler.get_all_tasks()
    print(f"Total Owners: {len(scheduler.get_all_owners())}")
    print(f"Total Pets: {len(scheduler.get_all_pets())}")
    print(f"Total Tasks: {len(all_tasks)}")
    print(f"High Priority Tasks: {len(scheduler.get_high_priority_tasks())}")
    print(f"Total Daily Time Required: {sum(t.duration_minutes for t in all_tasks)} minutes")
    print()


if __name__ == "__main__":
    main()
