import json
from datetime import datetime
from mapping import GPC_MAP, CORE_MAP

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

def compare(braze, backend, mapping):
    mismatches = []
    for braze_attr, backend_field in mapping.items(): 
        braze_value = braze.get(braze_attr)
        backend_value = backend.get(backend_field)
        if braze_value != backend_value:
            mismatches.append((braze_attr, braze_value, backend_value))
    return mismatches

if __name__ == "__main__":
    braze = flatten_braze(load_json("braze"))
    core = load_json("core")
    gpc = load_json("gpc")
    print("Core:", compare(braze, core, CORE_MAP))
    print("GPC:", compare(braze, gpc, GPC_MAP))

