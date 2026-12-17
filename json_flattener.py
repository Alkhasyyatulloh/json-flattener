import argparse, json, sys
def flatten(obj, sep=".", prefix=""):
    out={}
    if isinstance(obj,dict):
        for k,v in obj.items():
            key=f"{prefix}{sep}{k}" if prefix else str(k)
            out.update(flatten(v,sep,key))
    elif isinstance(obj,list):
        for i,v in enumerate(obj):
            key=f"{prefix}{sep}{i}" if prefix else str(i)
            out.update(flatten(v,sep,key))
    else: out[prefix]=obj
    return out
def main(argv=None):
    p=argparse.ArgumentParser(description="Flatten nested JSON")
    p.add_argument("input",nargs="?"); p.add_argument("--separator",default=".")
    a=p.parse_args(argv)
    data=json.load(open(a.input) if a.input else sys.stdin)
    print(json.dumps(flatten(data,a.separator),indent=2,ensure_ascii=False))
    return 0
if __name__=="__main__": raise SystemExit(main())
