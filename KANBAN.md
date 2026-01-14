# Kanban Board

## Backlog

## In Progress

## Done
- [x] Implement specialized `todo` sync logic.
- [x] Support arguments for the viewer command in `logg review`.
- [x] Refine `todo` sync logic to handle same-day updates.
    - [x] Create `todo/` directory.
    - [x] Modify `logg sync` to exclude `todo` tag from standard `tags/` generation.
    - [x] Implement `todo/TODO.md` management:
        - [x] Parse `todo/TODO.md` to find the latest synced date (cursor).
        - [x] Filter `todo` blocks from journals: select only if `block.date > latest_synced_date`.
        - [x] Append selected blocks to `todo/TODO.md`.
    - [x] Remove `tags/todo.md` if it exists.
- [x] Initialize Python virtual environment and project dependencies.
- [x] Create project directory structure (e.g., `journals/`, `tags/`, `src/`).
- [x] Implement CLI driver to create daily journal files (`YYYY-MM-DD.md`).
- [x] Implement parser for level 1 Markdown headings and `::tag1,tag2::` syntax.
- [x] Implement logic to extract blocks by tag and generate tag-specific files.
- [x] Ensure tag-specific files are sorted by date in ascending order.
- [x] Implement `logg review` command for weekly reviews.
