# Lesson 15 - Part 5: dataclasses - classes for data, with less typing
# Run: python lesson-15-classes\05_dataclasses.py

import json
from dataclasses import asdict, dataclass, field


# @dataclass writes __init__, __repr__ and == for you, from the fields you list.
@dataclass
class Message:
    role: str
    content: str


@dataclass
class ServerSpec:
    name: str
    cpu: float
    region: str = "ap-south-1"                  # a default value
    tags: list[str] = field(default_factory=list)   # a NEW empty list for each object

    def is_busy(self) -> bool:                  # normal methods work too
        return self.cpu > 90


m = Message("user", "Why is my pod restarting?")
print(m)                                        # readable automatically
print(m.role, "->", m.content)
print(m == Message("user", "Why is my pod restarting?"))   # True: compares the data

s = ServerSpec("web-1", 93.5, tags=["prod", "web"])
print(s, "| busy:", s.is_busy())

# asdict() turns a dataclass into a normal dict -> easy to save as JSON (Lesson 11)
print(json.dumps(asdict(m)))                    # {"role": "user", "content": "..."}

# Each object gets its own tags list (no shared-list bug - see Common mistakes)
a, b = ServerSpec("a", 1), ServerSpec("b", 2)
a.tags.append("prod")
print(a.tags, b.tags)                           # ['prod'] []
