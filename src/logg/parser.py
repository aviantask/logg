import re
import pathlib
from dataclasses import dataclass, field
from typing import List

@dataclass
class Block:
    date: str
    title: str
    tags: List[str]
    content: List[str] = field(default_factory=list)

    def to_markdown(self) -> str:
        tags_str = f"::{','.join(self.tags)}::" if self.tags else ""
        header = f"# {self.title} {tags_str}".strip()
        body = "".join(self.content)
        return f"## {self.date}\n{header}\n{body}\n"

def parse_file(file_path: pathlib.Path) -> List[Block]:
    date_str = file_path.stem
    content = file_path.read_text()
    lines = content.splitlines(keepends=True)
    
    blocks = []
    current_block = None
    
    # Regex to match level 1 heading and tags
    # Example: # My heading ::tag1,tag2::
    header_re = re.compile(r'^#\s+(.*?)(?:\s+::(.*?)::)?\s*$')
    
    for line in lines:
        match = header_re.match(line)
        if match:
            title = match.group(1).strip()
            tags_raw = match.group(2)
            tags = [t.strip() for t in tags_raw.split(',')] if tags_raw else []
            
            # If the title is just the date (as created by 'logg journal'), skip it as a block header
            if title == date_str:
                continue
                
            current_block = Block(date=date_str, title=title, tags=tags)
            blocks.append(current_block)
        elif current_block:
            current_block.content.append(line)
            
    return blocks
