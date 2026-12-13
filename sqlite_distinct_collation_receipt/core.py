
from contextlib import closing
import sqlite3

def run(data):
    values=data["values"]
    if not isinstance(values,list) or len(values)>10000 or any(v is not None and (not isinstance(v,str) or len(v)>1000) for v in values):
        raise ValueError("values")
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE sample(val TEXT)")
        db.executemany("INSERT INTO sample VALUES (?)", ((v,) for v in values))
        counts=db.execute("SELECT COUNT(DISTINCT val COLLATE BINARY), COUNT(DISTINCT val COLLATE NOCASE), COUNT(*)-COUNT(val) FROM sample").fetchone()
    return dict(binary=counts[0],nocase=counts[1],null_count=counts[2])
