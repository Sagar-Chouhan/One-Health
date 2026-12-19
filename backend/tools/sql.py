import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app.database.session import engine
from sqlalchemy import text
q = sys.stdin.read()
for stmt in [s for s in q.split(';;') if s.strip()]:
    try:
        with engine.connect() as c:
            r = c.execute(text(stmt))
            if r.returns_rows:
                rows = r.mappings().all()
                if rows:
                    print(' | '.join(rows[0].keys()))
                for row in rows:
                    print(' | '.join(str(v) for v in row.values()))
            c.commit()
        print('--')
    except Exception as e:
        print('ERR:', str(e).split('\n')[0])
