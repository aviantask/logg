import argparse
import datetime
import json
import os
import pathlib
import re
import subprocess
import sys
from logg.parser import parse_file

def get_journal_path(date=None):
    if date is None:
        date = datetime.date.today()
    filename = f"{date.isoformat()}.md"
    return pathlib.Path("journals") / filename

def create_journal(args):
    path = get_journal_path()
    if not path.exists():
        path.write_text(f"# {datetime.date.today().isoformat()}\n\n")
        print(f"Created journal: {path}")
    else:
        print(f"Journal already exists: {path}")

def sync_tags(args):
    journals_dir = pathlib.Path("journals")
    tags_dir = pathlib.Path("tags")
    tags_dir.mkdir(exist_ok=True)
    
    # New: Create todo directory
    todo_dir = pathlib.Path("todo")
    todo_dir.mkdir(exist_ok=True)
    todo_file = todo_dir / "TODO.md"

    # Clean up old tags/todo.md if it exists
    old_todo = tags_dir / "todo.md"
    if old_todo.exists():
        old_todo.unlink()
        print(f"Removed deprecated file: {old_todo}")
    
    all_blocks = []
    for journal_file in journals_dir.glob("*.md"):
        all_blocks.extend(parse_file(journal_file))
    
    # Group blocks by tag
    tag_map = {}
    todo_blocks = [] # Special list for todo blocks

    for block in all_blocks:
        for tag in block.tags:
            if tag == "todo":
                todo_blocks.append(block)
            else:
                if tag not in tag_map:
                    tag_map[tag] = []
                tag_map[tag].append(block)
    
    # Write to tag files (excluding todo)
    for tag, blocks in tag_map.items():
        # Sort blocks by date
        blocks.sort(key=lambda b: b.date)
        
        tag_file = tags_dir / f"{tag}.md"
        content = []
        for block in blocks:
            content.append(block.to_markdown())
        
        tag_file.write_text("\n".join(content))
        print(f"Updated tag file: {tag_file}")
    
    # Handle TODO.md
    latest_synced_date = "0000-00-00"
    existing_titles_on_latest_date = set()
    
    if todo_file.exists():
        content = todo_file.read_text()
        lines = content.splitlines()
        current_date_in_todo = None
        
        # Regex for date header in TODO.md: ## YYYY-MM-DD
        date_re = re.compile(r'^## (\d{4}-\d{2}-\d{2})')
        # Regex for block header: # Title ::tags::
        header_re = re.compile(r'^#\s+(.*?)(?:\s+::(.*?)::)?\s*$')

        for line in lines:
            date_match = date_re.match(line)
            if date_match:
                current_date_in_todo = date_match.group(1)
                if current_date_in_todo > latest_synced_date:
                    latest_synced_date = current_date_in_todo
                    existing_titles_on_latest_date = set()
                continue
            
            if current_date_in_todo == latest_synced_date:
                header_match = header_re.match(line)
                if header_match:
                    title = header_match.group(1).strip()
                    existing_titles_on_latest_date.add(title)
    
    # Filter todo blocks
    new_todo_blocks = []
    for b in todo_blocks:
        if b.date > latest_synced_date:
            new_todo_blocks.append(b)
        elif b.date == latest_synced_date:
            if b.title not in existing_titles_on_latest_date:
                new_todo_blocks.append(b)
    
    if new_todo_blocks:
        # Sort by date
        new_todo_blocks.sort(key=lambda b: b.date)
        
        append_content = []
        for block in new_todo_blocks:
            append_content.append(block.to_markdown())
        
        # Append to file
        with open(todo_file, "a") as f:
            if todo_file.stat().st_size > 0:
                 f.write("\n")
            f.write("\n".join(append_content))
            
        print(f"Appended {len(new_todo_blocks)} new blocks to {todo_file}")
    else:
        print(f"No new todo blocks to sync (Latest synced: {latest_synced_date}).")

def review_journals(args):
    # Load config
    viewer = "less"
    viewer_args = []
    config_path = pathlib.Path("config.json")
    if config_path.exists():
        try:
            with open(config_path, "r") as f:
                config = json.load(f)
                viewer = config.get("viewer", "less")
                viewer_args = config.get("viewer_args", [])
        except json.JSONDecodeError:
            print("Warning: Failed to parse config.json, using default viewer (less).")
    
    # Get last 7 journals
    journals_dir = pathlib.Path("journals")
    journal_files = sorted(journals_dir.glob("*.md"), reverse=True)[:7]
    
    if not journal_files:
        print("No journals found.")
        return

    # Concatenate content (reverse the list again to show oldest to newest if desired, 
    # but usually reviews might want chronological. The user said "take up to the last 7", 
    # usually implies the most recent ones. 
    # If I sort DESC to get the last 7, I get [Today, Yesterday, ...].
    # When displaying, it often makes sense to show them Chronologically [Day-6, ..., Yesterday, Today].
    # Let's re-sort them ascending for the display.
    journal_files.sort() 
    
    full_content = ""
    for jf in journal_files:
        # Add a separator or just the file content? 
        # The file content usually starts with # Date, which is good.
        # Maybe add a newline separator to be safe.
        full_content += jf.read_text() + "\n\n"
    
    try:
        # Pipe to viewer
        cmd = [viewer] + viewer_args
        subprocess.run(cmd, input=full_content, text=True, check=True)
    except FileNotFoundError:
        print(f"Error: Viewer '{viewer}' not found. Please install it or check your config.")
    except Exception as e:
        print(f"Error running viewer: {e}")

def main():
    parser = argparse.ArgumentParser(description="Logg - A simple local journal and tag manager.")
    subparsers = parser.add_subparsers(dest="command")

    journal_parser = subparsers.add_parser("journal", help="Create or open today's journal.")
    journal_parser.set_defaults(func=create_journal)

    sync_parser = subparsers.add_parser("sync", help="Sync tags from journals.")
    sync_parser.set_defaults(func=sync_tags)

    review_parser = subparsers.add_parser("review", help="Review the last 7 days of journals.")
    review_parser.set_defaults(func=review_journals)

    args = parser.parse_args()
    if args.command:
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()

