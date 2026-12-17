# Lista de calculadoras. La fábrica agrega nuevas al final de esta lista.
# Cada "js" es el cuerpo de una función que recibe v (valores de los campos) y regresa HTML.
# Ayudas disponibles en JS: dinero(x), num(x, dec), UMA, SM, MES.

C = []

# ---------------------------------------------------------------- PENSIÓN
C.append(dict(
    slug="calculadora-pension-ley-73",
    categoria="Pensión y retiro",
    titulo="Calculadora de pensión IMSS Ley 73 (2026) | ¿Cuánto me toca?",
    h1="Calculadora de pensión IMSS Ley 73",
    desc="Calcula gratis cuánto te toca de pensión del IMSS por Ley 73 con tus semanas cotizadas, tu salario promedio y tu edad. Cifras 2026, fórmula oficial explicada paso a paso.",
    intro="Si empezaste a cotizar en el IMSS antes del 1 de julio de 1997, tu pensión se calcula con la Ley 73. Escribe tus datos y te decimos cuánto recibirías al mes, a los 60 o a los 65 años.",
    campos=[
        dict(id="sp", label="Salario promedio diario de tus últimas 250 semanas ($)", value=600, step=1,
             ayuda="Viene en tu constancia de semanas cotizadas. Si no lo sabes, usa tu salario diario actual."),
        dict(id="sem", label="Semanas cotizadas", value=1150, step=1, ayuda="Mínimo 500 semanas para tener derecho."),
        dict(id="edad", label="Edad a la que te vas a pensionar", type="select", value=65,
             opciones=[(60, "60 años (cesantía, 75 %)"), (61, "61 años (80 %)"), (62, "62 años (85 %)"),
                       (63, "63 años (90 %)"), (64, "64 años (95 %)"), (65, "65 años o más (vejez, 100 %)")]),
        dict(id="esposa", label="¿Tienes esposa(o) o concubina(o)?", type="select", value=1, opciones=[(1, "Sí"), (0, "No")]),
        dict(id="hijos", label="Hijos menores de 16 (o hasta 25 si estudian)", value=0, step=1),
    ],
    js="""
if (v.sem < 500) return '<p class="alerta">Con menos de 500 semanas no hay pensión por Ley 73. Puedes pedir la devolución de tu ahorro en la Afore o seguir cotizando (por ejemplo, con la Modalidad 40).</p>';
var TABLA=[[1,80,0.563],[1.25,77.11,0.814],[1.5,58.18,1.178],[1.75,49.23,1.43],[2,42.67,1.615],[2.25,37.65,1.756],[2.5,33.68,1.868],[2.75,30.48,1.958],[3,27.83,2.033],[3.25,25.6,2.096],[3.5,23.7,2.149],[3.75,22.07,2.195],[4,20.65,2.235],[4.25,19.39,2.271],[4.5,18.29,2.302],[4.75,17.3,2.33],[5,16.41,2.355],[5.25,15.61,2.377],[5.5,14.88,2.398],[5.75,14.22,2.416],[6,13.62,2.433],[999,13,2.45]];
var sp=Math.min(v.sp,25*UMA), veces=Math.round(sp/SM*100)/100, f;
for (var i=0;i<TABLA.length;i++){ if (veces<=TABLA[i][0]) { f=TABLA[i]; break; } }
var x=v.sem-500, a=Math.floor(x/52), r=x%52, ae=a+(r>26?1:(r>=13?0.5:0));
var pct=f[1]+f[2]*ae, base=sp*MES*pct/100;
var asig=(v.esposa?0.15:0)+0.10*v.hijos; if (asig===0) asig=0.15;
var conAsig=Math.max(base, Math.min(base*(1+asig), sp*MES));
var fe={60:.75,61:.8,62:.85,63:.9,64:.95,65:1}[v.edad];
var total=conAsig*fe*1.11, minima=SM*MES, fin=Math.max(total,minima);
return '<p class="grande">'+dinero(fin)+' al mes</p>'+
 '<table><tr><td>Tu salario en veces el salario mínimo</td><td>'+num(veces,2)+'</td></tr>'+
 '<tr><td>Cuantía básica</td><td>'+num(f[1],2)+' %</td></tr>'+
 '<tr><td>Años extra después de 500 semanas</td><td>'+num(ae,1)+' × '+num(f[2],3)+' %</td></tr>'+
 '<tr><td>Porcentaje total de tu salario</td><td>'+num(pct,2)+' %</td></tr>'+
 '<tr><td>Con asignaciones familiares ('+num(asig*100,0)+' %)</td><td>'+dinero(conAsig)+'</td></tr>'+
 '<tr><td>Por edad ('+num(fe*100,0)+' %) y aumento del 11 %</td><td>'+dinero(total)+'</td></tr></table>'+
 (total<minima?'<p class="nota">Tu cálculo queda abajo de la pensión mínima, así que te tocaría la mínima: un salario mínimo al mes ('+dinero(minima)+').</p>':'')+
 '<p class="nota">Es una estimación con cifras 2026. El monto exacto lo da el IMSS al hacer tu trámite.</p>';
""",
    explicacion="""
<p>La pensión de la Ley 73 se calcula en siete pasos:</p>
<ol>
<li><b>Salario promedio</b> de las últimas 250 semanas cotizadas (con tope de 25 UMA: $2,932.75 diarios en 2026).</li>
<li>Se divide entre el <b>salario mínimo</b> ($315.04 diarios en 2026) para saber en qué renglón de la tabla del artículo 167 caes.</li>
<li>Ese renglón te da una <b>cuantía básica</b> (de 13 % a 80 % de tu salario).</li>
<li>Por cada año completo (52 semanas) arriba de 500 semanas se suma un <b>incremento anual</b>. De 13 a 26 semanas sobrantes cuentan como medio año, y más de 26 como un año completo.</li>
<li>Se suman las <b>asignaciones familiares</b>: 15 % por esposa(o), 10 % por cada hijo con derecho, o 15 % de ayuda asistencial si no tienes familiares que dependan de ti.</li>
<li>Se ajusta por <b>edad</b>: 75 % a los 60 años y sube 5 % por año hasta el 100 % a los 65.</li>
<li>Se suma un <b>11 %</b> (aumento por decreto de 2004). Nunca puede ser menor a un salario mínimo al mes.</li>
</ol>""",
    faqs=[
        ("¿Quién se pensiona por Ley 73?", "Las personas que se dieron de alta en el IMSS antes del 1 de julio de 1997 y que tienen al menos 500 semanas cotizadas y 60 años o más."),
        ("¿Cuánto es la pensión mínima del IMSS por Ley 73 en 2026?", "Un salario mínimo general al mes: con $315.04 diarios son unos $9,582 al mes."),
        ("¿Conviene pensionarse a los 60 o a los 65?", "A los 60 recibes el 75 % de lo que te tocaría a los 65. Cada año que esperas suma 5 %. Depende de tu salud, tus ahorros y si puedes seguir cotizando, por ejemplo con la Modalidad 40."),
        ("¿Cómo puedo subir mi pensión?", "La forma más común es la Modalidad 40 (continuación voluntaria), que sube tu salario promedio. Desde el 22 de octubre de 2026 solo puedes cotizar hasta tu último salario más 1 UMA."),
    ],
    producto="pension",
    fuentes="Ley del Seguro Social de 1973 (arts. 164 a 171), INEGI (UMA 2026), CONASAMI (salario mínimo 2026).",
))

C.append(dict(
    slug="calculadora-modalidad-40-costo",
    categoria="Pensión y retiro",
    titulo="Calculadora Modalidad 40 IMSS 2026: ¿cuánto se paga al mes?",
    h1="¿Cuánto cuesta la Modalidad 40 al mes?",
    desc="Calcula cuánto pagas al mes y al año en la Modalidad 40 del IMSS en 2026 con las nuevas reglas: tu último salario más hasta 1 UMA.",
    intro="La Modalidad 40 te deja seguir cotizando por tu cuenta para subir tu pensión de la Ley 73. Desde el 22 de octubre de 2026 cambió: solo puedes cotizar con tu último salario registrado o subirlo como máximo 1 UMA.",
    campos=[
        dict(id="ult", label="Tu último salario diario registrado en el IMSS ($)", value=650, step=1),
        dict(id="sube", label="¿Cuánto lo subes?", type="select", value=1,
             opciones=[(0, "Lo dejo igual"), (0.5, "Media UMA más"), (1, "1 UMA más (máximo)")]),
        dict(id="anios", label="Años que vas a pagar", type="select", value=5,
             opciones=[(1, "1 año"), (2, "2 años"), (3, "3 años"), (4, "4 años"), (5, "5 años")]),
    ],
    js="""
var T={2026:14.438,2027:15.528,2028:16.619,2029:17.709,2030:18.8};
var sbc=Math.min(Math.max(v.ult+v.sube*UMA, SM), 25*UMA);
var mes=sbc*T[2026]/100*MES, tot=0, filas='';
for (var k=0;k<v.anios;k++){ var t=T[2026+k]||18.8, c=sbc*t/100*365; tot+=c; filas+='<tr><td>'+(2026+k)+' (tasa '+num(t,3)+' %)</td><td>'+dinero(c/12)+' al mes</td></tr>'; }
return '<p class="grande">'+dinero(mes)+' al mes en 2026</p>'+
 '<p>Cotizarías con un salario de <b>'+dinero(sbc)+'</b> diarios.</p>'+
 '<table>'+filas+'<tr><td><b>Total en '+v.anios+' año(s)</b></td><td><b>'+dinero(tot)+'</b></td></tr></table>'+
 '<p class="nota">La tasa sube cada año hasta 2030 por la reforma de 2020. Los montos están en pesos de 2026; la UMA sube cada febrero.</p>';
""",
    explicacion="""
<p>La cuota de la Modalidad 40 es un porcentaje de tu salario de cotización por cada día del mes. En 2026 la tasa es <b>14.438 %</b> y sube cada año: 15.528 % en 2027, 16.619 % en 2028, 17.709 % en 2029 y 18.8 % en 2030.</p>
<p>Desde el 22 de octubre de 2026 el IMSS aplica medidas temporales: el salario con el que cotizas no puede pasar de tu último salario registrado <b>más 1 UMA</b> ($117.31 diarios en 2026), no puede ser menor a un salario mínimo, y la inscripción cuenta desde el día que la pides. Confirma las reglas vigentes antes de inscribirte.</p>""",
    faqs=[
        ("¿Cuánto se paga en Modalidad 40 en 2026?", "El 14.438 % de tu salario de cotización diario por los días del mes. Con un salario de $767 diarios son unos $3,370 al mes."),
        ("¿Cuál es el máximo para cotizar en Modalidad 40 en 2026?", "Con las reglas desde el 22 de octubre de 2026, tu último salario registrado más 1 UMA, sin pasar de 25 UMA ($2,932.75 diarios)."),
        ("¿Cuántos años conviene pagar la Modalidad 40?", "Como la pensión usa el promedio de las últimas 250 semanas (casi 5 años), pagar 5 años es lo que más sube el promedio."),
    ],
    producto="pension",
    fuentes="Ley del Seguro Social vigente (arts. 218 y 219, reforma de 2020), avisos del IMSS de octubre de 2026, INEGI (UMA 2026).",
))

C.append(dict(
    slug="calculadora-aguinaldo-2026",
    categoria="Trabajo y dinero",
    titulo="Calculadora de aguinaldo 2026 México: cuánto te toca y cuánto es libre de ISR",
    h1="Calculadora de aguinaldo 2026",
    desc="Calcula tu aguinaldo 2026 en México: monto proporcional por días trabajados, parte exenta de ISR (30 UMA) y cuánto te podrían retener.",
    intro="Por ley te toca un aguinaldo de al menos 15 días de salario, pagado antes del 20 de diciembre. Si no trabajaste todo el año, te toca la parte proporcional.",
    campos=[
        dict(id="sal", label="Tu salario diario ($)", value=400, step=1, ayuda="Si ganas por mes, divide tu sueldo mensual entre 30."),
        dict(id="dias", label="Días de aguinaldo que te da tu empresa", value=15, step=1, ayuda="La ley pide mínimo 15."),
        dict(id="trab", label="Días que trabajaste en 2026", value=365, step=1),
    ],
    js="""
var d=Math.max(v.dias,15), ag=v.sal*d*Math.min(v.trab,365)/365, ex=30*UMA, grav=Math.max(ag-ex,0);
return '<p class="grande">'+dinero(ag)+' de aguinaldo</p>'+
 '<table><tr><td>Parte libre de impuestos (30 UMA)</td><td>'+dinero(Math.min(ag,ex))+'</td></tr>'+
 '<tr><td>Parte que paga ISR</td><td>'+dinero(grav)+'</td></tr></table>'+
 (grav>0?'<p class="nota">A la parte que paga ISR se le aplica la tarifa del impuesto junto con tu sueldo, así que la retención depende de cuánto ganas.</p>':'<p class="nota">Tu aguinaldo completo está libre de ISR.</p>')+
 (v.dias<15?'<p class="alerta">La ley pide mínimo 15 días; calculamos con 15.</p>':'');
""",
    explicacion="""
<p>Fórmula: <b>salario diario × días de aguinaldo × días trabajados ÷ 365</b>. El artículo 87 de la Ley Federal del Trabajo pide mínimo 15 días, pagados antes del 20 de diciembre.</p>
<p>El aguinaldo está libre de ISR hasta <b>30 UMA</b>: con la UMA de $117.31 son <b>$3,519.30</b> en 2026. Lo que pase de esa cantidad paga impuesto.</p>""",
    faqs=[
        ("¿Cuándo se paga el aguinaldo en 2026?", "A más tardar el 20 de diciembre de 2026."),
        ("¿Cuánto aguinaldo es libre de impuestos en 2026?", "Hasta 30 UMA: $3,519.30."),
        ("¿Me toca aguinaldo si renuncié o me despidieron?", "Sí, la parte proporcional a los días que trabajaste en el año."),
    ],
    producto="negocio",
    fuentes="Ley Federal del Trabajo (art. 87), Ley del ISR (art. 93, fr. XIV), INEGI (UMA 2026).",
))

# ---------------------------------------------------------------- AIRBNB
C.append(dict(
    slug="calculadora-ganancias-airbnb",
    categoria="Airbnb y rentas",
    titulo="Calculadora de ganancias de Airbnb en México: ¿cuánto gana tu renta?",
    h1="¿Cuánto gana de verdad tu Airbnb?",
    desc="Calcula cuánto te queda al mes de tu Airbnb en México después de la comisión, la retención de ISR, la limpieza y los gastos fijos.",
    intro="El precio por noche no es lo que te queda. Pon tus números y ve tu ganancia real al mes y al año.",
    campos=[
        dict(id="precio", label="Precio por noche ($)", value=1200, step=10),
        dict(id="ocup", label="Ocupación (% de noches rentadas al mes)", value=60, step=1),
        dict(id="com", label="Comisión de la plataforma (%)", value=3, step=0.1, ayuda="Airbnb cobra 3 % al anfitrión en la modalidad dividida; 15.5 % si tú pagas toda la comisión."),
        dict(id="isr", label="Retención de ISR (%)", value=4, step=0.1, ayuda="4 % si diste tu RFC; 20 % si no."),
        dict(id="limp", label="Costo de limpieza por estancia ($)", value=250, step=10),
        dict(id="noches", label="Noches promedio por estancia", value=2.5, step=0.5),
        dict(id="fijos", label="Gastos fijos al mes: luz, agua, internet, gas, mantenimiento ($)", value=2500, step=50),
    ],
    js="""
var n=30*v.ocup/100, ing=n*v.precio, com=ing*v.com/100, isr=ing*v.isr/100, est=n/Math.max(v.noches,1), limp=est*v.limp;
var gan=ing-com-isr-limp-v.fijos;
return '<p class="grande">'+dinero(gan)+' al mes</p><p>Eso es <b>'+dinero(gan*12)+'</b> al año.</p>'+
 '<table><tr><td>Noches rentadas al mes</td><td>'+num(n,1)+'</td></tr>'+
 '<tr><td>Ingreso por noches</td><td>'+dinero(ing)+'</td></tr>'+
 '<tr><td>Comisión de la plataforma</td><td>− '+dinero(com)+'</td></tr>'+
 '<tr><td>Retención de ISR</td><td>− '+dinero(isr)+'</td></tr>'+
 '<tr><td>Limpiezas ('+num(est,1)+' estancias)</td><td>− '+dinero(limp)+'</td></tr>'+
 '<tr><td>Gastos fijos</td><td>− '+dinero(v.fijos)+'</td></tr></table>'+
 '<p class="nota">La retención de ISR es un pago provisional: se descuenta de tu impuesto anual. El IVA y el impuesto sobre hospedaje de tu estado se cobran aparte al huésped.</p>';
""",
    explicacion="""
<p>Tu ganancia es: <b>noches rentadas × precio − comisión − retención de ISR − limpiezas − gastos fijos</b>.</p>
<p>En México, Airbnb retiene el <b>4 % de ISR</b> a los anfitriones que dieron su RFC (20 % si no lo dieron) y retiene la mitad del IVA. Además cada estado cobra un impuesto sobre hospedaje (en la Ciudad de México es 5 % para casas y departamentos rentados por plataforma).</p>""",
    faqs=[
        ("¿Cuánto cobra Airbnb de comisión al anfitrión en México?", "En la comisión dividida, 3 % del precio de la reserva. Si eliges que el anfitrión pague toda la comisión, alrededor de 15.5 %."),
        ("¿Cuánto ISR retiene Airbnb en México?", "4 % del ingreso sin IVA si diste tu RFC y 20 % si no lo diste."),
        ("¿Qué ocupación es buena para un Airbnb?", "Depende de la ciudad, pero muchos anfitriones toman 50 % a 70 % como referencia. Con esta calculadora puedes ver desde qué ocupación empiezas a ganar."),
    ],
    producto="anfitrion",
    fuentes="Ley del ISR (arts. 113-A y 113-C), Ley del IVA (art. 18-J), Código Fiscal de la Ciudad de México (art. 164), centro de ayuda de Airbnb.",
))

C.append(dict(
    slug="calculadora-precio-por-noche-airbnb",
    categoria="Airbnb y rentas",
    titulo="Calculadora de precio por noche para Airbnb: ¿cuánto cobrar?",
    h1="¿Cuánto cobrar por noche en tu Airbnb?",
    desc="Calcula el precio mínimo por noche para tu Airbnb según tus gastos, la ocupación que esperas y la ganancia que quieres al mes.",
    intro="Empieza por lo que necesitas ganar, no por lo que cobra el vecino. Te decimos el precio mínimo por noche para cubrir gastos y llegar a tu meta.",
    campos=[
        dict(id="meta", label="Ganancia que quieres al mes ($)", value=10000, step=100),
        dict(id="fijos", label="Gastos fijos al mes ($)", value=2500, step=50),
        dict(id="ocup", label="Ocupación que esperas (%)", value=60, step=1),
        dict(id="limp", label="Costo de limpieza por estancia ($)", value=250, step=10),
        dict(id="noches", label="Noches promedio por estancia", value=2.5, step=0.5),
        dict(id="desc", label="Comisión + retención de ISR (%)", value=7, step=0.5, ayuda="3 % de Airbnb + 4 % de ISR con RFC."),
    ],
    js="""
var n=30*v.ocup/100; if(n<=0) return '<p class="alerta">Pon una ocupación mayor a 0.</p>';
var limp=n/Math.max(v.noches,1)*v.limp, nec=v.meta+v.fijos+limp, p=nec/n/(1-v.desc/100), pe=(v.fijos+limp)/n/(1-v.desc/100);
return '<p class="grande">'+dinero(Math.ceil(p/10)*10)+' por noche</p>'+
 '<table><tr><td>Noches rentadas al mes</td><td>'+num(n,1)+'</td></tr>'+
 '<tr><td>Precio solo para no perder (sin ganancia)</td><td>'+dinero(pe)+'</td></tr>'+
 '<tr><td>Precio para ganar '+dinero(v.meta)+' al mes</td><td>'+dinero(p)+'</td></tr></table>'+
 '<p class="nota">Compara este precio con anuncios parecidos de tu zona. Si el tuyo sale más alto, sube la ocupación con mejores fotos y reseñas, o baja gastos.</p>';
""",
    explicacion="""
<p>Precio por noche = <b>(ganancia que quieres + gastos fijos + limpiezas) ÷ noches rentadas ÷ (1 − comisión y retención)</b>.</p>
<p>También te damos el <b>precio de equilibrio</b>: lo mínimo para no perder dinero. Nunca bajes de ese precio, ni en temporada baja.</p>""",
    faqs=[
        ("¿Cómo saber cuánto cobrar en Airbnb?", "Calcula tu precio mínimo con tus gastos y tu meta, y luego compáralo con 5 a 10 anuncios parecidos de tu zona en las mismas fechas."),
        ("¿Conviene cobrar limpieza aparte en Airbnb?", "Cobrarla aparte baja el precio por noche que ve el huésped, pero sube el total en estancias cortas. Muchos anfitriones la incluyen en estancias de 1 noche y la cobran aparte en las largas."),
    ],
    producto="anfitrion_cero",
    fuentes="Centro de ayuda de Airbnb, Ley del ISR (art. 113-A).",
))

# ---------------------------------------------------------------- NEGOCIO
C.append(dict(
    slug="calculadora-precio-de-venta-y-margen",
    categoria="Negocio",
    titulo="Calculadora de precio de venta y margen de ganancia",
    h1="Calculadora de precio de venta y margen de ganancia",
    desc="Calcula a qué precio vender tu producto para ganar el margen que quieres, con IVA incluido, y cuánto ganas de verdad por pieza.",
    intro="Mucha gente confunde 'le subo 30 %' con 'gano 30 %'. Aquí ves la diferencia y el precio correcto.",
    campos=[
        dict(id="costo", label="Lo que te cuesta cada pieza ($)", value=100, step=1),
        dict(id="margen", label="Margen de ganancia que quieres (%)", value=40, step=1, ayuda="Porcentaje del precio de venta que te queda a ti."),
        dict(id="iva", label="¿Cobras IVA?", type="select", value=0, opciones=[(0, "No"), (16, "Sí, 16 %"), (8, "Sí, 8 % (frontera)")]),
        dict(id="com", label="Comisión de venta o terminal (%)", value=3.5, step=0.1),
    ],
    js="""
if (v.margen+v.com>=100) return '<p class="alerta">El margen más la comisión debe ser menor a 100 %.</p>';
var p=v.costo/(1-(v.margen+v.com)/100), pi=p*(1+v.iva/100), gan=p*v.margen/100, mk=(p/v.costo-1)*100;
return '<p class="grande">'+dinero(pi)+(v.iva?' con IVA':'')+'</p>'+
 '<table><tr><td>Precio sin IVA</td><td>'+dinero(p)+'</td></tr>'+
 '<tr><td>Ganancia por pieza</td><td>'+dinero(gan)+'</td></tr>'+
 '<tr><td>Comisión por pieza</td><td>'+dinero(p*v.com/100)+'</td></tr>'+
 '<tr><td>Le estás subiendo al costo (markup)</td><td>'+num(mk,1)+' %</td></tr></table>'+
 '<p class="nota">Para ganar '+num(v.margen,0)+' % del precio tienes que subirle '+num(mk,0)+' % al costo.</p>';
""",
    explicacion="""
<p><b>Precio = costo ÷ (1 − margen − comisión)</b>. Después se suma el IVA si lo cobras.</p>
<p>El <b>margen</b> es lo que te queda del precio de venta; el <b>markup</b> es cuánto le subes al costo. Un markup de 30 % solo te deja un margen de 23 %.</p>""",
    faqs=[
        ("¿Cómo calculo el precio de venta de un producto?", "Divide el costo entre (1 menos el margen que quieres). Con costo $100 y margen 40 %: $100 ÷ 0.60 = $166.67."),
        ("¿Qué es mejor, margen o markup?", "Usa el margen para saber cuánto ganas de verdad; el markup sirve solo para subir precios rápido."),
    ],
    producto="negocio",
    fuentes="Fórmulas estándar de contabilidad de costos; Ley del IVA (tasa general 16 %, 8 % en región fronteriza).",
))

C.append(dict(
    slug="calculadora-punto-de-equilibrio",
    categoria="Negocio",
    titulo="Calculadora de punto de equilibrio: ¿cuánto debo vender para no perder?",
    h1="Calculadora de punto de equilibrio",
    desc="Calcula cuántas piezas y cuánto dinero tienes que vender al mes para cubrir tus gastos fijos y empezar a ganar.",
    intro="El punto de equilibrio es la venta mínima del mes para no perder. Todo lo que vendas arriba de eso ya es ganancia.",
    campos=[
        dict(id="fijos", label="Gastos fijos del mes: renta, sueldos, luz, internet ($)", value=15000, step=100),
        dict(id="precio", label="Precio de venta por pieza ($)", value=150, step=1),
        dict(id="costo", label="Costo variable por pieza ($)", value=80, step=1),
        dict(id="meta", label="Ganancia que quieres al mes ($)", value=10000, step=100),
    ],
    js="""
var mc=v.precio-v.costo; if (mc<=0) return '<p class="alerta">Tu precio no cubre el costo de cada pieza: cada venta pierde dinero. Sube el precio o baja el costo.</p>';
var u=v.fijos/mc, um=(v.fijos+v.meta)/mc;
return '<p class="grande">'+num(Math.ceil(u),0)+' piezas al mes</p>'+
 '<table><tr><td>Ganas por pieza (margen de contribución)</td><td>'+dinero(mc)+'</td></tr>'+
 '<tr><td>Venta mínima para no perder</td><td>'+dinero(Math.ceil(u)*v.precio)+'</td></tr>'+
 '<tr><td>Piezas por día (30 días)</td><td>'+num(u/30,1)+'</td></tr>'+
 '<tr><td>Piezas para ganar '+dinero(v.meta)+'</td><td>'+num(Math.ceil(um),0)+' ('+dinero(Math.ceil(um)*v.precio)+')</td></tr></table>';
""",
    explicacion="""
<p><b>Punto de equilibrio = gastos fijos ÷ (precio − costo variable)</b>. La resta de arriba se llama margen de contribución: lo que cada pieza aporta para pagar tus gastos fijos.</p>""",
    faqs=[
        ("¿Qué son los gastos fijos?", "Los que pagas aunque no vendas nada: renta, sueldos, internet, luz base, contador."),
        ("¿Qué es el costo variable?", "Lo que cuesta cada pieza que vendes: materia prima, empaque, comisión, envío."),
    ],
    producto="negocio",
    fuentes="Fórmula estándar de análisis costo-volumen-utilidad.",
))

# ---------------------------------------------------------------- COCINA
C.append(dict(
    slug="convertir-receta-de-horno-a-freidora-de-aire",
    categoria="Cocina",
    titulo="Convertir receta de horno a freidora de aire: temperatura y tiempo",
    h1="Convierte tu receta de horno a freidora de aire",
    desc="Pon la temperatura y el tiempo de tu receta de horno y te decimos cuánto ponerle en la freidora de aire, en grados centígrados o Fahrenheit.",
    intro="La freidora de aire es un horno pequeño con mucho aire, así que cocina más rápido. La regla general: unos 15 °C menos y 20 % menos de tiempo.",
    campos=[
        dict(id="temp", label="Temperatura del horno", value=180, step=5),
        dict(id="unidad", label="Unidad", type="select", value=0, opciones=[(0, "°C"), (1, "°F")]),
        dict(id="min", label="Minutos en el horno", value=40, step=1),
    ],
    js="""
var c=v.unidad?(v.temp-32)*5/9:v.temp, fc=Math.round((c-15)/5)*5, ff=Math.round((fc*9/5+32)/5)*5, m=Math.round(v.min*0.8);
return '<p class="grande">'+fc+' °C ('+ff+' °F) por '+m+' minutos</p>'+
 '<p>Revisa a los <b>'+Math.round(m*0.6)+' minutos</b> y voltea o agita la canastilla a la mitad.</p>'+
 '<p class="nota">Es una guía general: cada freidora calienta distinto. Con carnes, usa termómetro (pollo: 74 °C por dentro).</p>';
""",
    explicacion="""
<p>Regla general para pasar del horno a la freidora de aire: <b>baja unos 15 °C (25 °F)</b> y <b>reduce el tiempo cerca de 20 %</b>. No llenes de más la canastilla: si el aire no circula, no dora parejo.</p>""",
    faqs=[
        ("¿A cuántos grados se pone la freidora de aire si en el horno son 180 °C?", "A unos 165 °C, con cerca de 20 % menos de tiempo."),
        ("¿Se precalienta la freidora de aire?", "No siempre, pero 3 a 5 minutos de precalentado ayudan a que dore mejor."),
        ("¿Cuál es la temperatura segura para el pollo?", "74 °C en la parte más gruesa, medido con termómetro."),
    ],
    producto="freidora",
    fuentes="Guías de uso de fabricantes de freidoras de aire; USDA (temperaturas internas seguras).",
))

# ---------------------------------------------------------------- SALUD
C.append(dict(
    slug="calculadora-ayuno-intermitente",
    categoria="Salud y bienestar",
    titulo="Calculadora de ayuno intermitente 16:8, 18:6 y más: tu horario",
    h1="Calculadora de horario de ayuno intermitente",
    desc="Pon la hora de tu última comida y el tipo de ayuno (12:12, 14:10, 16:8, 18:6, 20:4) y te decimos a qué hora romper el ayuno y tu ventana para comer.",
    intro="Elige tu tipo de ayuno y la hora en que terminas de cenar. Te armamos tu horario del día.",
    campos=[
        dict(id="hora", label="Hora de tu última comida", type="time", value="20:00"),
        dict(id="tipo", label="Tipo de ayuno", type="select", value=16,
             opciones=[(12, "12:12 (para empezar)"), (14, "14:10"), (16, "16:8 (el más común)"), (18, "18:6"), (20, "20:4")]),
    ],
    js="""
var p=String(v.hora).split(':'), ini=(+p[0])*60+(+p[1]||0), fin=(ini+v.tipo*60)%1440, cierre=(fin+(24-v.tipo)*60)%1440;
function h(x){var H=Math.floor(x/60),M=x%60,ap=H<12?'a. m.':'p. m.',h12=H%12||12;return h12+':'+(M<10?'0':'')+M+' '+ap;}
return '<p class="grande">Rompe el ayuno a las '+h(fin)+'</p>'+
 '<table><tr><td>Ayunas</td><td>'+v.tipo+' horas, de '+h(ini)+' a '+h(fin)+'</td></tr>'+
 '<tr><td>Tu ventana para comer</td><td>'+(24-v.tipo)+' horas, de '+h(fin)+' a '+h(cierre)+'</td></tr></table>'+
 '<p class="nota">Durante el ayuno puedes tomar agua, café o té sin azúcar. Si tienes diabetes, presión alta, estás embarazada o tomas medicamentos, consulta a tu médico antes de ayunar.</p>';
""",
    explicacion="""
<p>El ayuno intermitente alterna horas sin comer con una ventana para comer. En el <b>16:8</b> ayunas 16 horas (contando las de dormir) y comes en 8. Lo más fácil es empezar con <b>12:12</b> y subir poco a poco.</p>""",
    faqs=[
        ("¿Qué puedo tomar durante el ayuno intermitente?", "Agua, agua mineral, café negro y té sin azúcar ni leche."),
        ("¿Cuál es el mejor horario para el ayuno 16:8?", "Uno que puedas sostener: por ejemplo, cenar a las 8 p. m. y desayunar al mediodía."),
        ("¿Quién no debe hacer ayuno intermitente?", "Embarazadas, personas con trastornos de la alimentación, y quien tenga diabetes o tome medicamentos sin supervisión médica."),
    ],
    producto="ayuno",
    fuentes="Información general de divulgación; no sustituye la consulta médica.",
))

C.append(dict(
    slug="interpretar-presion-arterial",
    categoria="Salud y bienestar",
    titulo="¿Mi presión está bien? Calculadora para interpretar la presión arterial",
    h1="¿Tu presión está bien? Interpreta tu lectura",
    desc="Escribe tu presión (sistólica y diastólica, por ejemplo 120/80) y te decimos en qué categoría está: normal, elevada, hipertensión etapa 1 o 2, o crisis.",
    intro="La presión se escribe con dos números, por ejemplo 120/80. El de arriba es la sistólica y el de abajo la diastólica. Escríbelos aquí.",
    campos=[
        dict(id="sis", label="Número de arriba (sistólica)", value=118, step=1),
        dict(id="dia", label="Número de abajo (diastólica)", value=76, step=1),
    ],
    js="""
var s=v.sis, d=v.dia, c, cl;
if (s>180||d>120){c='Crisis hipertensiva';cl='alerta';}
else if (s>=140||d>=90){c='Hipertensión etapa 2';cl='alerta';}
else if (s>=130||d>=80){c='Hipertensión etapa 1';cl='aviso';}
else if (s>=120){c='Presión elevada';cl='aviso';}
else {c='Normal';cl='ok';}
return '<p class="grande '+cl+'">'+s+'/'+d+': '+c+'</p>'+
 (c==='Crisis hipertensiva'?'<p class="alerta">Espera 5 minutos y vuelve a medir. Si sigue igual o tienes dolor de pecho, falta de aire, dolor de cabeza fuerte o cambios en la vista, ve a urgencias o llama al 911.</p>':'')+
 '<p class="nota">Una sola lectura no es diagnóstico. Mide varios días a la misma hora, anota tus resultados y llévalos a tu médico.</p>';
""",
    explicacion="""
<table><tr><th>Categoría</th><th>Sistólica (arriba)</th><th></th><th>Diastólica (abajo)</th></tr>
<tr><td>Normal</td><td>menos de 120</td><td>y</td><td>menos de 80</td></tr>
<tr><td>Elevada</td><td>120 a 129</td><td>y</td><td>menos de 80</td></tr>
<tr><td>Hipertensión etapa 1</td><td>130 a 139</td><td>o</td><td>80 a 89</td></tr>
<tr><td>Hipertensión etapa 2</td><td>140 o más</td><td>o</td><td>90 o más</td></tr>
<tr><td>Crisis</td><td>más de 180</td><td>y/o</td><td>más de 120</td></tr></table>
<p>Para medir bien: siéntate 5 minutos antes, con la espalda apoyada, los pies en el piso y el brazo a la altura del corazón. No tomes café ni fumes 30 minutos antes.</p>""",
    faqs=[
        ("¿Cuál es la presión normal de un adulto?", "Menos de 120/80 según la Asociación Americana del Corazón."),
        ("¿140/90 es presión alta?", "Sí, es hipertensión etapa 2 si se repite en varias mediciones. Consulta a tu médico."),
        ("¿A qué hora es mejor medir la presión?", "En la mañana antes de tomar medicamentos y en la noche, siempre a la misma hora."),
    ],
    producto="salud",
    fuentes="American Heart Association, guía de presión arterial 2017 y 2025. Información general; no sustituye la consulta médica.",
))

# ---------------------------------------------------------------- FAMILIA
C.append(dict(
    slug="tiempo-de-pantalla-recomendado-por-edad",
    categoria="Familia",
    titulo="¿Cuánto tiempo de pantalla según la edad de tu hijo? Calculadora",
    h1="¿Cuánto tiempo de pantalla le toca a tu hijo?",
    desc="Pon la edad de tu hijo y las horas que pasa frente a pantallas, y te decimos qué recomiendan la OMS y los pediatras, y cuánto tendrías que bajar.",
    intro="Celular, tableta, tele y videojuegos cuentan. Escribe la edad y el tiempo de un día normal.",
    campos=[
        dict(id="edad", label="Edad de tu hijo (años)", value=6, step=1),
        dict(id="horas", label="Horas de pantalla en un día normal", value=3, step=0.5),
    ],
    js="""
var e=v.edad, rec, max;
if (e<2){rec='Evitar pantallas, salvo videollamadas con la familia.';max=0;}
else if (e<=5){rec='Máximo 1 hora al día, de buen contenido y acompañado de un adulto.';max=1;}
else if (e<=12){rec='Límites claros y constantes: que la pantalla no le quite sueño, juego activo ni tareas. Muchas familias usan hasta 2 horas de pantalla de entretenimiento.';max=2;}
else {rec='Acuerdos con el adolescente: horarios sin celular (comidas y una hora antes de dormir) y equilibrio con sueño, ejercicio y escuela.';max=2;}
var dif=v.horas-max;
return '<p class="grande">'+(dif>0?'Bajar '+num(dif,1)+' h al día':'Va bien')+'</p><p>'+rec+'</p>'+
 (dif>0?'<p>Al año son <b>'+num(dif*365,0)+' horas</b> extra de pantalla, como <b>'+num(dif*365/24,0)+' días completos</b>.</p>':'')+
 '<p class="nota">Baja de a poco: 15 a 30 minutos por semana funciona mejor que quitarla de golpe.</p>';
""",
    explicacion="""
<p>La Organización Mundial de la Salud recomienda <b>nada de pantallas antes de los 2 años</b> y <b>máximo 1 hora al día de 2 a 4 años</b>. La Academia Americana de Pediatría sugiere 1 hora de contenido de calidad de 2 a 5 años y, desde los 6, límites constantes que no le quiten horas de sueño, actividad física ni convivencia.</p>""",
    faqs=[
        ("¿Cuántas horas de pantalla puede ver un niño de 5 años?", "Máximo 1 hora al día, de contenido de calidad y acompañado de un adulto."),
        ("¿Cuánto tiempo de celular debe usar un niño de 10 años?", "No hay un número oficial; los pediatras piden límites constantes. Muchas familias usan hasta 2 horas de entretenimiento al día."),
    ],
    producto="pantallas",
    fuentes="OMS, directrices sobre actividad física, sedentarismo y sueño para menores de 5 años (2019); Academia Americana de Pediatría.",
))

# ================================================================ TANDA 2 (17 dic 2026)
VAC_JS = "function vacDias(a){ if(a<1) return 12; if(a<=5) return 12+2*(a-1); return 20+2*Math.ceil((a-5)/5); }"

C.append(dict(
    slug="calculadora-finiquito-y-liquidacion",
    categoria="Trabajo y dinero",
    titulo="Calculadora de finiquito y liquidación 2026 México (LFT)",
    h1="Calculadora de finiquito y liquidación",
    desc="Calcula tu finiquito o tu liquidación en México con la Ley Federal del Trabajo 2026: aguinaldo y vacaciones proporcionales, prima vacacional, prima de antigüedad e indemnización de 3 meses.",
    intro="Si renuncias te toca el finiquito. Si te despiden sin causa justificada te toca la liquidación, que es el finiquito más una indemnización. Pon tus fechas y tu salario.",
    campos=[
        dict(id="sal", label="Tu salario diario ($)", value=400, step=1, ayuda="Si ganas por mes, divide tu sueldo mensual entre 30."),
        dict(id="ini", label="Fecha en que entraste a trabajar", type="date", value="2021-03-01"),
        dict(id="fin", label="Fecha de tu último día", type="date", value="2026-12-15"),
        dict(id="pend", label="Días trabajados que todavía no te pagan", value=0, step=1),
        dict(id="tipo", label="¿Cómo terminó tu trabajo?", type="select", value=0,
             opciones=[(0, "Renuncié (finiquito)"), (1, "Me despidieron sin causa (liquidación)")]),
        dict(id="veinte", label="¿Sumar 20 días por año?", type="select", value=0,
             opciones=[(0, "No"), (1, "Sí (solo en casos especiales, ver abajo)")]),
    ],
    js=VAC_JS + """
var a=new Date(v.ini+'T00:00:00'), b=new Date(v.fin+'T00:00:00'); if(!(b>a)) return '<p class="alerta">Revisa las fechas: el último día debe ser después de la fecha de entrada.</p>';
var DIA=86400000, anios=b.getFullYear()-a.getFullYear(); var aniv=new Date(a); aniv.setFullYear(a.getFullYear()+anios); if(aniv>b){anios--; aniv.setFullYear(aniv.getFullYear()-1);}
var desdeAniv=Math.round((b-aniv)/DIA)+1, enero=new Date(b.getFullYear(),0,1), dAno=Math.round((b-(a>enero?a:enero))/DIA)+1;
var ag=v.sal*15*dAno/365, dv=vacDias(anios+1), vac=v.sal*dv*desdeAniv/365, prima=vac*0.25, pend=v.sal*v.pend;
var antigTot=(b-a)/DIA/365, salPA=Math.min(v.sal,2*SM), pa=0;
if (v.tipo===1 || antigTot>=15) pa=12*salPA*antigTot;
var ind=v.tipo===1?90*v.sal:0, veinte=(v.tipo===1&&v.veinte)?20*v.sal*antigTot:0;
var tot=pend+ag+vac+prima+pa+ind+veinte;
return '<p class="grande">'+dinero(tot)+(v.tipo?' de liquidación':' de finiquito')+'</p>'+
 '<table><tr><td>Antigüedad</td><td>'+num(antigTot,2)+' años</td></tr>'+
 (pend?'<tr><td>Días pendientes de pago</td><td>'+dinero(pend)+'</td></tr>':'')+
 '<tr><td>Aguinaldo proporcional ('+dAno+' días de '+b.getFullYear()+')</td><td>'+dinero(ag)+'</td></tr>'+
 '<tr><td>Vacaciones proporcionales ('+dv+' días por año)</td><td>'+dinero(vac)+'</td></tr>'+
 '<tr><td>Prima vacacional (25 %)</td><td>'+dinero(prima)+'</td></tr>'+
 (pa?'<tr><td>Prima de antigüedad (12 días por año)</td><td>'+dinero(pa)+'</td></tr>':'')+
 (ind?'<tr><td>Indemnización (3 meses)</td><td>'+dinero(ind)+'</td></tr>':'')+
 (veinte?'<tr><td>20 días por año</td><td>'+dinero(veinte)+'</td></tr>':'')+'</table>'+
 '<p class="nota">Es una estimación antes de impuestos. Si ya tomaste vacaciones de este año, réstalas. Para un despido, revisa tu caso en la Procuraduría Federal de la Defensa del Trabajo (Profedet), que es gratis.</p>';
""",
    explicacion="""
<p><b>Finiquito</b> (te toca siempre, aunque renuncies): días trabajados sin pagar + aguinaldo proporcional (15 días × días trabajados en el año ÷ 365) + vacaciones proporcionales + prima vacacional del 25 %.</p>
<p><b>Vacaciones</b> desde la reforma de 2023 (art. 76 LFT): 12 días el primer año y 2 más cada año hasta 20 en el quinto; después, 2 días más cada 5 años.</p>
<p><b>Prima de antigüedad</b> (art. 162): 12 días por año trabajado, con salario tope de 2 salarios mínimos ($630.08 diarios en 2026). Te toca si te despiden o, si renuncias, solo con 15 años o más.</p>
<p><b>Liquidación</b> por despido injustificado (art. 48 y 50): finiquito + 3 meses de salario + prima de antigüedad. Los <b>20 días por año</b> aplican sobre todo cuando el patrón se niega a reinstalarte; por eso aquí es opcional.</p>""",
    faqs=[
        ("¿Cuál es la diferencia entre finiquito y liquidación?", "El finiquito es lo que te deben por lo trabajado (te toca siempre). La liquidación es el finiquito más la indemnización cuando te despiden sin causa justificada."),
        ("¿Cuántos días de vacaciones me tocan en 2026?", "12 días el primer año, 14 el segundo, 16 el tercero, 18 el cuarto y 20 el quinto. Del sexto al décimo, 22 días."),
        ("¿Si renuncio me toca prima de antigüedad?", "Solo si tienes 15 años o más trabajando ahí."),
        ("¿Dónde me asesoran gratis si me despidieron?", "En la Procuraduría Federal de la Defensa del Trabajo (Profedet), sin costo."),
    ],
    producto="negocio",
    fuentes="Ley Federal del Trabajo (arts. 48, 50, 76, 80, 87 y 162, con la reforma de vacaciones de 2023), CONASAMI (salario mínimo 2026).",
))

C.append(dict(
    slug="dias-de-vacaciones-por-antiguedad-2026",
    categoria="Trabajo y dinero",
    titulo="¿Cuántos días de vacaciones me tocan en 2026? Calculadora y tabla",
    h1="¿Cuántos días de vacaciones te tocan?",
    desc="Calcula tus días de vacaciones según tu antigüedad con la ley de 2026 (vacaciones dignas) y cuánto te toca de prima vacacional.",
    intro="Desde 2023 la ley da más vacaciones. Pon tus años trabajando en la empresa y tu salario.",
    campos=[
        dict(id="anios", label="Años cumplidos trabajando en la empresa", value=1, step=1, ayuda="Si aún no cumples un año, pon 1: te tocan las del primer año al cumplirlo."),
        dict(id="sal", label="Tu salario diario ($)", value=400, step=1),
    ],
    js=VAC_JS + """
var a=Math.max(1,Math.round(v.anios)), d=vacDias(a), pago=d*v.sal, pr=pago*0.25;
return '<p class="grande">'+d+' días de vacaciones</p>'+
 '<table><tr><td>Pago de tus días de vacaciones</td><td>'+dinero(pago)+'</td></tr>'+
 '<tr><td>Prima vacacional (25 %)</td><td>'+dinero(pr)+'</td></tr>'+
 '<tr><td>El próximo año te tocarán</td><td>'+vacDias(a+1)+' días</td></tr></table>'+
 '<p class="nota">La prima vacacional es mínimo 25 % del pago de tus días de vacaciones. Tu empresa puede darte más, nunca menos.</p>';
""",
    explicacion="""
<table><tr><th>Años trabajados</th><th>Días de vacaciones</th></tr>
<tr><td>1</td><td>12</td></tr><tr><td>2</td><td>14</td></tr><tr><td>3</td><td>16</td></tr><tr><td>4</td><td>18</td></tr><tr><td>5</td><td>20</td></tr>
<tr><td>6 a 10</td><td>22</td></tr><tr><td>11 a 15</td><td>24</td></tr><tr><td>16 a 20</td><td>26</td></tr><tr><td>21 a 25</td><td>28</td></tr><tr><td>26 a 30</td><td>30</td></tr></table>
<p>Así quedó el artículo 76 de la Ley Federal del Trabajo con la reforma de "vacaciones dignas" (vigente desde el 1 de enero de 2023). Al menos 12 días deben ser seguidos si tú quieres.</p>""",
    faqs=[
        ("¿Cuántos días de vacaciones me tocan con 1 año?", "12 días."),
        ("¿Cuántos días de vacaciones me tocan con 5 años?", "20 días."),
        ("¿Cuánto es la prima vacacional?", "Mínimo 25 % de lo que te pagan por tus días de vacaciones."),
    ],
    producto="negocio",
    fuentes="Ley Federal del Trabajo (arts. 76, 78 y 80), reforma publicada en el DOF el 27 de diciembre de 2022.",
))

C.append(dict(
    slug="pension-a-los-60-o-a-los-65",
    categoria="Pensión y retiro",
    titulo="¿Me pensiono a los 60 o a los 65? Calculadora IMSS Ley 73",
    h1="¿Te conviene pensionarte a los 60 o a los 65?",
    desc="Compara cuánto recibirías de pensión del IMSS por Ley 73 a los 60, 61, 62, 63, 64 y 65 años, y cuánto dinero juntarías en total hasta los 80.",
    intro="Cada año que esperas tu pensión sube 5 %, pero la cobras menos tiempo. Aquí ves las dos cosas lado a lado.",
    campos=[
        dict(id="sp", label="Salario promedio diario de tus últimas 250 semanas ($)", value=600, step=1),
        dict(id="sem", label="Semanas cotizadas hoy", value=1150, step=1),
        dict(id="sigue", label="¿Sigues cotizando mientras esperas?", type="select", value=0,
             opciones=[(0, "No"), (1, "Sí, 52 semanas más por año")]),
    ],
    js="""
if (v.sem < 500) return '<p class="alerta">Con menos de 500 semanas no hay pensión por Ley 73.</p>';
var TABLA=[[1,80,0.563],[1.25,77.11,0.814],[1.5,58.18,1.178],[1.75,49.23,1.43],[2,42.67,1.615],[2.25,37.65,1.756],[2.5,33.68,1.868],[2.75,30.48,1.958],[3,27.83,2.033],[3.25,25.6,2.096],[3.5,23.7,2.149],[3.75,22.07,2.195],[4,20.65,2.235],[4.25,19.39,2.271],[4.5,18.29,2.302],[4.75,17.3,2.33],[5,16.41,2.355],[5.25,15.61,2.377],[5.5,14.88,2.398],[5.75,14.22,2.416],[6,13.62,2.433],[999,13,2.45]];
function pen(sem,edad){ var sp=Math.min(v.sp,25*UMA), ve=Math.round(sp/SM*100)/100, f; for(var i=0;i<TABLA.length;i++){ if(ve<=TABLA[i][0]){f=TABLA[i];break;} }
 var x=sem-500, a=Math.floor(x/52), r=x%52, ae=a+(r>26?1:(r>=13?0.5:0)); var base=sp*MES*(f[1]+f[2]*ae)/100;
 var ca=Math.max(base,Math.min(base*1.15,sp*MES)); var fe={60:.75,61:.8,62:.85,63:.9,64:.95,65:1}[edad]; return Math.max(ca*fe*1.11, SM*MES); }
var filas='', mejor=0, mejorE=60;
for (var e=60;e<=65;e++){ var s=v.sem+(v.sigue?52*(e-60):0), m=pen(s,e), tot=m*13*(80-e); if(tot>mejor){mejor=tot;mejorE=e;}
 filas+='<tr><td>'+e+' años</td><td>'+dinero(m)+' al mes</td><td>'+dinero(tot)+'</td></tr>'; }
return '<p class="grande">Hasta los 80 años juntas más pensionándote a los '+mejorE+'</p>'+
 '<table><tr><th>Edad</th><th>Pensión</th><th>Total hasta los 80 (con aguinaldo)</th></tr>'+filas+'</table>'+
 '<p class="nota">Suponemos que vives hasta los 80 y que recibes 13 pagos al año (12 meses + aguinaldo). Las cantidades están en pesos de 2026; la pensión sube cada año con la inflación.</p>';
""",
    explicacion="""
<p>En la Ley 73, a los 60 años cobras el <b>75 %</b> de lo que te tocaría a los 65, y sube 5 % por cada año que esperas (80 %, 85 %, 90 %, 95 % y 100 %). Si sigues cotizando mientras esperas, también suben tus semanas y tu porcentaje.</p>
<p>Pensionarte antes da menos al mes pero lo cobras más años. La tabla compara el total que juntarías hasta los 80 años para que decidas con números.</p>""",
    faqs=[
        ("¿Cuánto pierdo si me pensiono a los 60?", "Cobras 75 % de lo que te tocaría a los 65, es decir, 25 % menos cada mes, de por vida."),
        ("¿Conviene esperar a los 65?", "Depende de tu salud, de si puedes seguir cotizando y de si necesitas el dinero ya. Si sigues cotizando, esperar casi siempre da más al mes."),
    ],
    producto="pension",
    fuentes="Ley del Seguro Social de 1973 (arts. 167 y 171), INEGI (UMA 2026), CONASAMI (salario mínimo 2026).",
))

C.append(dict(
    slug="calculadora-imc-indice-de-masa-corporal",
    categoria="Salud y bienestar",
    titulo="Calculadora de IMC (índice de masa corporal) para adultos",
    h1="Calculadora de IMC (índice de masa corporal)",
    desc="Calcula tu índice de masa corporal con tu peso y tu estatura y ve en qué categoría estás según la OMS: bajo peso, normal, sobrepeso u obesidad.",
    intro="El IMC relaciona tu peso con tu estatura. Es una guía rápida para adultos, no un diagnóstico.",
    campos=[
        dict(id="peso", label="Tu peso (kg)", value=75, step=0.1),
        dict(id="est", label="Tu estatura (cm)", value=165, step=1),
    ],
    js="""
var m=v.est/100; if(m<=0) return '<p class="alerta">Escribe tu estatura en centímetros.</p>';
var imc=v.peso/(m*m), c, cl='ok';
if(imc<18.5){c='Bajo peso';cl='aviso';} else if(imc<25){c='Peso normal';} else if(imc<30){c='Sobrepeso';cl='aviso';} else if(imc<35){c='Obesidad grado 1';cl='alerta';} else if(imc<40){c='Obesidad grado 2';cl='alerta';} else {c='Obesidad grado 3';cl='alerta';}
var min=18.5*m*m, max=24.9*m*m;
return '<p class="grande '+cl+'">IMC '+num(imc,1)+': '+c+'</p>'+
 '<p>Para tu estatura, el peso del rango normal va de <b>'+num(min,1)+' a '+num(max,1)+' kg</b>.</p>'+
 '<p class="nota">El IMC no distingue músculo de grasa. Mide también tu cintura: en mujeres, más de 80 cm, y en hombres, más de 90 cm, se considera riesgo en población mexicana. Consulta a tu médico.</p>';
""",
    explicacion="""
<p><b>IMC = peso (kg) ÷ estatura (m)²</b>. Ejemplo: 75 kg y 1.65 m → 75 ÷ 2.72 = 27.5.</p>
<table><tr><th>IMC</th><th>Categoría (OMS)</th></tr><tr><td>Menos de 18.5</td><td>Bajo peso</td></tr><tr><td>18.5 a 24.9</td><td>Normal</td></tr><tr><td>25 a 29.9</td><td>Sobrepeso</td></tr><tr><td>30 a 34.9</td><td>Obesidad grado 1</td></tr><tr><td>35 a 39.9</td><td>Obesidad grado 2</td></tr><tr><td>40 o más</td><td>Obesidad grado 3</td></tr></table>""",
    faqs=[
        ("¿Cuál es un IMC normal?", "De 18.5 a 24.9 según la Organización Mundial de la Salud."),
        ("¿El IMC sirve para niños?", "No. En niños y adolescentes se usan tablas por edad y sexo."),
    ],
    producto="ayuno",
    fuentes="Organización Mundial de la Salud (clasificación del IMC); NOM-008-SSA3-2017 y Secretaría de Salud (circunferencia de cintura). Información general; no sustituye la consulta médica.",
))

C.append(dict(
    slug="interpretar-glucosa-en-ayunas",
    categoria="Salud y bienestar",
    titulo="¿Mi glucosa está bien? Interpreta tu glucosa en ayunas",
    h1="¿Tu glucosa en ayunas está bien?",
    desc="Escribe tu nivel de glucosa en ayunas (mg/dL) y te decimos si está normal, en rango de prediabetes o de diabetes según la Asociación Americana de Diabetes.",
    intro="La glucosa en ayunas se mide después de 8 horas sin comer. Escribe tu resultado en mg/dL.",
    campos=[dict(id="g", label="Glucosa en ayunas (mg/dL)", value=92, step=1)],
    js="""
var g=v.g, c, cl;
if(g<70){c='Baja (hipoglucemia)';cl='alerta';} else if(g<100){c='Normal';cl='ok';} else if(g<126){c='Rango de prediabetes';cl='aviso';} else {c='Rango de diabetes';cl='alerta';}
return '<p class="grande '+cl+'">'+g+' mg/dL: '+c+'</p>'+
 (g<70?'<p class="alerta">Si tienes sudor, temblor o mareo, come o toma algo con azúcar y busca atención médica.</p>':'')+
 '<p class="nota">Una sola medición no es diagnóstico. El médico lo confirma con otra prueba. Anota tus resultados con fecha y hora y llévalos a tu consulta.</p>';
""",
    explicacion="""
<table><tr><th>Glucosa en ayunas</th><th>Resultado</th></tr><tr><td>Menos de 70 mg/dL</td><td>Baja</td></tr><tr><td>70 a 99 mg/dL</td><td>Normal</td></tr><tr><td>100 a 125 mg/dL</td><td>Prediabetes</td></tr><tr><td>126 mg/dL o más (en dos pruebas)</td><td>Diabetes</td></tr></table>
<p>Mide en ayunas (8 horas sin comer, solo agua), de preferencia en la mañana.</p>""",
    faqs=[
        ("¿Cuál es la glucosa normal en ayunas?", "De 70 a 99 mg/dL."),
        ("¿110 de glucosa en ayunas es malo?", "Está en rango de prediabetes (100 a 125). Consulta a tu médico; con cambios en la alimentación y actividad muchas veces se puede revertir."),
    ],
    producto="salud",
    fuentes="American Diabetes Association, Standards of Care in Diabetes. Información general; no sustituye la consulta médica.",
))

C.append(dict(
    slug="ocupacion-minima-airbnb-para-no-perder",
    categoria="Airbnb y rentas",
    titulo="¿Cuántas noches necesitas rentar tu Airbnb para no perder dinero?",
    h1="¿Cuántas noches al mes necesita tu Airbnb para no perder?",
    desc="Calcula la ocupación mínima de tu Airbnb para cubrir renta o hipoteca, servicios y limpiezas, y cuántas noches necesitas para llegar a tu meta de ganancia.",
    intro="Antes de abrir tu Airbnb, saca este número: cuántas noches al mes tienes que rentar solo para salir tablas.",
    campos=[
        dict(id="precio", label="Precio por noche ($)", value=1200, step=10),
        dict(id="fijos", label="Gastos fijos al mes: renta o hipoteca, servicios, internet ($)", value=9000, step=100),
        dict(id="limp", label="Limpieza por estancia ($)", value=250, step=10),
        dict(id="noches", label="Noches promedio por estancia", value=2.5, step=0.5),
        dict(id="desc", label="Comisión + retención de ISR (%)", value=7, step=0.5),
        dict(id="meta", label="Ganancia que quieres al mes ($)", value=8000, step=100),
    ],
    js="""
var neto=v.precio*(1-v.desc/100)-v.limp/Math.max(v.noches,1); if(neto<=0) return '<p class="alerta">Con ese precio cada noche pierde dinero: sube el precio o baja la limpieza.</p>';
var n=v.fijos/neto, nm=(v.fijos+v.meta)/neto;
return '<p class="grande">'+Math.ceil(n)+' noches al mes ('+num(n/30*100,0)+' %)</p>'+
 '<table><tr><td>Te queda por noche (sin gastos fijos)</td><td>'+dinero(neto)+'</td></tr>'+
 '<tr><td>Noches para ganar '+dinero(v.meta)+'</td><td>'+Math.ceil(nm)+' ('+num(nm/30*100,0)+' %)</td></tr></table>'+
 (nm>30?'<p class="alerta">Tu meta necesita más de 30 noches al mes: con estos números no se alcanza. Sube el precio o baja gastos.</p>':'')+
 '<p class="nota">Si tu zona suele tener menos ocupación que el resultado, el negocio es riesgoso con estos números.</p>';
""",
    explicacion="""
<p>Noches para no perder = <b>gastos fijos ÷ (precio por noche − comisión − ISR − limpieza por noche)</b>. La limpieza se reparte entre las noches de cada estancia.</p>""",
    faqs=[
        ("¿Qué ocupación necesita un Airbnb para ser rentable?", "Depende de tus gastos y tu precio. Muchos anfitriones buscan que el punto de equilibrio quede abajo de 50 % para tener margen en temporada baja."),
    ],
    producto="anfitrion_cero",
    fuentes="Centro de ayuda de Airbnb (comisiones), Ley del ISR (art. 113-A).",
))

C.append(dict(
    slug="ajustar-porciones-de-una-receta",
    categoria="Cocina",
    titulo="Calculadora para ajustar porciones de una receta",
    h1="Ajusta las porciones de tu receta",
    desc="Pon para cuántas personas es tu receta y para cuántas quieres cocinar, y te decimos cuánto usar de cada ingrediente.",
    intro="¿La receta es para 4 y vienen 10? Escribe hasta 5 cantidades de la receta y te las ajustamos.",
    campos=[
        dict(id="de", label="La receta es para (personas)", value=4, step=1),
        dict(id="a", label="Quiero cocinar para (personas)", value=10, step=1),
        dict(id="i1", label="Ingrediente 1 (cantidad original)", value=500, step="any", ayuda="Gramos, tazas, piezas: la unidad que sea."),
        dict(id="i2", label="Ingrediente 2", value=2, step="any"),
        dict(id="i3", label="Ingrediente 3", value=1.5, step="any"),
        dict(id="i4", label="Ingrediente 4", value=0, step="any"),
        dict(id="i5", label="Ingrediente 5", value=0, step="any"),
    ],
    js="""
if(v.de<=0) return '<p class="alerta">Escribe para cuántas personas es la receta.</p>';
var f=v.a/v.de, filas='';
[v.i1,v.i2,v.i3,v.i4,v.i5].forEach(function(x,i){ if(x>0) filas+='<tr><td>Ingrediente '+(i+1)+': '+num(x,2)+'</td><td>'+num(x*f,2)+'</td></tr>'; });
return '<p class="grande">Multiplica todo por '+num(f,2)+'</p><table>'+filas+'</table>'+
 '<p class="nota">La sal y los condimentos súbelos poco a poco y prueba. En la freidora de aire no llenes de más la canastilla: si la cantidad crece, cocina en tandas con el mismo tiempo.</p>';
""",
    explicacion="""<p>Factor = <b>personas que quieres ÷ personas de la receta</b>. Multiplica cada ingrediente por ese número. El tiempo de cocción casi no cambia si cocinas en tandas; en horno con un molde más grande, revisa antes.</p>""",
    faqs=[("¿Cómo ajusto una receta para más personas?", "Divide las personas que quieres entre las de la receta y multiplica cada ingrediente por ese número.")],
    producto="freidora",
    fuentes="Regla de proporción estándar de cocina.",
))
