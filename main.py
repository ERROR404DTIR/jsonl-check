import sys,json
from pathlib import Path
def validate(t):
 ok=0;err=[]
 for n,l in enumerate(t.splitlines(),1):
  if not l.strip():continue
  try:json.loads(l);ok+=1
  except json.JSONDecodeError as e:err.append(f"line {n}, col {e.colno}: {e.msg}")
 return ok,err
if __name__=="__main__":
 try:n,e=validate(Path(sys.argv[1]).read_text());print("Valid:",n);print("\n".join(e) if e else "All records valid.")
 except Exception as x:print(x);raise SystemExit(2)
 raise SystemExit(bool(e))