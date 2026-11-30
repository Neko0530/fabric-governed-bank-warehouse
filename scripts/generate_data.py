import numpy as np, pandas as pd
rng=np.random.default_rng(7)
cities=["Mumbai","Delhi","Bengaluru","Chennai","Pune","Hyderabad","Kolkata","Ahmedabad"]
branches=pd.DataFrame({"branch_id":range(1,17),"branch_name":[f"{cities[i%8]} {'Central' if i<8 else 'East'}" for i in range(16)],"city":[cities[i%8] for i in range(16)],"region":[["West","North","South","South","West","South","East","West"][i%8] for i in range(16)]})
first=["Aarav","Vivaan","Aditya","Diya","Ananya","Ishaan","Kavya","Rohan","Meera","Arjun","Neha","Karan","Pooja","Rahul","Sneha","Vikram","Isha","Nikhil","Priya","Sanjay"]
last=["Sharma","Patel","Iyer","Nair","Reddy","Gupta","Khan","Das","Mehta","Singh","Kulkarni","Joshi"]
n=5000
cust=pd.DataFrame({"customer_id":range(1,n+1)})
cust["first_name"]=rng.choice(first,n);cust["last_name"]=rng.choice(last,n)
cust["email"]=[f"{f.lower()}.{l.lower()}{i}@examplemail.com" for i,(f,l) in enumerate(zip(cust.first_name,cust.last_name),1)]
cust["phone"]=["9"+str(x) for x in rng.integers(100000000,999999999,n)]
cust["date_of_birth"]=pd.to_datetime("1960-01-01")+pd.to_timedelta(rng.integers(0,16000,n),unit="D")
cust["branch_id"]=rng.integers(1,17,n)
cust["segment"]=rng.choice(["Retail","Premium","Business"],n,p=[.7,.2,.1])
cust["join_date"]=pd.to_datetime("2018-01-01")+pd.to_timedelta(rng.integers(0,2500,n),unit="D")
acc=pd.DataFrame({"account_id":range(1001,1001+7000)})
acc["customer_id"]=np.concatenate([np.arange(1,n+1),rng.integers(1,n+1,2000)])
acc["account_type"]=rng.choice(["Savings","Current","Salary"],7000,p=[.55,.2,.25])
acc["open_date"]=pd.to_datetime("2018-01-01")+pd.to_timedelta(rng.integers(0,2700,7000),unit="D")
acc["status"]=rng.choice(["Active","Dormant","Closed"],7000,p=[.88,.08,.04])
N=200000
t=pd.DataFrame({"transaction_id":range(1,N+1)})
t["account_id"]=rng.choice(acc.account_id,N)
t["txn_timestamp"]=pd.to_datetime("2025-12-01")+pd.to_timedelta(rng.integers(0,365*86400,N),unit="s")
t["txn_type"]=rng.choice(["UPI","Card","ATM","NEFT","Cheque","Cash Deposit"],N,p=[.4,.25,.1,.1,.05,.1])
t["channel"]=rng.choice(["Mobile","Web","Branch","ATM","POS"],N,p=[.4,.15,.15,.1,.2])
t["category"]=rng.choice(["Groceries","Travel","Bills","Shopping","Dining","Salary","Rent","Entertainment","Health"],N)
amt=np.round(rng.lognormal(7,1.1,N),2)
big=rng.random(N)<0.004; amt[big]=np.round(rng.uniform(300000,1500000,big.sum()),2)
t["amount_inr"]=amt
t["direction"]=np.where(t.category=="Salary","Credit",rng.choice(["Debit","Credit"],N,p=[.8,.2]))
t["is_flagged"]=((amt>250000)|(rng.random(N)<0.002)).astype(int)
emp=pd.DataFrame({"employee_id":range(1,17),"employee_name":[f"Manager {i}" for i in range(1,17)],"email":[f"manager{i}@examplebank.com" for i in range(1,17)],"branch_id":range(1,17),"role":"Branch Manager"})
for nme,d in [("branches",branches),("customers",cust),("accounts",acc),("transactions",t),("employees",emp)]:
    d.to_csv(f"{nme}.csv",index=False)
print({k:len(v) for k,v in dict(branches=branches,customers=cust,accounts=acc,transactions=t,employees=emp).items()}, t.is_flagged.sum(), round(t.amount_inr.sum()/1e7,1),"crore")
