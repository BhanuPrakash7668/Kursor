import os
import subprocess

def create_folder(folder_name: str) -> str:
    """Creates a new folder at the specified path. Use this to create directories."""

    os.makedirs(folder_name, exist_ok=True)
    return f"Created Folder: {folder_name}"

def write_file(path: str, content: str) -> str:
    """Writes the given content to a file at the specified path. This will create a new file or completely overwrite an existing one."""

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return f"File Written: {path}"

def read_file(path: str) -> str:
    """Reads the entire content of a file located at the specified path and returns it as a string."""

    if not os.path.exists(path):
        return f"File does not exist: {path}"
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
    
def list_files(folder_name: str = ".") -> str:
    """Lists all files and directories within a specified folder. If no folder is provided, it lists the contents of the current directory."""

    files = os.listdir(folder_name)
    return f"Files in {folder_name}: {files}"

def delete_file(path: str) -> str:
    """Deletes a file at the specified path. Use with caution as this action is irreversible."""

    try:
        os.remove(path)
        return f"File deleted: {path}"  
    except Exception as e:
        return str(e)
    
    
def execute_command(command: str) -> str:
    """Executes a command in the system's shell and returns the output. Useful for running scripts, installing packages, or performing general command-line operations."""

    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        output = result.stdout or ""
        error = result.stderr or ""
        return f"OUT:\n{output}\nERR:\n{error}" if error else output
    except Exception as e:
        return str(e)