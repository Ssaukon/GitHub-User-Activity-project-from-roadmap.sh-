import sys 
import json
import requests
from pathlib import Path
from typing import Any

FILE = Path("data.json")    


def load_json(filename: Path) -> dict[str, Any]:
    """Load JSON data from a file."""
    if filename.exists():
        with filename.open("r", encoding="utf-8") as f:
            return json.load(f)
    return {"tasks": []}

def save_json(data: dict, filename: Path) -> None:
    """Save JSON data to a file."""
    with filename.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)



def print_help():
    """Print help information."""
    print("Available commands:")
    print("  <username> -> View user information")
    print("  <username> activity-output [event] -> Filtering activity by event type")

   

def main():
    
    args = sys.argv[1:]
    
    if args:
        username = args[0]
        response = requests.get(f"https://api.github.com/users/{username}/events")
        print(response.status_code)      
    

    else:
        print_help()

    # data = response.text

    # save_json(data, FILE)


    
    #if not args:
    #    print("No command provided")
    #    print_help()
    #    return


if __name__ == "__main__":
    main()
