import json 
import os 
from datetime import datetime

HISTORY_FILE = os.path.expanduser("~/.qrgen_history.json")

def _load_history():
    if not os.path.exist(HISTORY_FILE):
        return []
    try:
        with open(HISTORY_FILE,"r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []
    
def _save_history(history_list):
    with open(HISTORY_FILE,"w") as f:
        json.dump(history_list,indent=4)

def log_generation(command_type, data, output_file):
    """Logs a successfully generated QR code to the history."""
    history = _load_history()
    
    record = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "type": command_type,
        "data": data,
        "file": output_file
    }
    
    history.append(record)
    _save_history(history)

