import json,sys,subprocess,os
# 쓰기: score.py 창업|아파트 시작 끝  (눈.json을 원본에 더해서 채점)
kind,a,b=sys.argv[1:4]
base=json.load(open('/home/claude/muse-hub/도구/블로그채점_눈.json')); mine=json.load(open('/home/claude/work1230/눈.json')); base.update(mine)
json.dump(base,open('/tmp/eye.json','w'),ensure_ascii=False)
repo={'창업':'changup-clips','아파트':'apt-numbers'}[kind]
r=subprocess.run(['python3','도구/블로그채점.py',kind,f'../{repo}/blog',a,b,'--눈','/tmp/eye.json'],cwd='/home/claude/muse-hub',capture_output=True,text=True)
print(r.stdout[-6000:],r.stderr[-600:])
subprocess.run('git checkout -q -- 도구; git clean -fdq 도구',shell=True,cwd='/home/claude/muse-hub')
