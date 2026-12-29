from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.uix.image import Image
from kivy.uix.progressbar import ProgressBar
from kivy.graphics import Color,Rectangle,Ellipse,Triangle,Line
from kivy.core.audio import SoundLoader
from kivy.animation import Animation
from kivy.clock import Clock
from kivy.core.window import Window
import random,math,json,os
try:
    from jnius import autoclass
    autoclass('org.kivy.android.PythonActivity').mActivity.setRequestedOrientation(0)
except:
    pass
datos={
'animal':[('El perro','ladra','es el mejor amigo del hombre'),('El gato','maulla','caza ratones'),('El leon','ruge','es el rey de la selva'),('El elefante','tiene trompa','es enorme y gris'),('La jirafa','tiene cuello largo','come hojas altas'),('El pinguino','vive en el hielo','parece con traje'),('El buho','sale de noche','gira la cabeza'),('La abeja','hace miel','pica'),('La vaca','hace muu','da leche'),('El caballo','relincha','se cabalga'),('El pez','vive en el agua','tiene branquias'),('La rana','salta y croa','fue renacuajo'),('El mono','come bananas','se cuelga'),('La tortuga','lleva su casa','camina lento'),('El zorro','es astuto','es naranja'),('El lobo','aulla','vive en manada'),('La mariposa','fue oruga','tiene alas de colores'),('El tiburon','tiene muchos dientes','vive en el mar'),('El canguro','salta','lleva bebe en bolsa'),('La gallina','pone huevos','hace cocoroco')],
'fruta':[('La manzana','roja o verde','la de Blancanieves'),('El platano','amarillo','le gusta al mono'),('La uva','crece en racimos','es morada o verde'),('La sandia','roja por dentro','es grande y fresca'),('La fresa','roja y chiquita','tiene semillitas'),('La naranja','da jugo','es redonda'),('El limon','acido','va con ceviche'),('La pina','tiene corona','es dulce'),('La pera','verde por fuera','blanca por dentro'),('El mango','amarillo','es de verano')],
'objeto':[('El reloj','tiene agujas','dice la hora'),('El peine','tiene dientes','ordena el pelo'),('La llave','abre puertas','es de metal'),('El espejo','te copia','te ves en el'),('La silla','tiene 4 patas','te sientas'),('El libro','tiene paginas','lo lees'),('La tijera','corta','tiene dos hojas'),('El telefono','suena','hablas con el'),('La cama','es suave','duermes ahi'),('El zapato','va en el pie','viene en pares')],
'transporte':[('El avion','vuela','tiene alas grandes'),('El barco','flota','va por el mar'),('El tren','va por rieles','hace chu chu'),('La bicicleta','tiene 2 ruedas','pedaleas'),('El carro','tiene 4 ruedas','tiene timon'),('El helicoptero','tiene helice arriba','vuela y se queda quieto')],
'profesion':[('El doctor','cura enfermos','trabaja en hospital'),('El bombero','apaga fuego','usa manguera'),('El policia','cuida la calle','usa uniforme'),('El profesor','ensena','trabaja en colegio'),('El cocinero','hace comida','usa gorro blanco'),('El astronauta','va al espacio','usa traje espacial')],
'lugar':[('La playa','tiene arena','hay mar'),('La montana','es alta','tiene nieve arriba'),('El desierto','hay arena','hace mucho calor'),('La selva','hay muchos arboles','llueve mucho'),('El colegio','aprendiste ahi','hay salones'),('El hospital','curan ahi','hay doctores')]}
adivinanzas=[]
for categoria,lista in datos.items():
    nombres=[x[0] for x in lista]
    for nombre,p1,p2 in lista:
        for texto in ['Que '+categoria+' '+p1+'?','Adivina: '+p2+'. Quien soy?','Pista: '+p1+' y '+p2+'. Quien soy?','Soy un '+categoria+', '+p2+'. Quien soy?']:
            otros=random.sample([n for n in nombres if n!=nombre],2)
            adivinanzas.append((texto,nombre,[nombre]+otros))
for a in range(2,22):
    for b in range(2,12):
        adivinanzas.append(('Soy un numero. Si me sumas '+str(b)+' doy '+str(a+b)+'. Que numero soy?',str(a),[str(a),str(a+1),str(a-1)]))
jefes=[('JEFE: 3 docenas de huevos, se rompen 7, cuantos quedan?','29',['29','30','36']),('JEFE: Que sigue? 2, 6, 12, 20, ?','30',['28','30','32']),('JEFE: El padre de Ana tiene 5 hijas: Nana, Nene, Nini, Nono y...?','Ana',['Nunu','Ana','Nana'])]
mazo=adivinanzas[:];random.shuffle(mazo)
motivadoras=['Tu puedes campeon','Eres una maquina','Nadie te para','Sigue asi crack','Dale sigue asi mi error H H','ELEGANTE!!']
falladas=['POR ESO TE DEJO ELLA','NAAA WEYY','NAAA WEYY, OTRA VEZ']
colores=[(0.95,0.2,0.25,1),(1,0.45,0.1,1),(1,0.8,0.1,1),(0.55,0.9,0.2,1),(0.1,0.8,0.4,1),(0.1,0.85,0.75,1),(0.15,0.55,1,1),(0.65,0.25,0.95,1),(0.95,0.3,0.8,1)]
skins={'VERDE':((0.05,0.55,0.25),0),'ROJO':((0.85,0.15,0.15),500),'AZUL':((0.15,0.4,0.95),800),'MORADO':((0.55,0.2,0.9),1200),'ROSADO':((0.95,0.45,0.7),1800),'NEGRO':((0.12,0.12,0.15),2500),'DORADO':((0.95,0.75,0.1),4000),'CELESTE':((0.3,0.85,0.95),6000)}
accesorios={'NINGUNO':0,'BUFANDA':600,'GAFAS':1000,'SOMBRERO':1600,'CORONA':3000}
G={'puntos':0,'fallos':0,'nivel':1,'exp':0,'vidas':3,'racha':0,'tiempo':15,'jugando':False,'jefe':False,'es_jefe':False,'usuario':'','genero':'M','skin':'VERDE','acc':'NINGUNO','mis_skins':['VERDE'],'mis_acc':['NINGUNO'],'huevo':False,'bebe':False}
actual=None
rutas=['/storage/emulated/0/Download/lytty_progreso.json','lytty_progreso.json']
for ruta in rutas:
    if os.path.exists(ruta):
        try:
            d=json.load(open(ruta))
            for k in G:
                if k in d:
                    G[k]=d[k]
            break
        except:
            pass
G['jugando']=False;G['vidas']=3;G['fallos']=0;G['racha']=0;G['usuario']=''
def guardar():
    for ruta in rutas:
        try:
            json.dump(G,open(ruta,'w'))
        except:
            pass
def exp_necesaria():
    return 60+G['nivel']*20
def rango():
    if G['nivel']>=100:
        return 'HACKER INSANO'
    if G['nivel']>=50:
        return 'PRO'
    if G['nivel']>=10:
        return 'NOOB'
    return 'Principiante'
titulo=Label(text='Lytty',font_size=44,bold=True,color=(1,0.8,0.2,1),size_hint_y=0.11)
info=Label(text='',font_size=20,size_hint_y=0.07)
nivel_txt=Label(text='',font_size=24,bold=True,color=(0.4,0.9,1,1),size_hint_y=0.07)
barra=ProgressBar(max=exp_necesaria(),value=G['exp'],size_hint_y=0.04)
exp_txt=Label(text='',font_size=18,bold=True,color=(0.4,1,0.5,1),size_hint_y=0.05)
tiempo_txt=Label(text='Tiempo: 15',font_size=22,bold=True,color=(1,0.5,0.2,1),size_hint_y=0.06)
pregunta=Label(text='',font_size=28,bold=True,halign='center',valign='middle',size_hint_y=0.17)
pregunta.bind(size=pregunta.setter('text_size'))
motiva=Label(text='',font_size=22,bold=True,color=(1,0.9,0.2,1),halign='center',valign='middle',size_hint_y=0.11)
motiva.bind(size=motiva.setter('text_size'))
foto=Image(source='/storage/emulated/0/Pictures/100PINT/Pins/nivel.jpg',opacity=0,size_hint=(0.4,0.5),pos_hint={'center_x':0.5,'center_y':0.55},allow_stretch=True,keep_ratio=True)
empieza=Label(text='EMPIEZA\nTONT@!!',font_size=30,bold=True,color=(1,0.2,0.2,1),halign='center',valign='middle',opacity=0,pos_hint={'center_x':0.5,'center_y':0.55})
empieza.bind(size=empieza.setter('text_size'))
botones=[]
sonido=SoundLoader.load('/system/media/audio/notifications/Pixies.ogg')
musica=SoundLoader.load('/storage/emulated/0/snaptube/download/SnapTube Audio/Kali Uchis - telepatía(MP3_160K).mp3')
rola=SoundLoader.load('/storage/emulated/0/snaptube/download/SnapTube Audio/Fuerza Regida_ Grupo Frontera - COQUETA _ Letra(MP3_160K).mp3')
if rola:
    rola.loop=True;rola.volume=0.7
if musica:
    musica.loop=True;musica.volume=0.4;musica.play()
def musica_casa(poner):
    if poner:
        if musica:
            musica.stop()
        if rola:
            rola.play()
    else:
        if rola:
            rola.stop()
        if musica:
            musica.play()
def dibujar_dragon(x,y,esc,col,acc,t,volteado=False):
    ala=math.sin(t*10)*35
    def P(dx,dy):
        return (x+(250-dx)*esc if volteado else x+dx*esc,y+dy*esc)
    def E(dx,dy,w,h):
        Ellipse(pos=P(dx+w,dy) if volteado else P(dx,dy),size=(w*esc,h*esc))
    def T(a,b,c,d,e,f):
        Triangle(points=[P(a,b)[0],P(a,b)[1],P(c,d)[0],P(c,d)[1],P(e,f)[0],P(e,f)[1]])
    def R(dx,dy,w,h):
        Rectangle(pos=P(dx+w,dy) if volteado else P(dx,dy),size=(w*esc,h*esc))
    Color(col[0],col[1],col[2],1)
    T(0,45,70,60,25,30);E(45,35,115,55);E(140,65,40,55);E(165,100,50,40)
    T(205,112,245,102,208,92)
    Color(1,0.9,0.55,1);E(65,38,85,28)
    Color(0.9,0.2,0.4,1)
    T(90,82,35,165+ala,140,95);T(90,82,95,155+ala,140,95)
    Color(1,0.85,0.2,1)
    for i in range(3):
        T(60+i*25,88,70+i*25,108,82+i*25,88)
    if col==(0.08,0.08,0.1):
        Color(0.3,1,0.4,1)
    else:
        Color(1,1,1,1)
    E(186,116,20,20)
    Color(0,0,0,1);E(193,123,8,8)
    if acc=='CORONA':
        Color(1,0.8,0.1,1);T(170,138,180,175,192,138);T(190,138,202,178,214,138);R(168,132,48,12)
    elif acc=='GAFAS':
        Color(0,0,0,1);R(175,115,45,18)
    elif acc=='SOMBRERO':
        Color(0.15,0.15,0.15,1);R(155,138,75,10);R(172,148,42,38)
    elif acc=='BUFANDA':
        Color(0.9,0.15,0.2,1);R(138,62,48,18);R(140,25,16,42)
def dibujar_godzilla(x,y,t):
    Color(0.12,0.4,0.25,1)
    Triangle(points=[x+230,y+40,x+430,y+10,x+250,y+150])
    Ellipse(pos=(x+110,y+30),size=(190,300))
    Ellipse(pos=(x+55,y+300),size=(130,90))
    Rectangle(pos=(x+10,y+315),size=(70,42))
    Rectangle(pos=(x+140,y),size=(65,90));Rectangle(pos=(x+235,y),size=(65,90))
    Color(0.2,0.85,0.95,1)
    for i in range(5):
        Triangle(points=[x+270,y+80+i*55,x+330,y+110+i*55,x+275,y+135+i*55])
    Color(1,1,1,1);Ellipse(pos=(x+85,y+350),size=(24,24))
    Color(1,0.1,0.1,1);Ellipse(pos=(x+92,y+358),size=(10,10))
    Color(1,1,1,1)
    for i in range(4):
        Triangle(points=[x+15+i*16,y+318,x+23+i*16,y+295,x+31+i*16,y+318])
class BotonJuego(Widget):
    def __init__(self,texto,col,al_presionar,al_soltar=None,fuego=False,**kw):
        super().__init__(**kw)
        self.col=col;self.al_presionar=al_presionar;self.al_soltar=al_soltar;self.fuego=fuego;self.presionado=False
        self.etiqueta=Label(text=texto,font_size=30 if fuego else 40,bold=True,color=(1,1,1,1))
        self.add_widget(self.etiqueta)
        self.bind(size=self.dibujar,pos=self.dibujar)
    def dibujar(self,*a):
        if self.width<=10 or self.height<=10:
            return
        self.etiqueta.size=self.size;self.etiqueta.pos=self.pos
        cx,cy=self.center;r=min(self.width,self.height)/2
        if self.presionado:
            r*=0.88
        self.canvas.before.clear()
        with self.canvas.before:
            Color(0,0,0,0.45);Ellipse(pos=(cx-r,cy-r-6),size=(r*2,r*2))
            if self.fuego:
                Color(0.75,0.08,0.02,1);Ellipse(pos=(cx-r,cy-r),size=(r*2,r*2))
                Color(0.95,0.35,0.05,1);Ellipse(pos=(cx-r*0.82,cy-r*0.82),size=(r*1.64,r*1.64))
                Color(1,0.65,0.08,1);Ellipse(pos=(cx-r*0.58,cy-r*0.58),size=(r*1.16,r*1.16))
                Color(1,0.9,0.25,1);Ellipse(pos=(cx-r*0.34,cy-r*0.34),size=(r*0.68,r*0.68))
                Color(1,1,1,0.85);Line(circle=(cx,cy,r-3),width=4)
            else:
                Color(0.05,0.15,0.45,1);Ellipse(pos=(cx-r,cy-r),size=(r*2,r*2))
                Color(self.col[0],self.col[1],self.col[2],1);Ellipse(pos=(cx-r*0.85,cy-r*0.85),size=(r*1.7,r*1.7))
                Color(1,1,1,0.35);Ellipse(pos=(cx-r*0.55,cy+r*0.18),size=(r*0.75,r*0.42))
                Color(0.5,0.9,1,1);Line(circle=(cx,cy,r-3),width=4)
    def on_touch_down(self,touch):
        if self.collide_point(*touch.pos):
            touch.grab(self);self.presionado=True;self.dibujar();self.al_presionar()
            return True
        return False
    def on_touch_up(self,touch):
        if touch.grab_current is self:
            touch.ungrab(self);self.presionado=False;self.dibujar()
            if self.al_soltar:
                self.al_soltar()
            return True
        return False
class Fondo(Widget):
    def __init__(self,**kw):
        super().__init__(**kw);self.t=0;self.bind(size=self.dibujar,pos=self.dibujar);Clock.schedule_interval(self.avanzar,0.1)
    def avanzar(self,dt):
        self.t+=dt;self.dibujar()
    def dibujar(self,*a):
        if self.width<=10 or self.height<=10:
            return
        dia=(math.sin(self.t/60*math.pi*2-math.pi/2)+1)/2
        r=0.08+dia*0.35;g=0.03+dia*0.55;b=0.20+dia*0.75
        self.canvas.clear()
        with self.canvas:
            Color(r,g,b,1);Rectangle(pos=self.pos,size=self.size)
            Color(r*0.7,g*0.8+dia*0.2,b*0.9,1);Rectangle(pos=(0,0),size=(self.width,self.height*0.4))
            sol_x=self.width*(0.1+dia*0.7);sol_y=self.height*(0.55+dia*0.35)
            Color(1,0.85,0.2,0.25+dia*0.75);Ellipse(pos=(sol_x-70,sol_y-70),size=(200,200))
            Color(1,0.9,0.3,0.3+dia*0.7);Ellipse(pos=(sol_x,sol_y),size=(90,90))
            Color(1,0.95,0.8,1-dia);Ellipse(pos=(self.width*0.78,self.height*0.85),size=(90,90))
            Color(r,g,b,1-dia);Ellipse(pos=(self.width*0.81,self.height*0.87),size=(80,80))
            random.seed(7)
            for i in range(70):
                Color(1,1,1,random.uniform(0.3,1)*(1-dia));s=random.uniform(2,6)
                Ellipse(pos=(random.uniform(0,self.width),random.uniform(0,self.height)),size=(s,s))
            Color(1,1,1,0.25+dia*0.65)
            for i in range(4):
                cx=(i*350+self.t*18)%(self.width+300)-150;cy=self.height*(0.78+i*0.05)
                Ellipse(pos=(cx,cy),size=(180,55));Ellipse(pos=(cx+45,cy+25),size=(120,55))
            dibujar_dragon((self.t*55)%(self.width+350)-300,self.height*0.86,0.6,skins[G['skin']][0],G['acc'],self.t)
            if G['bebe']:
                dibujar_dragon((self.t*55)%(self.width+350)-390,self.height*0.86+55,0.32,(0.95,0.45,0.7),'NINGUNO',self.t+1)
class FondoMenu(Widget):
    def __init__(self,**kw):
        super().__init__(**kw);self.t=0;self.bind(size=self.dibujar,pos=self.dibujar);Clock.schedule_interval(self.avanzar,0.1)
    def avanzar(self,dt):
        self.t+=dt;self.dibujar()
    def dibujar(self,*a):
        if self.width<=10 or self.height<=10:
            return
        self.canvas.clear()
        with self.canvas:
            for i in range(20):
                Color(0.08,0.02,0.16+i*0.012,1);Rectangle(pos=(0,self.height*i/20),size=(self.width,self.height/20+2))
            Color(0.9,0.3,0.8,0.35);Ellipse(pos=(-150,self.height*0.72),size=(420,420))
            Color(0.15,0.55,1,0.35);Ellipse(pos=(self.width-260,self.height*0.08),size=(420,420))
            random.seed(3)
            for i in range(80):
                Color(1,1,1,random.uniform(0.3,1));s=random.uniform(2,7)
                Ellipse(pos=(random.uniform(0,self.width),(random.uniform(0,self.height)+self.t*25)%self.height),size=(s,s))
class Simbolo(Widget):
    def __init__(self,tipo,**kw):
        super().__init__(**kw);self.tipo=tipo;self.seleccionado=False;self.bind(size=self.dibujar,pos=self.dibujar)
    def dibujar(self,*a):
        if self.width<=10 or self.height<=10:
            return
        cx,cy=self.center;col=(0.15,0.55,1) if self.tipo=='M' else (1,0.4,0.7)
        self.canvas.clear()
        with self.canvas:
            if self.seleccionado:
                Color(col[0],col[1],col[2],0.35);Ellipse(pos=(cx-65,cy-65),size=(130,130))
            Color(col[0],col[1],col[2],1);Line(circle=(cx,cy-8,36),width=8)
            if self.tipo=='M':
                Line(points=[cx+26,cy+18,cx+62,cy+54],width=8)
                Line(points=[cx+32,cy+56,cx+64,cy+56,cx+64,cy+24],width=8)
            else:
                Line(points=[cx,cy-44,cx,cy-90],width=8)
                Line(points=[cx-26,cy-70,cx+26,cy-70],width=8)
class CasaDragon(Widget):
    def __init__(self,**kw):
        super().__init__(**kw);self.activo=False;self.teclas=set();self.t=0;self.disparando=False
        self.reiniciar();Clock.schedule_interval(self.actualizar_juego,1/30)
    def reiniciar(self):
        self.px=150;self.py=max(180,Window.height*0.4);self.vida=100;self.monedas=[];self.enemigos=[];self.fuegos=[];self.fuegos_e=[]
        self.spawn=0;self.moneda_t=0;self.disparo_t=0;self.muertos=0;self.jefe=None;self.jefe_t=0;self.jefe_num=0;self.mi_disparo_t=0;self.teclas=set();self.disparando=False
        self.dano_t=0;self.sacudida=0;self.particulas=[]
    def disparar(self):
        if self.activo:
            self.fuegos.append([self.px+250,self.py+105])
            if G['bebe']:
                self.fuegos.append([self.px+40,self.py+175])
    def recibir_dano(self,cantidad):
        if self.dano_t>0:
            return
        self.vida-=cantidad;self.dano_t=0.55;self.sacudida=16;self.px=max(0,self.px-35)
        for i in range(26):
            ang=random.uniform(0,6.28);vel=random.uniform(3,11)
            self.particulas.append([self.px+130,self.py+85,math.cos(ang)*vel,math.sin(ang)*vel,random.uniform(0.35,0.8),random.choice([(1,0.75,0.1),(1,0.35,0.05),(1,0.1,0.1),(1,1,1)])])
        if sonido:
            sonido.play()
    def actualizar_juego(self,dt):
        if not self.activo or Window.width<=10 or Window.height<=10:
            return
        self.t+=dt
        self.dano_t=max(0,self.dano_t-dt);self.sacudida=max(0,self.sacudida-45*dt)
        for p in self.particulas[:]:
            p[0]+=p[2];p[1]+=p[3];p[3]-=0.35;p[4]-=dt
            if p[4]<=0:
                self.particulas.remove(p)
        if 'izq' in self.teclas:
            self.px-=10
        if 'der' in self.teclas:
            self.px+=10
        if 'arr' in self.teclas:
            self.py+=10
        if 'aba' in self.teclas:
            self.py-=10
        self.px=max(0,min(Window.width-280,self.px));self.py=max(120,min(Window.height-260,self.py))
        self.mi_disparo_t-=dt
        if self.disparando and self.mi_disparo_t<=0:
            self.mi_disparo_t=0.28;self.disparar()
        self.moneda_t-=dt;self.spawn-=dt;self.disparo_t-=dt
        if self.moneda_t<=0:
            self.moneda_t=1.1;self.monedas.append([Window.width+40,random.uniform(150,max(200,Window.height-250))])
        if self.spawn<=0 and not self.jefe:
            self.spawn=3.2;self.enemigos.append([Window.width+40,random.uniform(150,max(200,Window.height-300)),30,random.uniform(0,6),0])
        if self.muertos>=5 and not self.jefe:
            self.jefe_num+=1
            tipo='GODZILLA' if self.jefe_num%2==1 else 'CHIMUELO'
            self.jefe=[Window.width-430,90,300,tipo,0];self.enemigos=[]
        for m in self.monedas[:]:
            m[0]-=6
            if abs(m[0]-(self.px+120))<95 and abs(m[1]-(self.py+80))<85:
                self.monedas.remove(m);G['puntos']+=20
                if sonido:
                    sonido.play()
                actualizar()
            elif m[0]<-50:
                self.monedas.remove(m)
        for e in self.enemigos[:]:
            e[0]-=4;e[1]+=math.sin(self.t*3+e[3])*3;e[4]=max(0,e[4]-dt)
            if self.disparo_t<=0 and e[0]<Window.width:
                self.fuegos_e.append([e[0]+10,e[1]+105])
            if abs(e[0]-self.px)<150 and abs(e[1]-self.py)<110:
                self.recibir_dano(8)
            if e[0]<-300:
                self.enemigos.remove(e)
        if self.jefe:
            self.jefe[1]=90+abs(math.sin(self.t*0.7))*120;self.jefe[4]=max(0,self.jefe[4]-dt)
            self.jefe_t-=dt
            if self.jefe_t<=0:
                self.jefe_t=1.1 if self.jefe[3]=='GODZILLA' else 0.8
                alto=330 if self.jefe[3]=='GODZILLA' else 300
                self.fuegos_e.append([self.jefe[0]+5,self.jefe[1]+alto])
            if abs(self.jefe[0]-self.px)<220 and abs(self.jefe[1]+150-self.py)<220:
                self.recibir_dano(14)
        if self.disparo_t<=0:
            self.disparo_t=1.6
        for f in self.fuegos[:]:
            f[0]+=16;golpe=False
            for e in self.enemigos[:]:
                if abs(f[0]-(e[0]+120))<110 and abs(f[1]-(e[1]+80))<80:
                    e[2]-=10;e[4]=0.25;golpe=True
                    for i in range(10):
                        self.particulas.append([f[0],f[1],random.uniform(-6,2),random.uniform(-5,5),0.4,(1,0.6,0.1)])
                    if e[2]<=0 and e in self.enemigos:
                        self.enemigos.remove(e);self.muertos+=1;G['puntos']+=100;actualizar()
                    break
            if not golpe and self.jefe and f[0]>self.jefe[0]+40 and self.jefe[1]<f[1]<self.jefe[1]+430:
                self.jefe[2]-=10;self.jefe[4]=0.25;golpe=True
                for i in range(12):
                    self.particulas.append([f[0],f[1],random.uniform(-7,2),random.uniform(-6,6),0.45,(1,0.6,0.1)])
                if self.jefe[2]<=0:
                    self.jefe=None;self.muertos=0;G['puntos']+=1000;actualizar()
            if golpe and f in self.fuegos:
                self.fuegos.remove(f)
            elif f in self.fuegos and f[0]>Window.width+50:
                self.fuegos.remove(f)
        for f in self.fuegos_e[:]:
            f[0]-=12
            if abs(f[0]-(self.px+120))<100 and abs(f[1]-(self.py+80))<80:
                self.recibir_dano(10);self.fuegos_e.remove(f)
            elif f[0]<-50:
                self.fuegos_e.remove(f)
        if self.vida<=0:
            self.activo=False;guardar();perder_casa()
        self.dibujar()
    def dibujar(self):
        if Window.width<=10 or Window.height<=10:
            return
        sx=random.uniform(-self.sacudida,self.sacudida) if self.sacudida>0 else 0
        sy=random.uniform(-self.sacudida,self.sacudida) if self.sacudida>0 else 0
        self.canvas.clear()
        with self.canvas:
            for i in range(20):
                Color(0.03+i*0.012,0.05,0.22-i*0.006,1);Rectangle(pos=(sx,Window.height*i/20+sy),size=(Window.width,Window.height/20+2))
            random.seed(9)
            for i in range(70):
                Color(1,1,1,random.uniform(0.3,1));s=random.uniform(2,6)
                Ellipse(pos=(random.uniform(0,Window.width)+sx,random.uniform(0,Window.height)+sy),size=(s,s))
            Color(0.1,0.35,0.18,1);Rectangle(pos=(sx,sy),size=(Window.width,80))
            for m in self.monedas:
                Color(1,0.8,0.1,1);Ellipse(pos=(m[0]+sx,m[1]+sy),size=(42,42))
                Color(1,0.95,0.4,1);Ellipse(pos=(m[0]+8+sx,m[1]+8+sy),size=(26,26))
            for e in self.enemigos:
                col=(1,1,1) if e[4]>0 else (0.85,0.15,0.15)
                dibujar_dragon(e[0]+sx,e[1]+sy,1.0,col,'NINGUNO',self.t+2,True)
                Color(0.3,0.3,0.3,1);Rectangle(pos=(e[0]+45+sx,e[1]+185+sy),size=(150,14))
                Color(1,0.2,0.2,1);Rectangle(pos=(e[0]+45+sx,e[1]+185+sy),size=(150*max(0,e[2])/30,14))
            if self.jefe:
                if self.jefe[3]=='GODZILLA':
                    dibujar_godzilla(self.jefe[0]+sx,self.jefe[1]+sy,self.t)
                else:
                    col=(1,1,1) if self.jefe[4]>0 else (0.08,0.08,0.1)
                    dibujar_dragon(self.jefe[0]+sx,self.jefe[1]+110+sy,1.7,col,'NINGUNO',self.t,True)
                Color(0.3,0.3,0.3,1);Rectangle(pos=(self.jefe[0]+40,self.jefe[1]+430),size=(320,22))
                Color(0.2,0.85,0.95,1);Rectangle(pos=(self.jefe[0]+40,self.jefe[1]+430),size=(320*max(0,self.jefe[2])/300,22))
            col=skins[G['skin']][0]
            if self.dano_t>0 and int(self.t*18)%2==0:
                col=(1,0.08,0.08)
            dibujar_dragon(self.px+sx,self.py+sy,1.05,col,G['acc'],self.t)
            if G['bebe']:
                dibujar_dragon(self.px-105+sx,self.py+95+math.sin(self.t*6)*14+sy,0.45,(0.95,0.45,0.7),'NINGUNO',self.t+1)
            for f in self.fuegos:
                Color(1,0.45,0.05,1);Ellipse(pos=(f[0]+sx,f[1]+sy),size=(55,28))
                Color(1,0.85,0.1,1);Ellipse(pos=(f[0]+12+sx,f[1]+6+sy),size=(32,16))
            for f in self.fuegos_e:
                Color(0.25,0.75,1,1);Ellipse(pos=(f[0]+sx,f[1]+sy),size=(58,30))
            for p in self.particulas:
                Color(p[5][0],p[5][1],p[5][2],max(0,p[4]*1.6));Ellipse(pos=(p[0],p[1]),size=(12,12))
            if self.dano_t>0:
                Color(1,0,0,self.dano_t*0.45);Rectangle(pos=(0,0),size=(Window.width,Window.height))
            Color(0,0,0,1);Rectangle(pos=(Window.width*0.32-6,Window.height-62),size=(Window.width*0.36+12,40))
            Color(0.35,0.35,0.35,1);Rectangle(pos=(Window.width*0.32,Window.height-56),size=(Window.width*0.36,28))
            Color(0.2,0.95,0.3,1) if self.vida>30 else Color(1,0.15,0.15,1)
            Rectangle(pos=(Window.width*0.32,Window.height-56),size=(Window.width*0.36*max(0,self.vida)/100,28))
def actualizar():
    barra.max=exp_necesaria();Animation(value=G['exp'],duration=0.4).start(barra)
    exp_txt.text='EXP '+str(G['exp'])+'/'+str(exp_necesaria())
    nivel_txt.text='Nivel '+str(G['nivel'])+' - '+rango()
    info.text=G['usuario']+'  Monedas: '+str(G['puntos'])+'  Fallos: '+str(G['fallos'])+'  Vidas: '+str(G['vidas'])+'/3  Racha: '+str(G['racha'])
    guardar()
def nueva():
    global actual,mazo
    G['tiempo']=15;tiempo_txt.text='Tiempo: 15';tiempo_txt.color=(1,0.5,0.2,1)
    if G['jefe']:
        actual=random.choice(jefes);G['es_jefe']=True;G['jefe']=False
        motiva.color=(1,0.2,0.2,1);motiva.text='JEFE FINAL!!'
    else:
        G['es_jefe']=False
        if not mazo:
            mazo=adivinanzas[:];random.shuffle(mazo)
        actual=mazo.pop()
    pregunta.text=actual[0];pregunta.opacity=0;pregunta.font_size=18
    Animation(opacity=1,font_size=28,duration=0.5).start(pregunta)
    opciones=actual[2][:];random.shuffle(opciones);elegidos=random.sample(colores,3)
    for i in range(3):
        botones[i].text=opciones[i];botones[i].background_color=elegidos[i];botones[i].opacity=0
        Animation(opacity=1,duration=0.4+i*0.2).start(botones[i])
def perder_vida(texto):
    G['fallos']+=1;G['racha']=0;G['vidas']-=1;G['exp']=max(0,G['exp']-10)
    motiva.color=(1,0.1,0.1,1)
    if G['vidas']<=0:
        motiva.text='GAME OVER NAAA WEYY';G['vidas']=3;G['fallos']=0
    else:
        motiva.text=texto
    motiva.font_size=22;Animation(font_size=44,duration=0.3).start(motiva)
    actualizar();nueva()
def reloj(dt):
    if not G['jugando']:
        return
    G['tiempo']-=1;tiempo_txt.text='Tiempo: '+str(G['tiempo'])
    if G['tiempo']<=5:
        tiempo_txt.color=(1,0.1,0.1,1)
    if G['tiempo']<=0:
        perder_vida('SE ACABO EL TIEMPO WEYY')
Clock.schedule_interval(reloj,1)
def responder(b):
    if sonido:
        sonido.play()
    b.font_size=36;Animation(font_size=28,duration=0.3).start(b)
    if b.text==actual[1]:
        G['puntos']+=50 if G['es_jefe'] else 10;G['racha']+=1
        ganancia=100 if G['es_jefe'] else 50 if G['racha']>=5 else 25
        if G['nivel']<100:
            G['exp']+=ganancia
            if G['exp']>=exp_necesaria():
                G['exp']-=exp_necesaria();G['nivel']+=1
                if G['nivel']%10==0:
                    G['jefe']=True
                motiva.color=(0.4,0.9,1,1);motiva.text='LEVEL UP!! Nivel '+str(G['nivel'])+' '+rango()
                motiva.font_size=20;Animation(font_size=42,duration=0.35).start(motiva)
                foto.opacity=0
                anim=Animation(opacity=1,duration=0.8)+Animation(opacity=1,duration=1.2)+Animation(opacity=0,duration=1.2);anim.start(foto)
            else:
                motiva.color=(1,0.9,0.2,1);motiva.text=random.choice(motivadoras)+'  +'+str(ganancia)+' EXP'
                motiva.font_size=20;Animation(font_size=32,duration=0.25).start(motiva)
        actualizar();nueva()
    else:
        G['puntos']=max(0,G['puntos']-5)
        perder_vida('4 FALLADAS, ASI COMO LA TENIAS A ELLA' if G['fallos']+1==4 else random.choice(falladas))
refs={}
def perder_casa():
    musica_casa(False)
    p=refs.get('perdiste')
    if p:
        p.size_hint=(1,1);p.opacity=1
def mostrar_arriba(ver):
    for k in ['btn_tienda','btn_casa']:
        if k in refs:
            refs[k].opacity=1 if ver else 0;refs[k].disabled=not ver
class CampoNombre(Label):
    def __init__(self,**kw):
        super().__init__(**kw);self.teclado=None
    def on_touch_down(self,touch):
        if self.collide_point(*touch.pos):
            if self.text=='Toca y escribe tu nombre':
                self.text=''
            self.teclado=Window.request_keyboard(self.cerrar,self)
            if self.teclado:
                self.teclado.bind(on_key_down=self.tecla)
            return True
        return False
    def cerrar(self):
        if self.teclado:
            self.teclado.unbind(on_key_down=self.tecla);self.teclado=None
    def tecla(self,*args):
        key=args[1] if len(args)>1 else 0
        if isinstance(key,tuple):
            key=key[0]
        texto=args[2] if len(args)>2 else ''
        if key in (8,127):
            self.text=self.text[:-1]
        elif key in (13,271):
            self.cerrar()
        elif texto and len(self.text)<15:
            self.text+=texto
class MiApp(App):
    def on_pause(self):
        guardar();return True
    def on_stop(self):
        guardar()
    def build(self):
        pantalla=FloatLayout();pantalla.add_widget(Fondo())
        caja=BoxLayout(orientation='vertical',padding=16,spacing=5)
        caja.add_widget(titulo);caja.add_widget(info);caja.add_widget(nivel_txt);caja.add_widget(barra)
        caja.add_widget(exp_txt);caja.add_widget(tiempo_txt);caja.add_widget(pregunta);caja.add_widget(motiva)
        for i in range(3):
            b=Button(text='',font_size=28,bold=True,background_normal='',size_hint_y=0.10)
            b.bind(on_press=responder);botones.append(b);caja.add_widget(b)
        pantalla.add_widget(caja);pantalla.add_widget(foto);pantalla.add_widget(empieza)
        tienda=FloatLayout(size_hint=(0,0),opacity=0)
        tienda.add_widget(Button(text='',background_normal='',background_color=(0.05,0.02,0.15,0.97)))
        t_titulo=Label(text='TIENDA',font_size=38,bold=True,color=(1,0.8,0.2,1),pos_hint={'center_x':0.5,'center_y':0.94})
        tienda.add_widget(t_titulo)
        botones_tienda=[]
        def refrescar_tienda():
            for btn,nombre,tipo,precio in botones_tienda:
                if tipo=='skin':
                    btn.text=nombre+(' - USANDO' if G['skin']==nombre else ' - USAR' if nombre in G['mis_skins'] else ' - '+str(precio))
                else:
                    btn.text=nombre+(' - USANDO' if G['acc']==nombre else ' - USAR' if nombre in G['mis_acc'] else ' - '+str(precio))
            btn_huevo.text='BEBE DRAGON YA NACIO!!' if G['bebe'] else 'ECLOSIONAR HUEVO!!' if G['huevo'] else 'HUEVO DE DRAGON - 1000'
        def comprar(nombre,tipo,precio):
            def accion(b):
                if tipo=='skin':
                    if nombre in G['mis_skins']:
                        G['skin']=nombre;t_titulo.text='Skin puesta: '+nombre
                    elif G['puntos']>=precio:
                        G['puntos']-=precio;G['mis_skins'].append(nombre);G['skin']=nombre;t_titulo.text='COMPRADA!! Ya es tuya'
                    else:
                        t_titulo.text='Te faltan monedas tonto'
                else:
                    if nombre in G['mis_acc']:
                        G['acc']=nombre;t_titulo.text='Accesorio puesto: '+nombre
                    elif G['puntos']>=precio:
                        G['puntos']-=precio;G['mis_acc'].append(nombre);G['acc']=nombre;t_titulo.text='COMPRADO!! Ya es tuyo'
                    else:
                        t_titulo.text='Te faltan monedas tonto'
                if sonido:
                    sonido.play()
                actualizar();refrescar_tienda()
            return accion
        y=0.85
        for nombre,(col,precio) in skins.items():
            btn=Button(text=nombre,font_size=23,bold=True,background_normal='',background_color=(col[0],col[1],col[2],1),size_hint=(0.30,0.075),pos_hint={'center_x':0.18,'center_y':y})
            btn.bind(on_press=comprar(nombre,'skin',precio));tienda.add_widget(btn);botones_tienda.append((btn,nombre,'skin',precio));y-=0.09
        y=0.85
        for nombre,precio in accesorios.items():
            btn=Button(text=nombre,font_size=23,bold=True,background_normal='',background_color=(0.55,0.3,0.85,1),size_hint=(0.30,0.075),pos_hint={'center_x':0.50,'center_y':y})
            btn.bind(on_press=comprar(nombre,'acc',precio));tienda.add_widget(btn);botones_tienda.append((btn,nombre,'acc',precio));y-=0.09
        btn_huevo=Button(text='HUEVO DE DRAGON - 1000',font_size=26,bold=True,background_normal='',background_color=(0.95,0.75,0.85,1),color=(0.3,0.1,0.3,1),size_hint=(0.30,0.16),pos_hint={'center_x':0.82,'center_y':0.72})
        def huevo_accion(b):
            if G['bebe']:
                t_titulo.text='Tu bebe ya te sigue en Casa Dragon'
            elif G['huevo']:
                G['bebe']=True;t_titulo.text='ECLOSIONO!! Bebe dragon rosado'
            elif G['puntos']>=1000:
                G['puntos']-=1000;G['huevo']=True;t_titulo.text='Huevo comprado, tocalo otra vez'
            else:
                t_titulo.text='Te faltan monedas para el huevo'
            if sonido:
                sonido.play()
            actualizar();refrescar_tienda()
        btn_huevo.bind(on_press=huevo_accion);tienda.add_widget(btn_huevo)
        cerrar=Button(text='CERRAR',font_size=30,bold=True,background_normal='',background_color=(0.9,0.2,0.25,1),size_hint=(0.30,0.09),pos_hint={'center_x':0.82,'center_y':0.14})
        def cerrar_tienda(b):
            tienda.size_hint=(0,0);tienda.opacity=0;mostrar_arriba(True);G['jugando']=True
        cerrar.bind(on_press=cerrar_tienda);tienda.add_widget(cerrar);pantalla.add_widget(tienda)
        casa=FloatLayout(size_hint=(0,0),opacity=0)
        juego=CasaDragon();casa.add_widget(juego)
        casa.add_widget(Label(text='VIDA',font_size=24,bold=True,color=(1,1,1,1),pos_hint={'center_x':0.25,'center_y':0.96}))
        casa.add_widget(Label(text='CASA DRAGON',font_size=30,bold=True,color=(1,0.8,0.2,1),pos_hint={'center_x':0.82,'center_y':0.96}))
        for texto,nombre,x,y in [('<','izq',0.045,0.23),('>','der',0.205,0.23),('^','arr',0.125,0.37),('v','aba',0.125,0.09)]:
            def presionar(nombre=nombre):
                juego.teclas.add(nombre)
            def soltar(nombre=nombre):
                juego.teclas.discard(nombre)
            btn=BotonJuego(texto,(0.15,0.55,1),presionar,soltar,size_hint=(0.07,0.125),pos_hint={'center_x':x,'center_y':y})
            casa.add_widget(btn)
        def fuego_on():
            juego.disparando=True;juego.mi_disparo_t=0
        def fuego_off():
            juego.disparando=False
        fuego=BotonJuego('FUEGO',(1,0.4,0.05),fuego_on,fuego_off,True,size_hint=(0.11,0.20),pos_hint={'center_x':0.90,'center_y':0.18})
        casa.add_widget(fuego)
        salir_casa=Button(text='SALIR',font_size=26,bold=True,background_normal='',background_color=(0.9,0.2,0.25,1),size_hint=(0.13,0.09),pos_hint={'center_x':0.92,'center_y':0.87})
        def salir_de_casa(b):
            juego.activo=False;juego.teclas=set();juego.disparando=False;casa.size_hint=(0,0);casa.opacity=0;musica_casa(False);mostrar_arriba(True);G['jugando']=True;guardar();nueva()
        salir_casa.bind(on_press=salir_de_casa);casa.add_widget(salir_casa)
        pantalla.add_widget(casa)
        perdiste=FloatLayout(size_hint=(0,0),opacity=0)
        perdiste.add_widget(Button(text='',background_normal='',background_color=(0.12,0.02,0.05,0.97)))
        perdiste_txt=Label(text='Perdiste\nsonso',font_size=80,bold=True,color=(1,0.2,0.2,1),halign='center',pos_hint={'center_x':0.5,'center_y':0.70})
        perdiste_txt.bind(size=perdiste_txt.setter('text_size'));perdiste.add_widget(perdiste_txt)
        seguir=Button(text='SEGUIR',font_size=38,bold=True,background_normal='',background_color=(0.1,0.8,0.4,1),size_hint=(0.35,0.13),pos_hint={'center_x':0.32,'center_y':0.28})
        def seguir_jugando(b):
            perdiste.size_hint=(0,0);perdiste.opacity=0;juego.reiniciar();juego.activo=True;musica_casa(True)
        seguir.bind(on_press=seguir_jugando);perdiste.add_widget(seguir)
        salir_inicio=Button(text='SALIR AL INICIO',font_size=34,bold=True,background_normal='',background_color=(0.9,0.2,0.25,1),size_hint=(0.38,0.13),pos_hint={'center_x':0.70,'center_y':0.28})
        pantalla.add_widget(perdiste);refs['perdiste']=perdiste
        btn_tienda=Button(text='TIENDA',font_size=24,bold=True,background_normal='',background_color=(0.95,0.6,0.1,1),size_hint=(0.16,0.08),pos_hint={'x':0.02,'top':0.99})
        def abrir_tienda(b):
            G['jugando']=False;mostrar_arriba(False);tienda.size_hint=(1,1);tienda.opacity=1;refrescar_tienda()
        btn_tienda.bind(on_press=abrir_tienda);pantalla.add_widget(btn_tienda);refs['btn_tienda']=btn_tienda
        btn_casa=Button(text='CASA DRAGON',font_size=24,bold=True,background_normal='',background_color=(0.2,0.75,0.35,1),size_hint=(0.20,0.08),pos_hint={'right':0.98,'top':0.99})
        def abrir_casa(b):
            G['jugando']=False;mostrar_arriba(False);casa.size_hint=(1,1);casa.opacity=1;juego.reiniciar();juego.activo=True;musica_casa(True)
        btn_casa.bind(on_press=abrir_casa);pantalla.add_widget(btn_casa);refs['btn_casa']=btn_casa
        menu=FloatLayout();menu.add_widget(FondoMenu())
        nombre_juego=Label(text='Lytty',font_size=34,bold=True,color=(1,0.8,0.2,1),pos_hint={'center_x':0.5,'center_y':0.93})
        menu.add_widget(nombre_juego)
        Animation(font_size=78,duration=0.8).start(nombre_juego)
        bienvenido=Label(text='Bienvenido tont@!',font_size=44,bold=True,color=(1,1,1,1),halign='center',valign='middle',pos_hint={'center_x':0.5,'center_y':0.80})
        bienvenido.bind(size=bienvenido.setter('text_size'));menu.add_widget(bienvenido)
        menu.add_widget(Label(text='USER:',font_size=32,bold=True,color=(1,1,1,1),pos_hint={'center_x':0.28,'center_y':0.68}))
        entrada=CampoNombre(text='Toca y escribe tu nombre',font_size=30,bold=True,color=(1,1,1,1),size_hint=(0.42,0.10),pos_hint={'center_x':0.58,'center_y':0.68})
        menu.add_widget(entrada)
        btn_borrar=Button(text='X',font_size=34,bold=True,background_normal='',background_color=(0.9,0.2,0.25,1),size_hint=(0.07,0.10),pos_hint={'center_x':0.83,'center_y':0.68})
        btn_borrar.bind(on_press=lambda b:setattr(entrada,'text',''))
        menu.add_widget(btn_borrar)
        menu.add_widget(Label(text='GENERO:',font_size=32,bold=True,color=(1,1,1,1),pos_hint={'center_x':0.28,'center_y':0.42}))
        sim_m=Simbolo('M',size_hint=(0.13,0.20),pos_hint={'center_x':0.50,'center_y':0.42})
        sim_f=Simbolo('F',size_hint=(0.13,0.20),pos_hint={'center_x':0.68,'center_y':0.42})
        sim_m.seleccionado=(G['genero']=='M');sim_f.seleccionado=(G['genero']=='F')
        menu.add_widget(sim_m);menu.add_widget(sim_f)
        btn_m=Button(text='',background_normal='',background_color=(0,0,0,0),size_hint=(0.13,0.20),pos_hint={'center_x':0.50,'center_y':0.42})
        btn_f=Button(text='',background_normal='',background_color=(0,0,0,0),size_hint=(0.13,0.20),pos_hint={'center_x':0.68,'center_y':0.42})
        def elegir_m(b):
            G['genero']='M';sim_m.seleccionado=True;sim_f.seleccionado=False;sim_m.dibujar();sim_f.dibujar()
            if sonido:
                sonido.play()
        def elegir_f(b):
            G['genero']='F';sim_f.seleccionado=True;sim_m.seleccionado=False;sim_m.dibujar();sim_f.dibujar()
            if sonido:
                sonido.play()
        btn_m.bind(on_press=elegir_m);btn_f.bind(on_press=elegir_f);menu.add_widget(btn_m);menu.add_widget(btn_f)
        menu.remove_widget(entrada);menu.add_widget(entrada)
        menu.remove_widget(btn_borrar);menu.add_widget(btn_borrar)
        play=Button(text='PLAY',font_size=44,bold=True,background_normal='',background_color=(0.1,0.8,0.4,1),size_hint=(0.32,0.13),pos_hint={'center_x':0.5,'center_y':0.14})
        menu.add_widget(play)
        pulso_play=Animation(font_size=54,duration=0.5)+Animation(font_size=44,duration=0.5);pulso_play.repeat=True;pulso_play.start(play)
        def empezar(b):
            nombre=entrada.text.strip()
            G['usuario']=nombre if nombre and nombre!='Toca y escribe tu nombre' else 'Tont@'
            if sonido:
                sonido.play()
            actualizar()
            menu.size_hint=(0,0);menu.opacity=0
            empieza.opacity=1;empieza.font_size=30
            anim=Animation(font_size=85,duration=0.7)+Animation(font_size=70,duration=0.3)+Animation(opacity=1,duration=1)+Animation(opacity=0,font_size=120,duration=0.8);anim.start(empieza)
            G['jugando']=True;nueva()
        play.bind(on_press=empezar);pantalla.add_widget(menu)
        def ir_inicio(b):
            perdiste.size_hint=(0,0);perdiste.opacity=0;casa.size_hint=(0,0);casa.opacity=0
            juego.activo=False;G['jugando']=False;musica_casa(False);mostrar_arriba(True);menu.size_hint=(1,1);menu.opacity=1;guardar()
        salir_inicio.bind(on_press=ir_inicio);perdiste.add_widget(salir_inicio)
        pulso=Animation(font_size=50,duration=0.6)+Animation(font_size=44,duration=0.6);pulso.repeat=True;pulso.start(titulo)
        actualizar();nueva();refrescar_tienda()
        return pantalla
MiApp().run()