import sqlite3,unittest
from datetime import date
from main import init_db,add_item,consume,expiring
class PantryTests(unittest.TestCase):
 def setUp(self): self.db=sqlite3.connect(":memory:"); init_db(self.db)
 def test_add_and_expiring_window(self):
  add_item(self.db,"Rice",2,"kg","2026-01-10")
  self.assertEqual(len(expiring(self.db,date(2026,1,1),9)),1)
  self.assertEqual(len(expiring(self.db,date(2026,1,1),5)),0)
 def test_consume_reduces_quantity(self):
  i=add_item(self.db,"Beans",1,"kg","2026-02-01"); consume(self.db,i,.25)
  self.assertAlmostEqual(self.db.execute("SELECT quantity FROM items").fetchone()[0],.75)
 def test_rejects_over_consumption(self):
  i=add_item(self.db,"Tea",1,"box","2026-02-01")
  with self.assertRaises(ValueError): consume(self.db,i,2)
if __name__=="__main__": unittest.main()
