from src.graph.langgraph_agent import (
    build_graph
)

graph = build_graph()

print(
    "\n🚀 Placement Preparation Agent Started\n"
)

user_input = input(
    "Tell me about your preparation status:\n\n"
)

result = graph.invoke(
    {
        "user_input": user_input
    }
)

print("\n====================")
print("DOMAIN")
print("====================")
print(
    result["domain"]
)

print("\n====================")
print("ASSESSMENT")
print("====================")
print(
    result["assessment"]
)

print("\n====================")
print("TODAY'S PLAN")
print("====================")
print(
    result["study_plan"]
)