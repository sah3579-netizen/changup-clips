from PIL import Image; import glob
for k,day in (('a','2026-12-28'),('b','2026-12-29')):
    L=sorted(glob.glob(f'/home/claude/apt-numbers/blog/{day}-*/*.png'))
    s=Image.new('RGB',(2000,((len(L)+4)//5)*430),'#777')
    for i,f in enumerate(L):
        m=Image.open(f).convert('RGB'); m.thumbnail((394,422)); s.paste(m,(3+i%5*400,4+i//5*430))
    s.save(f'/tmp/{k}.png')
