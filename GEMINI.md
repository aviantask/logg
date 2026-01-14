# Logg Project Context

## Project Goal
Implement a highly simplified version of LogSeq which is fully local. The main functionality will be:
1. **Daily journals**: Each day where I have something to write, I'll create a file with today's date in the filename, `YYYY-MM-DD.md`, and write my stuff in it.
2. **Journal content**: Similar to LogSeq, entries will grouped by indentation. In my case that won't be bulleted lists, but Markdown headings. Specifically, Each block is a level 1 heading. Within a level 1 grouping, I can have as many sub levels as I want, but they all belong to the level 1. Each level 1 heading will end with the string `::tag1,tag2,tagN::`. This structure represents tags.
3. **Tags**: There will be a function to parse files and group related content by tag. That is, every level 1 block will be extracted and, based on tag, be put into its own file: `$TAG.md`. The content inside this file will be sorted in ascending order based on date. 
3. **Driver**: A CLI driver will assist in creating daily journals and pulling out content into tag files.

This will be a Python app created inside a venv. 


# Development Principles
## Heuristics 
* Clarity above all else.
* After clarity, simplicity above all else.

## Workflow & Operating Rules
1.  **Kanban Driven**: All work begins by selecting a task from `KANBAN.md`.
2.  **Task Refinement**: Before code is written, we discuss and brainstorm the plan. The task description in `KANBAN.md` must be enriched with steps/substeps based on this discussion.
3.  **Explicit Approval**: Implementation (coding) only begins after the user gives explicit instruction to proceed based on the written plan in `KANBAN.md`.
4.  **Board Updates**: `KANBAN.md` is updated to reflect the current state (Backlog -> In Progress -> Done).
