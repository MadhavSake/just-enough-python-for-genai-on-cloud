# Lesson 15 - Exercise 5 solution: A ChatSession class for AI conversations
# Run: python lesson-15-classes\solutions\ex5_chat_session.py

import json
from dataclasses import asdict, dataclass

VALID_ROLES = ("user", "assistant")


@dataclass
class Message:
    role: str
    content: str


class ChatSession:
    def __init__(self, system: str, max_recent: int = 2):
        self.system = system
        self.max_recent = max_recent
        self.messages: list[Message] = []

    def add_user(self, text: str) -> None:
        self._add("user", text)

    def add_assistant(self, text: str) -> None:
        self._add("assistant", text)

    def _add(self, role: str, text: str) -> None:       # "_" = meant for use inside the class
        text = text.strip()
        if not text:
            raise ValueError("message cannot be empty")
        if role not in VALID_ROLES:
            raise ValueError(f"invalid role {role!r}")
        self.messages.append(Message(role, text))

    def request(self) -> dict:
        """System prompt + the most recent messages, ready to send to an AI API."""
        recent = self.messages[-self.max_recent:]
        return {"system": self.system, "messages": [asdict(m) for m in recent]}

    def estimated_tokens(self) -> int:
        text = self.system + " " + " ".join(m.content for m in self.messages[-self.max_recent:])
        return max(1, len(text) // 4)

    def __len__(self) -> int:
        return len(self.messages)


chat = ChatSession("You are a helpful cloud assistant.", max_recent=2)
chat.add_user("How do I see why a pod restarted?")
chat.add_assistant("Run kubectl describe pod and check the events.")
chat.add_user("  It says OOMKilled. What now?  ")

print(f"Stored messages : {len(chat)}")
print(f"Estimated tokens: {chat.estimated_tokens()}")
print(json.dumps(chat.request(), indent=2))
try:
    chat.add_user("   ")
except ValueError as error:
    print("Rejected:", error)
