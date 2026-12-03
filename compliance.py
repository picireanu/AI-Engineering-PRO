"""Evaluate explicitly approved project rules; never infer a standard."""
from decimal import Decimal, InvalidOperation

FACTORS={"mm":Decimal("0.001"),"m":Decimal("1"),"%":Decimal("1")}
def number(value):
    if isinstance(value,bool) or not isinstance(value,(str,int,float,Decimal)):
        raise ValueError("Invalid measurement")
    n=Decimal(str(value))
    if not n.is_finite(): raise ValueError("Non-finite measurement")
    return n

def assess(rule, observation):
    result={"rule_id":rule.get("id"),"status":"NOT ASSESSED"}
    required=("id","source","edition","clause","parameter","unit","operator","limit","project_id")
    if any(not rule.get(k) and rule.get(k)!=0 for k in required) or rule.get("approved") is not True:
        return dict(result,reason="Rule not approved or incomplete")
    if observation.get("project_id")!=rule["project_id"] or observation.get("parameter")!=rule["parameter"]:
        return dict(result,reason="Project or parameter mismatch")
    try:
        u,v=observation["unit"],rule["unit"]
        if u not in FACTORS or v not in FACTORS or ((u=="%")!=(v=="%")):
            return dict(result,reason="Incompatible units")
        measured=number(observation["value"])*FACTORS[u]/FACTORS[v]
        limit=number(rule["limit"])
        op=rule["operator"]
        if op not in ("max","min"): return dict(result,reason="Unsupported operator")
        passed=measured<=limit if op=="max" else measured>=limit
        return dict(result,status="PASS" if passed else "FAIL",measured=str(measured),limit=str(limit),unit=v,source=rule["source"],edition=rule["edition"],clause=rule["clause"])
    except (KeyError,ValueError,InvalidOperation,ArithmeticError,TypeError):
        return dict(result,reason="Invalid or missing measurement")
