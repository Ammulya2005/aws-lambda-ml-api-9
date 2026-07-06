import json
import os
import sys

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.lambda_function import lambda_handler

with open("event.json") as f:
    event = json.load(f)

result = lambda_handler(event, None)

print(result)