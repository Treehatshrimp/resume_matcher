https://idco.dmdc.osd.mil/idco/# Project -1A: Design a Resume-to-Job Matching System

**Course:** CS325

**Work mode:** Individual

**Points:** 120

**Due date:** 10/14 23:59

---

## 1. The problem

A job seeker wants a program that finds jobs that fit their resume. The program should:

1. **Build a dataset of job postings** by collecting them from databases or APIs that you find.
2. **Take the user's resume** as input.
3. **Find the jobs most similar** to the resume.
4. **Show the top results** to the user.

That's all you're given. **Everything else is up to you:** which data sources to use, which tools and technologies to choose, how the matching works, how the system is divided into modules, and the steps to build it.

---

## 2. What this assignment is (and isn't)

This is a **design and planning** assignment. You will **not** write any code. Your job is to show that you understand the problem and can explain, clearly and in your own words, how a working system would be built.

You are acting as the **architect**. A good architect's plan is so clear that a developer (or an AI coding tool) could build the system from it without guessing.

I (TA) will grade whether you:

- understand the problem,
- researched real options and chose sensibly,
- designed a clear architecture,
- know exactly what each part of the system does and what it sends to the other parts, and
- have a realistic plan to build it.

---

## 3. Rules

1. **Everything is handwritten.** All text and all diagrams are written and drawn by hand, in pen or pencil on paper.
2. **Architecture diagrams are hand drawn.** no printouts, no tracing from a screen.
3. **You may use Google, documentation, and AI tools** (ChatGPT, Claude, Gemini, Copilot, or any other) to research and learn. You must:
    - write **in your own words**; copying AI output or web text by hand is still copying;
4. **Be prepared to explain** anything in your submission. I may ask you questions in person, and if you can't explain a part, it may not receive credit.
5. Write your **name and page number on every page.** Label every section with its part number.

---

## 4. How to submit

- Scan or photograph every page clearly, in order, and combine them into **one PDF**.
- Check that every page is readable before submitting. Unreadable pages can't be graded.
- Keep your original paper pages and submit it to me. IMPORTANT

---

## 5. What to include

Answer every part. Length guides are approximate; clarity matters more than length. Quality matters not quantity but should be understandable. 

### Part 1: Understanding the problem (about 1 page)

- Explain the problem in your own words. Who would use this system, and why?
- What does "similar" mean for a resume and a job? Give your own definition and an example.
- List the **assumptions** you are making (e.g., which countries, what kinds of jobs, what resume formats).
- What is **in scope** and what is **out of scope** for your design?

### Part 2: Requirements (about 1 page)

- List the **features** your system must have, and some that would be nice to have. Write them as user stories:
  *As a [user], I want to [do something], so that [benefit].*
- List the **qualities** that matter most for this system (for example, speed, privacy, accuracy, cost, simplicity), and explain **why** each matters here.
- List your **constraints** (for example: free tools only, runs on a laptop).

### Part 3: Research and decisions (2 to 4 pages)

Identify **at least four major decisions** you must make to build this system. You decide what they are.

For **each** decision:

1. Describe **at least three options** you found in your research.
2. Compare them: what is good and bad about each **for this problem**?
3. State **which option you chose and why.**
4. State **why you discarded the others.** "It was worse" is not a reason; explain what made it worse for your system.
5. Note **where you found the information**.

### Part 4: Tools and technologies (about 1 page)

Make a handwritten table of every tool, service, library, data source, and technology you plan to use:

| Tool or source | What it is used for | Why you chose it | Cost or limits | What you considered instead |
| --- | --- | --- | --- | --- |

### Part 5: Architecture diagram, Level 1 (1 page, hand drawn)

Draw the **whole system** on one page:

- Every **module** (major part) as a labeled box.
- Every **outside service or data source** the system depends on.
- Every place where **data is stored**.
- **Arrows** between them, each labeled with **what is being sent** (please do not write "data").

Then, on the next page, describe **each module** in one or two sentences: what it is responsible for, what it receives, and what it sends.

### Part 6: Architecture diagrams, Level 2 (hand drawn)

Choose **at least three** modules from your Level 1 diagram. For each one, **zoom in** and draw its internal parts on its own page. Below each drawing, explain:

- what each internal part does,
- how a request moves through the module, and
- what happens inside when something goes wrong.

Your Level 2 drawings must **agree** with your Level 1 drawing.

### Part 7: What the modules send to each other (1 to 2 pages)

For **every arrow** in your Level 1 diagram, describe the information being sent:

- What it contains (list the pieces of information).
- A small **realistic example** of it.
- What the receiving module does if the information is **missing or wrong**.

### Part 8: Data (about 1 page)

- What data does your system store? Where, and in what form?
- How does job data get from its source into your system, and how does it stay up to date?
- How do you handle duplicate or messy job postings?

### Part 9: Walkthroughs (1 to 2 pages)

Describe, step by step, which modules are involved and what they send to each other:

1. **The normal case:** a user gives their resume and receives the top results.
2. **Something goes wrong:** choose one failure (for example, a data source is down, or the resume can't be read) and describe what your system does.

You may add a hand-drawn diagram to show the order of steps.


### Part 10: Risks, privacy (about 1 page)

- What could go wrong in building or running this system? List at least four risks and what you would do about each.
- A resume contains personal information. Where does it go in your system, who could see it, and how do you protect it?
- What rules do your data sources have about how their data may be used?
- Could your system treat some job seekers unfairly? How?

### Part 11: Reflection (about 1 page)

- **Reflection:** What was the hardest decision, and why? What did you learn about designing software? Where did Google or AI help you most, and where was the information wrong, unclear, or not right for your situation?

---

## 6. Questions to help you polish your design

You don't need to answer these in writing. Use them to test your own design before you submit. If you can't answer one, your design probably needs more work.

1. In two sentences, what does your system do, and for whom?
2. Can you describe every module's responsibility in one sentence?
3. Can you walk through your Level 1 diagram from the moment a user gives a resume until results appear?
4. Why did you choose your data source over the others? What are its limits and rules?
5. Does your system collect jobs every time someone searches, or ahead of time? Why?
6. What exactly does one module send to the next? Could a teammate build the receiving module from your description alone?
7. Explain your matching method as you would to a friend who doesn't study computer science.
8. Describe a case where your system would show a bad match near the top. Why would that happen?
9. Pick any arrow in your diagram. What happens if the information on it is missing or wrong?
10. How would you add a second data source later? Which modules would change?
11. Does any part of the user's resume leave their computer? Where does it go?
12. How would you prove your results are good?

---

## 7. Grading rubric (120 points)

**Throughout,** I'm looking for evidence that **you understand** the design: your own words, specific details, and reasons for every choice. A simple design you can fully explain will score higher than a complex one you can't.
