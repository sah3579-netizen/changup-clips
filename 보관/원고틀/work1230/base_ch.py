import re
_s=open('/home/claude/work1229/new.py').read()
exec(_s[:_s.index('# ── A 본죽')])
_i=_s.index('def 달력():'); exec(_s[_i:_s.index("import datetime; assert datetime.date(2027,1,25)")])
