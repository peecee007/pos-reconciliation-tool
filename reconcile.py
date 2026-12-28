import csv,sys
def load(p):
 with open(p) as f: return {r["ref"]:float(r["amount"]) for r in csv.DictReader(f)}
def reconcile(agent,bank):
 matched=[r for r in agent if r in bank and agent[r]==bank[r]]
 mismatched=[r for r in agent if r in bank and agent[r]!=bank[r]]
 missing=[r for r in agent if r not in bank]
 return {"matched":matched,"mismatched":mismatched,"missing_in_bank":missing,
         "agent_total":sum(agent.values()),"bank_total":sum(bank.values())}
if __name__=="__main__":
 print(reconcile(load(sys.argv[1]),load(sys.argv[2])))
