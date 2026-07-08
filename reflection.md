# PawPal+ Project Reflection

## 1. System Design

The app should be able to add pets and their schedules/needs under each specific pet. It should also account for the owner's own personal schedule and any medication or recurring task requirements.

**a. Initial design**

- Briefly describe your initial UML design.
One owner can have many pets, each pet can have many tasks, and each task can have reminders and status updates.
- What classes did you include, and what responsibilities did you assign to each?
The Owner class represents the owner and manages their pets. The Pet class represents a pet and links its care tasks to the owner. The Task class represents a single care activity with timing and frequency. The Scheduler class coordinates owners, pets, tasks, reminders, and reporting.

**b. Design changes**

- Did your design change during implementation?
Yes, several key changes improved flexibility and scalability.
- If yes, describe at least one change and why you made it.
I created a Task class instead of hardcoding task types such as walking_time, feeding_time, and grooming_appointment in a Schedule class. The new Task class with a task_type enum is more flexible because the app can support custom tasks like medication or enrichment without changing the structure.

---

## 2. Scheduling Logic and Tradeoffs

**a. Constraints and priorities**

- What constraints does your scheduler consider?
It considers scheduled time, task priority, task type, and recurrence.
- How did you decide which constraints mattered most?
Time and priority were the most important because they directly affect whether a pet-care plan is practical for the owner.

**b. Tradeoffs**

- Describe one tradeoff your scheduler makes.
The scheduler currently detects conflicts when two tasks share the exact same scheduled time, but it does not yet check for overlapping durations across different start times. This keeps the logic lightweight and easy to understand, which is helpful for a simple pet-care app.
- Why is that tradeoff reasonable for this scenario?
For this project, exact-time conflicts are the most common and most visible issue for the owner, so warning about those first is a practical choice. Checking full overlap ranges would add more complexity and may be more useful once the app grows to support longer or more detailed schedules.

---

## 3. AI Collaboration

**a. How you used AI**

- How did you use AI tools during this project?
I used AI for brainstorming the class design, debugging the scheduler methods, and refactoring repetitive logic.
- What kinds of prompts or questions were most helpful?
Prompts that asked for concrete implementation steps, test cases, and small refactors worked best because they produced focused changes I could review quickly.

**b. Judgment and verification**

- Describe one moment where you did not accept an AI suggestion as-is.
I did not accept a suggestion that made every task recur by default because that would have changed the behavior of one-time tasks.
- How did you evaluate or verify what the AI suggested?
I verified the behavior by writing and running tests, then checking the app output in the terminal to ensure the scheduler still behaved correctly.

---

## 4. Testing and Verification

**a. What you tested**

- What behaviors did you test?
I tested sorting, filtering, recurring-task creation, and conflict detection.
- Why were these tests important?
These behaviors are core to making the schedule easier for the owner to follow and less likely to contain obvious mistakes.

**b. Confidence**

- How confident are you that your scheduler works correctly?
I am fairly confident because the core scheduling behaviors are covered by tests and the app demo prints the expected results.
- What edge cases would you test next if you had more time?
I would test overlapping durations, multi-day recurring tasks, and larger schedules with many pets and tasks.

---

## 5. Reflection

**a. What went well**

- What part of this project are you most satisfied with?
I am most satisfied with the way the scheduler became more helpful for the owner without becoming overly complex.

**b. What you would improve**

- If you had another iteration, what would you improve or redesign?
I would add better overlap detection, more intelligent reminder timing, and a richer user interface.

**c. Key takeaway**

- What is one important thing you learned about designing systems or working with AI on this project?
I learned that small, well-tested features such as sorting and filtering can make a system feel much more useful even before it becomes highly sophisticated.
