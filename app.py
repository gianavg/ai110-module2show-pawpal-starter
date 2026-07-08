import streamlit as st
from datetime import datetime
from pawpal_system import (
    Scheduler, Owner, Pet, Task, 
    TaskType, TaskFrequency, TaskStatus
)

st.set_page_config(page_title="PawPal+", page_icon="🐾", layout="centered")

# ============ Initialize Session State ============
def initialize_session_state():
    """Initialize default session state on first app load."""
    if "scheduler" not in st.session_state:
        st.session_state.scheduler = Scheduler()
    
    if "owner" not in st.session_state:
        st.session_state.owner = st.session_state.scheduler.add_owner(
            owner_name="Default Owner",
            contact_info="owner@example.com"
        )
    
    if "pets" not in st.session_state:
        st.session_state.pets = []
    
    if "tasks" not in st.session_state:
        st.session_state.tasks = []


def sync_pets_from_scheduler():
    """Keep the UI pet list aligned with the scheduler's live pet objects."""
    if "scheduler" in st.session_state:
        st.session_state.pets = list(st.session_state.scheduler.get_all_pets())

# Call initialization
initialize_session_state()
sync_pets_from_scheduler()

st.title("🐾 PawPal+")

st.markdown(
    """
Welcome to PawPal+, your simple pet-care planning assistant.
Create an owner profile, add your pets, and build a clear daily schedule with confidence.
"""
)



# Display current owner from session state
st.write(f"**Current Owner:** {st.session_state.owner.owner_name}")
st.write(f"**Contact:** {st.session_state.owner.contact_info}")

col1, col2 = st.columns(2)
with col1:
    owner_name = st.text_input("Update owner name", value=st.session_state.owner.owner_name)
with col2:
    owner_contact = st.text_input("Update contact info", value=st.session_state.owner.contact_info)

if st.button("Update Owner"):
    st.session_state.owner.owner_name = owner_name
    st.session_state.owner.contact_info = owner_contact
    st.success("Owner updated!")

st.divider()

# ============ ADD PET SECTION ============
st.subheader("🐶 Add a Pet")
st.caption("Add a new pet to the owner's profile and start building their care plan.")

col1, col2, col3 = st.columns(3)
with col1:
    pet_name = st.text_input("Pet name", value="Mochi", key="pet_name_input")
with col2:
    breed = st.text_input("Breed", value="Labrador", key="breed_input")
with col3:
    species = st.selectbox("Species", ["dog", "cat", "other"], key="species_input")

if st.button("Add Pet", key="add_pet_btn"):
    # Call Scheduler.add_pet() - adds pet to owner and system
    new_pet = st.session_state.scheduler.add_pet(
        owner=st.session_state.owner,
        pet_name=pet_name,
        breed=breed
    )
    sync_pets_from_scheduler()
    st.success(f"✅ Added {new_pet.get_full_name()} to {st.session_state.owner.owner_name}'s pets!")
# Display all pets
if st.session_state.pets:
    st.write(f"**Pets ({len(st.session_state.pets)} total):**")
    for pet in st.session_state.pets:
        col1, col2, col3 = st.columns([2, 2, 1])
        with col1:
            st.write(f"🐾 {pet.pet_name}")
        with col2:
            st.write(f"Breed: {pet.breed}")
        with col3:
            st.write(f"Tasks: {pet.get_task_count()}")
else:
    st.info("No pets yet. Add one above!")

st.divider()

# ============ ADD TASK SECTION ============
st.subheader("📋 Schedule Tasks")
st.caption("Plan walks, meals, grooming, and other care tasks for the day.")

if st.session_state.pets:
    sync_pets_from_scheduler()

    # Select which pet to add task to
    selected_pet = st.selectbox(
        "Select pet for task",
        st.session_state.pets,
        format_func=lambda p: f"{p.pet_name} ({p.breed})",
        key="pet_select"
    )
    
    with st.form("task_form", clear_on_submit=True):
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            task_title = st.text_input("Task name", value="", key="task_name_input")
        with col2:
            task_type = st.selectbox(
                "Task type",
                [TaskType.WALKING, TaskType.FEEDING, TaskType.GROOMING, TaskType.MEDICATION, TaskType.ENRICHMENT],
                key="task_type_input"
            )
        with col3:
            duration = st.number_input("Duration (min)", min_value=5, max_value=240, value=30, key="duration_input")
        with col4:
            priority = st.slider("Priority", 1, 5, 3, key="priority_input")

        task_time = st.time_input("Scheduled time", value=None, key="time_input")
        submitted = st.form_submit_button("Add Task", use_container_width=True)

        if submitted:
            if task_time is None:
                st.error("Please select a time for the task")
            else:
                now = datetime.now()
                scheduled_time = now.replace(hour=task_time.hour, minute=task_time.minute, second=0, microsecond=0)

                new_task = st.session_state.scheduler.add_task_to_pet(
                    pet=selected_pet,
                    task_name=task_title,
                    task_type=task_type,
                    duration_minutes=int(duration),
                    priority=priority,
                    scheduled_time=scheduled_time
                )
                sync_pets_from_scheduler()
                selected_pet = next(
                    pet for pet in st.session_state.pets
                    if pet.pet_id == selected_pet.pet_id
                )
                st.success(f"✅ Task '{task_title}' added to {selected_pet.pet_name}'s schedule!")
    
    # Display tasks for selected pet
    st.write(f"**Tasks for {selected_pet.get_full_name()}:**")
    if selected_pet.get_task_count() > 0:
        sorted_tasks = st.session_state.scheduler.sort_by_time(selected_pet.tasks)
        pending_tasks = st.session_state.scheduler.filter_tasks(sorted_tasks, status=TaskStatus.PENDING)

        tasks_data = []
        for task in pending_tasks:
            tasks_data.append({
                "Time": task.scheduled_time.strftime("%I:%M %p"),
                "Task": task.task_name,
                "Type": task.task_type.value,
                "Duration": f"{task.duration_minutes}m",
                "Priority": task.get_priority_label(),
                "Status": task.status.value
            })

        if tasks_data:
            st.table(tasks_data)
        else:
            st.info("All tasks for this pet are completed.")

        conflicts = st.session_state.scheduler.detect_conflicts(selected_pet.tasks)
        if conflicts:
            st.warning("⚠️ Scheduling conflicts detected")
            for warning in conflicts:
                st.write(f"- {warning}")
    else:
        st.info(f"No tasks yet. Add one above for {selected_pet.pet_name}!")
else:
    st.warning("⚠️ Add a pet first before scheduling tasks!")

st.divider()

st.subheader("Build Schedule")
st.caption("Generate a daily plan from the owner's pets and tasks.")

if st.button("Generate schedule", key="generate_btn"):
    sync_pets_from_scheduler()
    if not st.session_state.pets:
        st.error("❌ No pets yet. Add a pet first!")
    elif all(pet.get_task_count() == 0 for pet in st.session_state.pets):
        st.error("❌ No tasks scheduled. Add tasks to a pet first!")
    else:
        st.success("📅 Schedule Generated!")
        
        # Display owner summary
        owner_summary = st.session_state.scheduler.get_owner_task_summary(st.session_state.owner)
        col1, col2, col3, col4, col5 = st.columns(5)
        with col1:
            st.metric("Total Tasks", owner_summary["total_tasks"])
        with col2:
            st.metric("Pending", owner_summary["pending"])
        with col3:
            st.metric("Completed", owner_summary["completed"])
        with col4:
            st.metric("Overdue", owner_summary["overdue"])
        with col5:
            st.metric("High Priority", owner_summary["high_priority"])
        
        # Display each pet's schedule
        for pet in st.session_state.pets:
            with st.expander(f"📋 {pet.get_full_name()} - Daily Schedule", expanded=True):
                pet_summary = st.session_state.scheduler.get_pet_task_summary(pet)
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.write(f"**Tasks:** {pet_summary['total_tasks']}")
                with col2:
                    st.write(f"**Total Time:** {pet_summary['total_duration_minutes']} min")
                with col3:
                    st.write(f"**High Priority:** {pet_summary['high_priority']}")
                
                # Show tasks in order
                sorted_tasks = st.session_state.scheduler.sort_by_time(pet.tasks)
                pending_tasks = st.session_state.scheduler.filter_tasks(sorted_tasks, status=TaskStatus.PENDING)

                conflicts = st.session_state.scheduler.detect_conflicts(pet.tasks)
                if conflicts:
                    st.warning("⚠️ Scheduling conflicts detected")
                    for warning in conflicts:
                        st.write(f"- {warning}")
                else:
                    st.success("No scheduling conflicts detected.")

                if pending_tasks:
                    schedule_data = []
                    for task in pending_tasks:
                        schedule_data.append({
                            "⏰ Time": task.scheduled_time.strftime("%I:%M %p"),
                            "Task": task.task_name,
                            "Type": task.task_type.value.title(),
                            "Duration": f"{task.duration_minutes} min",
                            "Priority": task.get_priority_label(),
                            "Status": "✅" if task.status == TaskStatus.COMPLETED else "⏳"
                        })
                    st.table(schedule_data)
                else:
                    st.info("No pending tasks scheduled")

st.divider()

with st.expander("📊 System Architecture & Debug Info", expanded=False):
    st.markdown("""
    ### How the UI integrates with `pawpal_system.py`:
    
    **Adding a Pet:**
    - User fills form → Click "Add Pet" → Calls `Scheduler.add_pet(owner, pet_name, breed)`
    - Method returns `Pet` object → Stored in `st.session_state.pets`
    - Owner object is automatically updated via `owner.add_pet()`
    - UI updates to show new pet in dropdown
    
    **Adding a Task:**
    - User selects pet → Fills task form → Click "Add Task" → Calls `Scheduler.add_task_to_pet(...)`
    - Method returns `Task` object → Added directly to `pet.tasks`
    - Task status starts as `PENDING`, can be marked `COMPLETED` or `OVERDUE`
    - UI updates to show task in the dataframe
    
    **Generating Schedule:**
    - Calls `Scheduler.get_owner_task_summary()` → Gets aggregated stats
    - Calls `Scheduler.get_daily_schedule(pet)` → Gets sorted tasks per pet
    - Displays all tasks in order with status, priority, and timing
    """)
    
    st.write("---")
    st.write("### Current Session State:")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Owner Object:**")
        st.json({
            "owner_id": st.session_state.owner.owner_id,
            "name": st.session_state.owner.owner_name,
            "contact": st.session_state.owner.contact_info,
            "pets_in_owner": len(st.session_state.owner.pets),
            "total_tasks_across_pets": len(st.session_state.owner.get_all_tasks())
        })
    
    with col2:
        st.write("**Scheduler Instance:**")
        scheduler_info = {
            "total_owners": len(st.session_state.scheduler.owners),
            "total_pets": len(st.session_state.scheduler.get_all_pets()),
            "total_tasks": len(st.session_state.scheduler.get_all_tasks()),
            "pending_tasks": len(st.session_state.scheduler.get_pending_tasks()),
            "high_priority_tasks": len(st.session_state.scheduler.get_high_priority_tasks())
        }
        st.json(scheduler_info)
    
    if st.session_state.pets:
        st.write("**Pets & Their Tasks:**")
        for pet in st.session_state.pets:
            st.write(f"\n`{pet.get_full_name()}`")
            st.json({
                "pet_id": pet.pet_id,
                "owner_name": pet.owner.owner_name if pet.owner else "None",
                "task_count": pet.get_task_count(),
                "pending_tasks": len(pet.get_pending_tasks()),
                "completed_tasks": len(pet.get_completed_tasks()),
                "tasks": [
                    {
                        "id": t.task_id,
                        "name": t.task_name,
                        "type": t.task_type.value,
                        "time": t.scheduled_time.strftime("%I:%M %p"),
                        "priority": t.get_priority_label(),
                        "status": t.status.value
                    }
                    for t in pet.tasks
                ]
            })
