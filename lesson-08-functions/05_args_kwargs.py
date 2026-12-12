# Lesson 08 - Part 5: *args and **kwargs - any number of arguments
# Run: python lesson-08-functions\05_args_kwargs.py

# *args collects any number of POSITIONAL arguments into a tuple
def total_cost(*costs):
    print("costs =", costs)
    return sum(costs)

print(total_cost(10, 20))          # 30
print(total_cost(5, 5, 5, 5))      # 20

# **kwargs collects any number of KEYWORD arguments into a dict
def make_tags(**tags):
    print("tags =", tags)
    return ", ".join(f"{k}={v}" for k, v in tags.items())

print(make_tags(env="prod", owner="team-a"))

# Combine normal parameters with **kwargs - very common for AI API calls
def ask_ai(question, model="small-model", **options):
    settings = {"model": model, **options}
    return f"Q: {question} | settings: {settings}"

print(ask_ai("What is Kubernetes?"))
print(ask_ai("Explain RAG", model="large-model", temperature=0.2, max_tokens=300))

# The other direction: * and ** UNPACK a list/dict into arguments
def connect(host, port):
    return f"Connecting to {host}:{port}"

address = ["db.internal", 5432]
config = {"host": "cache.internal", "port": 6379}
print(connect(*address))           # same as connect("db.internal", 5432)
print(connect(**config))           # same as connect(host="cache.internal", port=6379)
