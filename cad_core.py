"""Read-only engineering tool registry. No CAD or shell execution."""
import math
import json
import sys

def point(v):
    if not isinstance(v, list) or len(v)!=3 or any(type(x) not in (int,float) or not math.isfinite(x) for x in v):
        raise ValueError("Expected three finite numeric coordinates")
    return v

def measure(args):
    a,b=point(args["start"]),point(args["end"])
    d=[y-x for x,y in zip(a,b)]
    h=math.hypot(*d[:2])
    length=math.hypot(*d)
    if not all(map(math.isfinite,[*d,h,length])):
        raise ValueError("Coordinate overflow")
    return {"delta":d,"horizontal":h,"length":length,"units":"drawing units"}

TOOLS={"geometry.line.measure":measure}
def dispatch(request):
    if request.get("tool")=="tools.list":
        return {"tools":[{"name":k,"access":"read"} for k in TOOLS]}
    if request.get("tool") not in TOOLS:
        raise ValueError("Unknown or unauthorised tool")
    return TOOLS[request["tool"]](request["arguments"])

if __name__=="__main__":
    try:
        print(json.dumps({"ok":True,"result":dispatch(json.load(sys.stdin))},allow_nan=False))
    except (ValueError,TypeError,KeyError,AttributeError,OverflowError) as exc:
        print(json.dumps({"ok":False,"error":str(exc)}))
        sys.exit(1)
