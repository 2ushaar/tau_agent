import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    try:
        abs_wkg_dir = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(abs_wkg_dir, file_path))
        if not os.path.commonpath([abs_wkg_dir, target_path]) == abs_wkg_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ['python3', target_path]
        # command.extend(args) # why extend why not something else -- with this args default of None will crash
        if args:
            command.extend(args) # this wont crash when args = None this line is not executed
        process = subprocess.run(command, capture_output=True, text=True, timeout=30)

        # this is incorrect approach bcz the output_str is getting overwritten
        # ur output-building logic overwrites itself, u have to build an outputstring based on CompletedProcess object
        # output_str = ""
        # if not process.returncode == 0:
        #     output_str = f"Process exited with code {process.returncode}: {process.stderr}"
        # if process.stdout == '' and process.stderr == '':
        #     output_str = "No output produced"
        # output_str = f"STDOUT: {process.stdout}\nSTDERR: {process.stderr}" 
        # return output_str

        output_str = []
        if process.returncode != 0:
            output_str.append(f"Process exited with code {process.returncode}")
        if not process.stdout and not process.stderr:
            output_str.append("No output produced.")
        if process.stdout:
            output_str.append(f"STDOUT: {process.stdout}")
        if process.stderr:
            output_str.append(f"STDERR: {process.stderr}")
        return "\n".join(output_str)
    
    # how to 
    except Exception as e:
        return f'Error: executing Python file: {e}'

schema_run_python_file = types.FunctionDeclaration(
    name = 'run_python_file',
    description = "Runs the specified python file. Call this directly if the file name is provided, without checking the directory contents first.",
    parameters = types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file path of the specific file that needs to be run or executed"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="optional arguments that can be passed into run_python_file function",
                items = types.Schema(
                    type=types.Type.STRING
                )
            ),  
        },
    ),
)


