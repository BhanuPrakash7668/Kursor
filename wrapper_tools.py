from langchain.tools import tool
from tools import create_folder, write_file, read_file, list_files, delete_file, execute_command

cursor_tools = [
    tool("Create_Folder")(create_folder),
    tool("Write_File")(write_file),
    tool("Read_File")(read_file),
    tool("List_Files")(list_files),
    tool("Delete_File")(delete_file),
    tool("Execute_Command")(execute_command),
]