import subprocess
from typing import Optional

def run_terminal_command(command: str, working_dir: Optional[str] = None) -> dict:
    """
    Executes a terminal command on the system.

    Args:
        command (str): The shell command to execute.
        working_dir (str, optional): The directory to execute the command in. Defaults to None.

    Returns:
        dict: {
            "status": "success" or "error",
            "output": str (stdout from the command),
            "error_message": str (if any)
        }
    """
    try:
        result = subprocess.run(
            command,
            shell=True,
            cwd=working_dir,
            capture_output=True,
            text=True,
            check=True
        )
        return {
            "status": "success",
            "output": result.stdout.strip()
        }
    except subprocess.CalledProcessError as e:
        return {
            "status": "error",
            "error_message": e.stderr.strip() or str(e)
        }
    except Exception as e:
        return {
            "status": "error",
            "error_message": str(e)
        }