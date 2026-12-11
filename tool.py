# Created and owned by Shoukhin.
"""Audit a normalized VLAN membership inventory offline."""
import argparse
import json
import sys

def vlan(value):
    if type(value) is not int or not 1<=value<=4094:
        raise ValueError("VLAN ID must be an integer between 1 and 4094")
    return value

def memberships(values):
    if not isinstance(values,list):
        raise ValueError("VLAN memberships must be arrays")
    parsed=[vlan(v) for v in values]
    if len(set(parsed))!=len(parsed):
        raise ValueError("duplicate VLAN membership")
    return set(parsed)

def audit(vlans,ports):
    declared=memberships(vlans)
    if not isinstance(ports,list):
        raise ValueError("ports must be an array")
    seen=set()
    findings=[]
    for port in ports:
        if not isinstance(port,dict):
            raise ValueError("port must be an object")
        ident=port.get("id")
        if not isinstance(ident,str) or not ident.strip() or ident in seen:
            raise ValueError("port IDs must be unique nonempty strings")
        seen.add(ident)
        mode=port.get("mode")
        if mode not in ("access","trunk"):
            raise ValueError("unsupported port mode")
        if "pvid" not in port:
            raise ValueError("explicit pvid or null required")
        pvid=port["pvid"]
        if pvid is not None:
            pvid=vlan(pvid)
        tagged=memberships(port.get("tagged"))
        untagged=memberships(port.get("untagged"))
        def finding(code,ids=()):
            findings.append({"port":ident,"code":code,"vlans":sorted(ids)})
        unknown=(tagged|untagged|({pvid} if pvid is not None else set()))-declared
        if unknown:
            finding("undeclared_vlan",unknown)
        if tagged & untagged:
            finding("tagging_conflict",tagged & untagged)
        if len(untagged)>1:
            finding("multiple_untagged_vlans",untagged)
        if pvid is None and untagged:
            finding("missing_pvid",untagged)
        if pvid is not None and pvid not in untagged:
            finding("pvid_not_untagged",{pvid})
        if mode=="access":
            if tagged:
                finding("access_tagged_membership",tagged)
            if len(untagged)!=1:
                finding("access_requires_one_untagged",untagged)
            if pvid is None:
                finding("access_requires_pvid")
        elif not tagged and not untagged:
            finding("empty_trunk")
    findings.sort(key=lambda x:(x["port"],x["code"]))
    return {"valid":not findings,"port_count":len(ports),"vlan_count":len(declared),"findings":findings}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    a=parser.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:
            x=json.load(f)
        if not isinstance(x,dict):
            raise ValueError("inventory object required")
        result=audit(x.get("vlans"),x.get("ports"))
        print(json.dumps(result,indent=2))
    except (OSError,ValueError):
        parser.error("invalid VLAN inventory")
    return 0 if result["valid"] else 1

if __name__=="__main__":
    sys.exit(main())
