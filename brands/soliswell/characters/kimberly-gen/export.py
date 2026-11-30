import os,subprocess,sys
sys.path.insert(0,'/tmp/kim')
from kim import render,bust,EXPR
O='/tmp/kim/out/site'; os.makedirs(O,exist_ok=True)
full={ # name: (pose, expr, ang)
 'kim-point-up':('point','happy',-32),'kim-point-hero':('point','happy',-10),'kim-point':('point','happy',-4),'kim-point-dn':('point','happy',28),'kim-point-dn2':('point','smile',52),
 'kim-present':('present','smile',14),'kim-wave':('wave','happy',None),'kim-hip':('hip','smile',None),'kim-plate':('plate','happy',None),
 'kim-cheer':('cheer','laugh',None),'kim-thumbs':('thumbs','proud',None),'kim-think':('think','hopeful',None),'kim-shrug':('shrug','worried',None),
 'kim-stand':('stand','calm',None)}
for n,(p,e,a) in full.items(): open(f'{O}/{n}.svg','w').write(render(p,e,ang=a))
for e in EXPR: open(f'{O}/kim-b-{e}.svg','w').write(bust(e))
tot=0
for f in sorted(os.listdir(O)): tot+=os.path.getsize(f'{O}/{f}')
print(len(os.listdir(O)),'files',tot//1024,'KB'); print(os.path.getsize(f'{O}/kim-point.svg'))
