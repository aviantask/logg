# Logg

Logg is a highly simplified, fully local journal and tag manager inspired by LogSeq. It allows you to maintain daily journals in Markdown and automatically groups your entries by tags into separate files.

## Features

- **Daily Journals**: Create and manage daily entries in `journals/YYYY-MM-DD.md`.
- **Structured Content**: Use Markdown headings to group content. Level 1 headings (`# Heading`) define a "block".
- **Tagging**: Add tags to any level 1 heading using the `::tag1,tag2::` syntax.
- **Automated Sync**: Extract and group blocks by tag into `tags/$TAG.md` files, sorted chronologically.

## Prerequisites

- Python 3.10 or higher.

## Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd logg
   ```

2. **Initialize the environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -e .
   ```

## Usage

### Create Today's Journal

Run the following command to create today's journal file in the `journals/` directory:

```bash
logg journal
```

If the file already exists, it will simply notify you. You can then open the file in your favorite Markdown editor (e.g., VS Code, Obsidian, or Vim).

### Writing Entries

In your journal file (`journals/2026-01-14.md`), structure your notes using level 1 headings. Add tags at the end of the heading:

```markdown
# 2026-01-14

# Meeting with Team ::work,meetings::
- Discussed Q1 goals.
- Assigned tasks for the sprint.

# Grocery List ::personal::
- Milk
- Eggs
- Bread
```

### Syncing Tags

To update your tag files, run:

```bash
logg sync
```

This will:
1. Scan all files in the `journals/` directory.
2. Extract blocks (everything from one `# ` heading to the next).
3. Group them by the tags found in the heading.
4. Update/create files in the `tags/` directory (e.g., `tags/work.md`, `tags/personal.md`).
5. Sort entries within each tag file by date in ascending order.

### Weekly Review

To view the last 7 days of journal entries concatenated together:

```bash
logg review
```

By default, this will open the entries in `less`. You can customize the viewer (e.g., to use `glow` for pretty Markdown rendering) by creating a `config.json` file in the project root:

```json
{
    "viewer": "glow",
    "viewer_args": ["--pager"]
}
```

## Project Structure

- `journals/`: Contains your daily journal files.
- `tags/`: Contains automatically generated files for each tag.
- `src/logg/`: The Python source code for the CLI and parser.
- `pyproject.toml`: Project configuration and entry points.