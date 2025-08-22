# Kursor

Kursor is an AI agent for your terminal that uses the ReAct framework and LangChain to intelligently manage files, write code, and execute shell commands based on your natural language instructions.

## Features

- Natural language interface for file management and code generation
- Executes shell commands safely and efficiently
- Built on top of the LangChain framework for advanced language and tool integration
- Modular design for easy extension with custom tools

## Getting Started

### Prerequisites

- Python 3.11+

### Installation

1. Clone the repository:
   ```powershell
   git clone https://github.com/BhanuPrakash7668/Kursor.git
   cd kursor
   ```

2. Create and activate a virtual environment:
   ```powershell
   python -m venv mycursor
   .\mycursor\Scripts\activate
   ```

3. Install dependencies (includes LangChain and related packages):
   ```powershell
   pip install -r requirements.txt
   ```

### Usage

Run the main agent script:
```powershell
python cursor_agent.py
```


## Project Structure

- `cursor_agent.py` – Main agent logic (leverages LangChain and ReAct)
- `tools.py` – Custom tool definitions
- `wrapper_tools.py` – Tool wrappers and integrations
- `myapp/` – Web frontend (HTML, JS, CSS)  
   _Note: The `myapp` folder and its files were created using Kursor itself, demonstrating its ability to generate and manage project assets via natural language instructions._

## Contributing

Contributions are welcome! Please open issues or submit pull requests.