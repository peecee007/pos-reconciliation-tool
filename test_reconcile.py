from reconcile import reconcile
def test(): assert reconcile({"A":100},{"A":100})["matched"]==["A"]
