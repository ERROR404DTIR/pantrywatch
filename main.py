#!/usr/bin/env python3
"""Local pantry inventory with best-before reminders."""
import argparse,sqlite3
from datetime import date,timedelta

def init_db(db):
    db.execute("CREATE TABLE IF NOT EXISTS items(id INTEGER PRIMARY KEY,name TEXT NOT NULL,quantity REAL NOT NULL,unit TEXT NOT NULL,best_before TEXT NOT NULL)")
    db.commit()

def add_item(db,name,quantity,unit,best_before):
    name=name.strip(); unit=unit.strip()
    day=date.fromisoformat(best_before)
    if not name or not unit or quantity<=0: raise ValueError("name, unit and positive quantity are required")
    cur=db.execute("INSERT INTO items(name,quantity,unit,best_before) VALUES(?,?,?,?)",(name,float(quantity),unit,day.isoformat()))
    db.commit(); return cur.lastrowid

def consume(db,item_id,amount):
    row=db.execute("SELECT quantity FROM items WHERE id=?",(item_id,)).fetchone()
    if row is None: raise ValueError("item not found")
    if amount<=0 or amount>row[0]: raise ValueError("amount must be positive and not exceed current quantity")
    db.execute("UPDATE items SET quantity=? WHERE id=?",(round(row[0]-amount,3),item_id)); db.commit()

def expiring(db,from_day=None,days=7):
    if days<0: raise ValueError("days cannot be negative")
    start=(from_day or date.today()).isoformat(); end=((from_day or date.today())+timedelta(days=days)).isoformat()
    return db.execute("SELECT id,name,quantity,unit,best_before FROM items WHERE best_before BETWEEN ? AND ? ORDER BY best_before,name",(start,end)).fetchall()

def main():
    p=argparse.ArgumentParser(description="Track pantry quantities and best-before dates.")
    p.add_argument("--db",default="pantrywatch.db"); sub=p.add_subparsers(dest="cmd",required=True)
    a=sub.add_parser("add"); a.add_argument("name"); a.add_argument("quantity",type=float); a.add_argument("unit"); a.add_argument("best_before")
    e=sub.add_parser("expiring"); e.add_argument("--days",type=int,default=7)
    c=sub.add_parser("consume"); c.add_argument("id",type=int); c.add_argument("amount",type=float)
    sub.add_parser("list")
    args=p.parse_args()
    with sqlite3.connect(args.db) as db:
        init_db(db)
        try:
            if args.cmd=="add": print("Added item",add_item(db,args.name,args.quantity,args.unit,args.best_before))
            elif args.cmd=="consume": consume(db,args.id,args.amount); print("Quantity updated")
            else:
                rows=expiring(db,days=args.days) if args.cmd=="expiring" else db.execute("SELECT id,name,quantity,unit,best_before FROM items ORDER BY best_before").fetchall()
                for r in rows: print(f"{r[0]}  {r[1]}  {r[2]:g} {r[3]}  {r[4]}")
        except (ValueError,sqlite3.Error) as exc: p.error(str(exc))
if __name__=="__main__": main()
