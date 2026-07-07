# PawPal+ Project Reflection

## 1. System Design

The app should be able to add pet and their schdule/needs under each specific pet.
The app should be able to take into account the owners own personal schdule (time allocation).
The app should be able to track if any pet is on medication or not and have a schdule for 
frequency of doses if applicable.

**a. Initial design**

- Briefly describe your initial UML design.
One owner can have many pets , each pet will have one daily schdule, and each schdule has different reminders, one per task.
- What classes did you include, and what responsibilities did you assign to each?
the owner class represents the owner, pet and where notifications will be sent to,pet class represents a pet and links its schdule to its respective owner,
the schdule class contains a pets daily care schdule with specific times for each task.
**b. Design changes**

- Did your design change during implementation?
Yes.

- If yes, describe at least one change and why you made it.

Created a Task class instead of hardcoding task types. Original design had three fixed fields (walking_time, feeding_time, grooming_appointment) in Schedule. The new Task class with task_type enum is flexible—users can add custom tasks like medication or enrichment without modifying the Schedule class structure.

---

## 2. Scheduling Logic and Tradeoffs

**a. Constraints and priorities**

- What constraints does your scheduler consider (for example: time, priority, preferences)?
- How did you decide which constraints mattered most?

**b. Tradeoffs**

- Describe one tradeoff your scheduler makes.
- Why is that tradeoff reasonable for this scenario?

---

## 3. AI Collaboration

**a. How you used AI**

- How did you use AI tools during this project (for example: design brainstorming, debugging, refactoring)?
- What kinds of prompts or questions were most helpful?

**b. Judgment and verification**

- Describe one moment where you did not accept an AI suggestion as-is.
- How did you evaluate or verify what the AI suggested?

---

## 4. Testing and Verification

**a. What you tested**

- What behaviors did you test?
- Why were these tests important?

**b. Confidence**

- How confident are you that your scheduler works correctly?
- What edge cases would you test next if you had more time?

---

## 5. Reflection

**a. What went well**

- What part of this project are you most satisfied with?

**b. What you would improve**

- If you had another iteration, what would you improve or redesign?

**c. Key takeaway**

- What is one important thing you learned about designing systems or working with AI on this project?
