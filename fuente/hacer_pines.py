from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = "/usr/share/fonts/opentype/inter/"
def f(n, s): return ImageFont.truetype(F + n, s)
OUT = "/mnt/project-files/fabrica-calculadoras/Pines/"
VERDE=(11,110,79); CREMA=(250,246,240); ARENA=(255,226,160); NAR=(217,119,6); TINTA=(29,36,51)

def wrap(d, t, font, w):
    out=[]; line=""
    for p in t.split():
        x=(line+" "+p).strip()
        if d.textlength(x,font=font)<=w: line=x
        else: out.append(line); line=p
    out.append(line); return out

def pin(name, kicker, title, sub, filas, grande, cta, bg=VERDE):
    W,H=1000,1500; im=Image.new("RGBA",(W,H),bg+(255,)); d=ImageDraw.Draw(im)
    d.ellipse([600,-260,1260,400],fill=tuple(min(255,c+25) for c in bg))
    y=90; d.text((70,y),kicker,font=f("Inter-Bold.otf",36),fill=ARENA); y+=64
    tf=f("InterDisplay-Black.otf",88)
    for ln in wrap(d,title,tf,860): d.text((64,y),ln,font=tf,fill=CREMA); y+=98
    y+=12; sf=f("Inter-Regular.otf",34)
    for ln in wrap(d,sub,sf,860): d.text((70,y),ln,font=sf,fill=CREMA); y+=48
    # tarjeta de calculadora
    top=y+50; card=Image.new("RGBA",(W,H),(0,0,0,0)); cd=ImageDraw.Draw(card)
    cd.rounded_rectangle([90,top+14,910,1300+14],radius=34,fill=(0,0,0,90)); card=card.filter(ImageFilter.GaussianBlur(16)); im.alpha_composite(card)
    d=ImageDraw.Draw(im); d.rounded_rectangle([80,top,920,1300],radius=34,fill=(255,255,255))
    yy=top+40; lf=f("Inter-Medium.otf",30); vf=f("Inter-Bold.otf",34)
    for lab,val in filas:
        d.text((125,yy),lab,font=lf,fill=(90,100,120)); yy+=42
        d.rounded_rectangle([120,yy,880,yy+70],radius=14,outline=(201,207,219),width=3)
        d.text((145,yy+15),val,font=vf,fill=TINTA); yy+=100
    d.line([120,yy,880,yy],fill=(223,227,236),width=3); yy+=30
    gf=f("InterDisplay-Black.otf",72)
    for ln in wrap(d,grande,gf,760): d.text((125,yy),ln,font=gf,fill=VERDE); yy+=82
    uf=f("Inter-Bold.otf",30); u="calculafacil-mx.pages.dev"; d.rounded_rectangle([120,1185,880,1260],radius=16,fill=VERDE)
    d.text(((W-d.textlength("Calcular",font=f("Inter-Bold.otf",36)))/2,1203),"Calcular",font=f("Inter-Bold.otf",36),fill=CREMA)
    d.text(((W-d.textlength(u,font=uf))/2,1318),u,font=uf,fill=ARENA)
    d.rounded_rectangle([70,1370,930,1450],radius=40,fill=NAR)
    cf=f("Inter-Bold.otf",36); tw=d.textlength(cta,font=cf); d.text(((W-tw)/2,1390),cta,font=cf,fill=CREMA)
    im.convert("RGB").save(OUT+name+".jpg",quality=90)

pin("Calc_1_Aguinaldo_2026","AGUINALDO 2026","¿Cuánto aguinaldo te toca?","Calcúlalo gratis en 10 segundos, aunque no hayas trabajado todo el año.",
    [("Salario diario","$400"),("Días de aguinaldo","15"),("Días trabajados en 2026","365")],"$6,000 de aguinaldo","Calculadora gratis en el enlace")
pin("Calc_2_Aguinaldo_sin_ISR","AGUINALDO 2026","$3,519 de tu aguinaldo no pagan ISR","Mira cuánto te toca y qué parte paga impuesto. Se paga a más tardar el 20 de diciembre.",
    [("Aguinaldo","$6,000"),("Libre de ISR (30 UMA)","$3,519.30")],"Paga ISR: $2,480.70","Calcula el tuyo gratis",bg=(31,75,88))
pin("Calc_3_Pension_Ley_73","PENSIÓN IMSS LEY 73","¿Cuánto te toca de pensión?","Pon tu salario promedio, tus semanas y tu edad. Fórmula oficial explicada paso a paso.",
    [("Salario promedio diario","$600"),("Semanas cotizadas","1,150"),("Edad","65 años")],"$14,643 al mes","Calculadora gratis en el enlace")
pin("Calc_4_Modalidad_40","MODALIDAD 40 · 2026","¿Cuánto pagas al mes en Modalidad 40?","Con las reglas nuevas desde octubre de 2026: tu último salario más hasta 1 UMA.",
    [("Último salario diario","$650"),("Lo subes","1 UMA (máximo)")],"$3,370 al mes en 2026","Calcula la tuya gratis",bg=(31,75,88))
pin("Calc_5_Ganancias_Airbnb","ANFITRIONES AIRBNB","¿Cuánto gana de verdad tu Airbnb?","Después de comisión, ISR, limpiezas y gastos. Tus números reales al mes y al año.",
    [("Precio por noche","$1,200"),("Ocupación","60 %"),("Gastos fijos al mes","$2,500")],"$15,788 al mes","Calculadora gratis en el enlace")
