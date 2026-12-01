import glob
from PIL import Image, ImageChops, ImageFilter
for f in sorted(glob.glob('ui/*-n.png')):
    k=f[3:-6]; n=Image.open(f).convert('RGB'); b=Image.open(f'ui/{k}-b.png').convert('RGB'); r,g,bl=ImageChops.subtract(b,n).split(); a=ImageChops.invert(ImageChops.darker(ImageChops.darker(r,g),bl)); ab,nb=a.tobytes(),n.tobytes(); o=bytearray(len(ab)*4)
    for i,al in enumerate(ab):
        if al>3:
            j=i*3; q=i*4; o[q]=min(255,nb[j]*255//al); o[q+1]=min(255,nb[j+1]*255//al); o[q+2]=min(255,nb[j+2]*255//al); o[q+3]=al
    Image.frombytes('RGBA',n.size,bytes(o)).save(f'ui/{k}.png'); print(k,n.size)
