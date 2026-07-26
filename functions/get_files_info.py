import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))
        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
    
        dir_contents = os.listdir(target_dir)
        dir_content_info = '\n'.join(map(lambda x: f"- {x}: file_size={os.path.getsize(os.path.join(target_dir, x))} bytes, is_dir={os.path.isdir(os.path.join(target_dir, x))}", dir_contents))
        return f"Result for {"current" if directory == "." else f"'{directory}'"} directory:\n{dir_content_info}"
    except Exception as err:
        return f"Error: {err}"

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}