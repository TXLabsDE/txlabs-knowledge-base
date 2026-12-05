import argparse
import json
from urllib.request import urlopen

parser = argparse.ArgumentParser(description="Read Solakon PowerTracker IR")
parser.add_argument("host", help="Tracker IP address or hostname")
args = parser.parse_args()
try:
    with urlopen(f"http://{args.host}/api/v1/status", timeout=10) as response:
        data = json.load(response)["extracted"]
    print(json.dumps(data, indent=2))
except (OSError, ValueError, KeyError) as exc:
    parser.exit(1, f"Read failed: {exc}\n")
