import anvil.server
import subprocess
import threading

sshx_link = ""

def _run_sshx():
    global sshx_link
    result = subprocess.run(
        '/tmp/sshx run',
        shell=True,
        capture_output=True,
        text=True,
        timeout=120
    )
    sshx_link = result.stdout + result.stderr

@anvil.server.callable
def run_command(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return {"stdout": result.stdout, "stderr": result.stderr}

@anvil.server.callable
def start_sshx():
    t = threading.Thread(target=_run_sshx, daemon=True)
    t.start()
    return "started"

@anvil.server.callable
def get_link():
    return sshx_link
