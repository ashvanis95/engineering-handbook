from memory import (
    create_database, save_memory, search_semantic_memories
)

create_database()

save_memory("My name is Mark", "Nice to meek you Mark!")
save_memory("I am learning the Python", "Python is useful for AI development")
save_memory("I'm learning about MCP", "MCO allows AI applications to use tools.")
results = search_semantic_memories("What is my name")
print("\n Relevant Memories")
print("--------------------\n", results)
for result in results:
    print("\n Score:", result["score"])
    print("user:", result["user_message"])
    print("assistant:", result["assistant_message"])