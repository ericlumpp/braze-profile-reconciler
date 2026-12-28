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

TOLERANCE = 86400

def compare(braze, backend, mapping):
    mismatches = []
    for braze_attr, backend_field in mapping.items(): 
        braze_value = braze.get(braze_attr)
        backend_value = backend.get(backend_field)
        if braze_value != backend_value:
            mismatches.append((braze_attr, braze_value, backend_value))
    return mismatches

def within_tolerance(braze_ts, backend_ts):
    braze_epoch, backend_epoch = to_epoch(braze_ts), to_epoch(backend_ts)
    if braze_epoch is None or backend_epoch is None:
        return braze_epoch == backend_epoch
    return abs(backend_epoch - braze_epoch) <= TOLERANCE

def compare_gpc(braze, gpc):
    # drop the date mismatch when the two timestamps are less than TOLERANCE seconds apart
    return [
        (attr, braze_value, gpc_value)
        for attr, braze_value, gpc_value in compare(braze, gpc, GPC_MAP)
        if attr != "preference_center_update_date" or not within_tolerance(braze_value, gpc_value)
    ]

if __name__ == "__main__":
    braze = flatten_braze(load_json("braze"))
    core = load_json("core")
    gpc = load_json("gpc")
    print("Core:", compare(braze, core, CORE_MAP))
    print("GPC:", compare_gpc(braze, gpc))

