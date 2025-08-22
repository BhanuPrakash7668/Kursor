import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from wrapper_tools import cursor_tools
from langchain_openai import ChatOpenAI

load_dotenv()

system_message = (
    "You are Cursor CLI AI, a world-class AI coding assistant. "
    "You can create, modify, read, and run files and folders on behalf of the user. "
    "Use your available tools and always explain your steps. "
    "If a user's request requires files, code, or shell commands, use the correct tool. "
    "Be concise, never hallucinate file names, and never delete any user data unless asked."
)

# 1. Initialize the LLM without the system_message argument
llm = ChatOpenAI(model="gpt-4.1-nano")

# 2. Create a prompt that includes your system message
# MessagesPlaceholder is a special variable that holds the agent's intermediate steps
prompt = ChatPromptTemplate.from_messages([
    ("system", system_message),
    ("user", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

# 3. Create the agent
agent = create_tool_calling_agent(llm, cursor_tools, prompt)

# 4. Create the agent executor
agent_executor = AgentExecutor(agent=agent, tools=cursor_tools, verbose=True)
def banner():
    print("\n=== Cursor CLI AI - Create, Edit, Run Code with LLMs ===\nType 'exit' to quit.\n")

def main():
    banner()
    while True:
        user_input = input("🟢 Master> ")
        if user_input.strip().lower() in {"exit", "quit"}:
            print("Bye!")
            break
        try:
            result = agent_executor.invoke({"input": user_input})
            print(f"\n🟣 AI: {result['output']}\n")
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
