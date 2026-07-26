import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not target_dir.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_dir]

        if not args is None:
            command.extend(args)
        
        subprocess_result = subprocess.run(cwd=working_directory, timeout=30, text=True, capture_output=True, args=command)
        result_string = ""
        if subprocess_result.returncode != 0:
            result_string += f"Process exited with code {subprocess_result.returncode}"
        if subprocess_result.stdout is None and subprocess_result.stderr is None:
            result_string += "No output produced"
        else:
            result_string += f"STDOUT: {subprocess_result.stdout}\nSTDERR: {subprocess_result.stderr}"
        return result_string

    except Exception as err:
        return f"Error: executing Python file: {err}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs the specified .py file in the host machine",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path of .py file to execute, relative to the working directory (default is the working directory itself)",
                },
                "args": {
                    "type": "List[String] | None",
                    "description": "Optional additional arguments to pass down for execution",
                },
            },
        },
    },
}