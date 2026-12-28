
from fastapi import FastAPI, UploadFile
from fastapi.responses import HTMLResponse
import csv, io
app=FastAPI(title="ReconPro - POS Reconciliation Platform",description="Agency banking reconciliation: match agent vs bank transactions, flag mismatches.",version="1.0.0",contact={"name":"Gabriel Pius Benmoore","url":"https://github.com/peecee007"})
def parse(text):
 return {r["ref"]:float(r["amount"]) for r in csv.DictReader(io.StringIO(text))}
@app.post("/reconcile",tags=["Reconciliation"])
async def reconcile(agent:UploadFile,bank:UploadFile):
 a=parse((await agent.read()).decode()); b=parse((await bank.read()).decode())
 return {"matched":[r for r in a if r in b and a[r]==b[r]],"mismatched":[r for r in a if r in b and a[r]!=b[r]],"missing_in_bank":[r for r in a if r not in b],"agent_total":sum(a.values()),"bank_total":sum(b.values()),"difference":sum(a.values())-sum(b.values())}
@app.get("/demo",tags=["Reconciliation"])
def demo():
 a={"TXN001":5000,"TXN002":2000,"TXN003":10000}; b={"TXN001":5000,"TXN002":2000}
 return {"matched":["TXN001","TXN002"],"mismatched":[],"missing_in_bank":["TXN003"],"agent_total":17000,"bank_total":7000,"difference":10000}
@app.get("/",response_class=HTMLResponse)
def home(): return PAGE
PAGE="""<!doctype html><html><head><title>ReconPro</title><style>body{font-family:Arial;margin:0;background:#07111f;color:#fff}.nav{padding:20px 6%}.logo{font-size:24px;font-weight:800}.logo span{color:#00e5ff}.hero{padding:30px 6%}h1{font-size:44px}.a{color:#00e5ff}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;padding:20px 6%}.card{background:#0d1d33;padding:22px;border-radius:16px}button{background:#00e5ff;border:0;padding:12px 18px;border-radius:9px;font-weight:700}input{margin:10px 0;color:#fff}pre{background:#020a16;padding:16px;margin:0 6% 40px;border-radius:12px;color:#69f0ae}</style></head><body><div class=nav><div class=logo>Recon<span>Pro</span></div></div><div class=hero><h1>Reconcile agents in <span class=a>seconds, not hours.</span></h1><p>Upload agent & bank CSVs. Instantly flag matched, mismatched and missing POS transactions.</p></div><div class=grid><div class=card><h3>Upload & Reconcile</h3><p>Agent CSV</p><input type=file id=agent><p>Bank CSV</p><input type=file id=bank><br><button onclick=go()>Reconcile Now</button></div><div class=card><h3>Live Demo</h3><p>TXN001, TXN002 matched. TXN003 missing in bank.</p><button onclick=demo()>Run Demo</button></div></div><pre id=out>Result...</pre><script>async function demo(){let r=await fetch('/demo');out.textContent=JSON.stringify(await r.json(),null,2)}async function go(){let f=new FormData();f.append('agent',agent.files[0]);f.append('bank',bank.files[0]);let r=await fetch('/reconcile',{method:'POST',body:f});out.textContent=JSON.stringify(await r.json(),null,2)}</script></body></html>"""
