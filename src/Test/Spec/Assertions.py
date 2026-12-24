# pypurs: raw
import json


def unsafeStringify(x):
    return json.dumps(x, indent=2, default=str)
