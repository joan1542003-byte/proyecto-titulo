# Deja las capturas de la app listas para la película: mismo diseño, con el Tag y las apps que se ven en la pantalla.
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageChops
S=os.path.dirname(os.path.abspath(__file__)); F=os.path.expanduser('~/Documents/relevo-repo/10_recursos_visuales/53_presentacion-oficial-examen/fuentes/InstrumentSans-%s.ttf')
abre=lambda n: Image.open([f'{S}/cap/{f}' for f in sorted(os.listdir(S+'/cap')) if f.startswith(n)][0]).convert('RGB')
def ancho(t,f): b=f.getbbox(t); return b[2]-b[0]
def caja_texto(im,c):
    r=im.crop(c); bg=Image.new('RGB',r.size,r.getpixel((1,1))); d=ImageChops.difference(r,bg).convert('L').point(lambda v:255 if v>40 else 0); b=d.getbbox(); return (c[0]+b[0],c[1]+b[1],c[0]+b[2],c[1]+b[3]),r.getpixel((1,1))
def cambia(im,c,viejo,nuevo,peso='Regular',color=(20,19,18),centro=False):
    b,bg=caja_texto(im,c); w=b[2]-b[0]; s=min((x/2 for x in range(50,150)),key=lambda s:abs(ancho(viejo,ImageFont.truetype(F%peso,s))-w)); f=ImageFont.truetype(F%peso,s)
    d=ImageDraw.Draw(im); d.rectangle((b[0]-3,b[1]-3,b[2]+3,b[3]+3),fill=bg); ov=f.getbbox(viejo,anchor='ls'); base=b[3]-ov[3]; x=(b[0]+b[2])/2-ancho(nuevo,f)/2-f.getbbox(nuevo)[0] if centro else b[0]-ov[0]; d.text((x,base),nuevo,font=f,fill=color,anchor='ls'); return s
def barra(im,de='046'):  # barra de estado limpia, sin los íconos del emulador
    px=im.getpixel((540,30)); a=abre('009').crop((0,0,1080,66)); m=ImageChops.difference(a,Image.new('RGB',a.size,a.getpixel((540,30)))).convert('L').point(lambda v:min(255,int(v*1.7))); tinta=(60,58,56); im.paste(Image.new('RGB',a.size,px) if px==im.getpixel((300,30)) else im.crop((300,0,1380,66)).resize((1080,66)) if False else im.crop((0,66,1080,67)).resize((1080,66)),(0,0)); im.paste(Image.new('RGB',a.size,tinta),(0,0),m); return im
def marca_app(app,t):
    im=Image.new('RGBA',(t*4,t*4),(0,0,0,0)); d=ImageDraw.Draw(im); T=t*4
    if app=='TikTok':
        d.ellipse((0,0,T,T),fill=(0,0,0,255))
        def nota(dx,dy,c):
            L=Image.new('RGBA',(T,T),(0,0,0,0)); e=ImageDraw.Draw(L); w=int(T*.085); e.arc((T*.27+dx,T*.42+dy,T*.55+dx,T*.70+dy),0,360,fill=c,width=w); e.rectangle((T*.55-w+dx,T*.20+dy,T*.55+dx,T*.57+dy),fill=c); e.arc((T*.50+dx,T*.02+dy,T*.80+dx,T*.36+dy),85,180,fill=c,width=w); return L
        for dx,dy,c in ((-T*.018,-T*.018,(37,244,238,255)),(T*.018,T*.018,(254,44,85,255)),(0,0,(255,255,255,255))): im.alpha_composite(nota(dx,dy,c))
    else:
        d.ellipse((0,0,T,T),fill=(255,255,255,255)); d.rounded_rectangle((T*.14,T*.27,T*.86,T*.73),T*.13,fill=(255,0,51,255)); d.polygon([(T*.43,T*.39),(T*.43,T*.61),(T*.62,T*.5)],fill=(255,255,255,255))
    return im.resize((t,t),Image.LANCZOS)
def fila_app(im,app,viejo='Clock'):
    cambia(im,(200,650,700,712),viejo,app); bg=im.getpixel((790,690)); ImageDraw.Draw(im).rectangle((840,675,915,745),fill=bg); i=marca_app(app,54); im.paste(i,(850,684),i)
def tag_fila(im,y):  # ícono y texto del Tag en «¿Dónde suena?»
    src=abre('012'); o=src.crop((95,448,185,538)); return o
out=lambda im,n:im.save(f'{S}/ui/{n}.png')
for n,k in (('006','l1'),('007','l1b'),('008','l2'),('009','l3'),('034','d1'),('035','d1b'),('037','d2'),('039','d3')): out(barra(abre(n)),k)
# paso 4
q=abre('010'); b=abre('042'); q.paste(b.crop((40,615,1040,805)),(40,615)); q.paste(b.crop((0,2100,1080,2400)),(0,2100)); fila_app(q,'TikTok'); out(barra(q),'l4'); fila_app(b,'YouTube'); out(barra(b),'d4')
print('listo', os.listdir(S+'/ui'))
M='Medium'
for n,k,app in (('010','l4','TikTok'),('042','d4','YouTube')):
    im=abre(n)
    if n=='010': b=abre('042'); im.paste(b.crop((40,615,1040,805)),(40,615)); im.paste(b.crop((0,2100,1080,2400)),(0,2100))
    cambia(im,(200,650,700,712),'Clock',app,M); bg=im.getpixel((790,690)); ImageDraw.Draw(im).rectangle((840,675,915,745),fill=bg); i=marca_app(app,54); im.paste(i,(850,684),i); out(barra(im),k)
def icono_tag(im,y): o=abre('012').crop((84,448,182,546)); m=Image.new('L',o.size,0); ImageDraw.Draw(m).ellipse((3,3,95,95),fill=255); im.paste(o,(134-49,y-49),m)
for n,k,app,v in (('014','l5','TikTok','15 min en Clock'),('045','d5','YouTube','30 min en Clock')):
    im=abre(n); cambia(im,(200,978,900,1045),v,v.replace('Clock',app),M); cambia(im,(200,1142,900,1208),'Notificaciones','Tag',M); icono_tag(im,1148); out(barra(im),k)
for n,k,l in (('024','l6','en el velador'),('046','d6','en la mesa')):
    im=abre(n); cambia(im,(90,885,900,955),'Sonará en tu teléfono','Sonará en el Tag, '+l,'Regular',(106,101,96)); out(im,k)
for n,k in (('031','l8'),('055','d8')):
    im=abre(n); cambia(im,(300,630,780,700),'Sonó en tu teléfono.','Sonó en el Tag.','Regular',(106,101,96),True); out(barra(im),k)
im=abre('052'); cambia(im,(350,1650,740,1708),'Suena en tu teléfono','Suena en el Tag','SemiBold',(20,19,18),True); out(im,'d7'); out(abre('028'),'l7'); out(abre('032'),'l9'); out(barra(abre('056')),'d8b'); out(abre('057'),'d9'); print('2', len(os.listdir(S+'/ui')))
im=Image.open(S+'/ui/d9.png'); cambia(im,(90,1150,900,1215),'8 s en Clock · sonará en tu teléfono','30 min en YouTube · sonará en el Tag','Regular',(106,101,96)); out(im,'d9')
im=Image.open(S+'/ui/l9.png'); cambia(im,(225,1628,700,1690),'Repetir el último · 10 s','Repetir el último · 15 min','Regular',(106,101,96)); out(im,'l9')
for k in ('l7','d7','l9','l6'):  # sin los íconos del emulador en la barra de estado
    im=Image.open(f'{S}/ui/{k}.png'); im.paste(im.crop((330,10,470,56)),(150,10)); out(im,k)
im=Image.open(S+'/ui/d7.png'); im.paste(im.crop((500,8,700,58)),(140,8)); out(im,'d7')
