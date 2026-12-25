"""Assemble des vues côte à côte : python3 planche.py largeur colonnes sortie Nom... -> vues/sortie.png"""
import sys
from PIL import Image
larg=int(sys.argv[1]); cols=int(sys.argv[2]); sortie=sys.argv[3]; noms=sys.argv[4:]
ims=[]
for n in noms:
    i=Image.open(f'vues/{n}.png').convert('RGB'); i=i.resize((larg,round(i.height*larg/i.width)),Image.LANCZOS); ims.append(i)
rangs=[ims[k:k+cols] for k in range(0,len(ims),cols)]
H=sum(max(i.height for i in r)+16 for r in rangs); W=cols*larg+(cols-1)*16
o=Image.new('RGB',(W,H),(120,120,130)); y=0
for r in rangs:
    x=0
    for i in r: o.paste(i,(x,y)); x+=larg+16
    y+=max(i.height for i in r)+16
o.save(f'vues/{sortie}.png'); print(o.size)
