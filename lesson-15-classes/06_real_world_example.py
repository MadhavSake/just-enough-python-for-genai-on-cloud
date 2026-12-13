# Lesson 15 - Part 6: Real-world example - classes the way AI SDKs use them
# Run: python lesson-15-classes\06_real_world_example.py

from dataclasses import asdict, dataclass

VALID_ROLES = ("user", "assistant")


@dataclass
class Message:
    role: str
    content: str


class ChatSession:
    """Keeps one conversation: a system prompt plus the message history."""

    def __init__(self, system: str, max_messages: int = 4):
        self.system = system
        self.max_messages = max_messages
        self.messages: list[Message] = []

    def add(self, role: str, content: str) -> None:
        if role not in VALID_ROLES:
            raise ValueError(f"role must be one of {VALID_ROLES}, got {role!r}")
        self.messages.append(Message(role, content.strip()))

    def recent(self) -> list[dict]:
        """The last few messages, as dicts - the format AI APIs expect."""
        return [asdict(m) for m in self.messages[-self.max_messages:]]

    def __len__(self) -> int:                   # lets you use len(session)
        return len(self.messages)


class FakeAIClient:
    """Shaped like a real SDK client: create it once, then call its methods."""

    def __init__(self, model: str):
        self.model = model
        self.calls = 0

    def converse(self, system: str, messages: list[dict]) -> dict:
        self.calls += 1
        question = messages[-1]["content"]
        answer = "Check memory limits." if "pod" in question.lower() else "Add more replicas."
        return {"output": {"text": answer},
                "usage": {"input_tokens": sum(len(m["content"].split()) for m in messages),
                          "output_tokens": len(answer.split())}}


# ---- Using them: this is how SDK code reads ----
client = FakeAIClient(model="small-model")      # like: boto3.client("bedrock-runtime")
chat = ChatSession(system="You are a concise DevOps assistant.", max_messages=2)

for question in ["Why does my pod restart?", "CPU is at 95%, what now?"]:
    chat.add("user", question)
    reply = client.converse(system=chat.system, messages=chat.recent())
    chat.add("assistant", reply["output"]["text"])
    print(f"Q: {question}\nA: {reply['output']['text']}  ({reply['usage']})")

print(f"Messages stored: {len(chat)} | sent last time: {len(chat.recent())} | API calls: {client.calls}")

try:
    chat.add("admin", "delete everything")
except ValueError as error:
    print("Rejected:", error)
