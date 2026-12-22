import json
from datetime import datetime

def load_json(path):
    with open(f"data/{path}_profile.json") as f: #defines the folder structure for the .json formats and paths in to make future calls easier in the same file structure
        data = json.load(f)
    return data

def flatten_braze(braze): 
    user = braze["users"][0]
    flat = {**user, **user["custom_attributes"]}
    flat.pop("custom_attributes")
    return {k: (None if v == "" else v) for k, v in flat.items()}

def to_epoch(ts):
    if ts is None: 
        return None
    return int(datetime.fromisoformat(ts).timestamp())

if __name__ == "__main__":
    braze = flatten_braze(load_json("braze"))
    core = load_json("core")
    gpc = load_json("gpc")
    braze["preference_center_update_date"] = to_epoch(braze["preference_center_update_date"])
    gpc["created_at"] = to_epoch(gpc["created_at"])
    print(braze)
    print(core)
    print(gpc)


