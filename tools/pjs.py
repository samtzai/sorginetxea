# Generador y verificador de fichas CoC 7e para Sorgin-etxea
BASE = {"Antropología":1,"Arte/Artesanía":5,"Buscar libros":20,"Cerrajería":1,"Charlatanería":5,"Ciencia":1,
"Combatir (Pelea)":25,"Conducir automóvil":20,"Contabilidad":5,"Crédito":0,"Derecho":5,"Descubrir":25,"Encanto":15,
"Equitación":5,"Escuchar":20,"Historia":5,"Intimidar":15,"Lanzar":20,"Mecánica":10,"Medicina":1,"Mitos de Cthulhu":0,
"Nadar":20,"Naturaleza":10,"Ocultismo":5,"Orientarse":10,"Otras lenguas":1,"Persuasión":10,"Primeros auxilios":30,
"Psicoanálisis":1,"Psicología":10,"Saltar":20,"Seguir rastros":10,"Sigilo":20,"Supervivencia":10,"Tasación":5,
"Trato con animales":5,"Trepar":20,"Armas de fuego (Arma corta)":20,"Armas de fuego (Fusil/Escopeta)":25}
def base(sk, ch):
    if sk=="Esquivar": return ch["DES"]//2
    if sk.startswith("Lengua propia"): return ch["EDU"]
    for k,v in BASE.items():
        if sk==k or sk.startswith(k.split(" (")[0]+" (") and k.split(" (")[0] in ("Arte/Artesanía","Ciencia","Otras lenguas","Supervivencia","Armas de fuego"):
            if k.startswith("Armas de fuego") and sk!=k: continue
            return v
    raise KeyError(sk)
def db(s):
    if s<=64: return "−2","−2"
    if s<=84: return "−1","−1"
    if s<=124: return "0","0"
    if s<=164: return "+1D4","1"
    return "+1D6","2"
def mov(ch, age):
    f,d,t=ch["FUE"],ch["DES"],ch["TAM"]
    m = 9 if (f>t and d>t) else (7 if (f<t and d<t) else 8)
    pen = 0 if age<40 else (age//10-3)
    return m, m-pen, pen

PJ = [
 dict(nombre="Don Mateo de Arana", edad=52, ocup="Clérigo (párroco de Begoña)", ocup_regla="Clérigo", pts=("EDU×4",lambda c:c["EDU"]*4),
  ch=dict(FUE=45,CON=55,TAM=65,DES=50,APA=55,INT=80,POD=70,EDU=85), suerte=55, cred=(9,60),
  occ={"Crédito":45,"Contabilidad":25,"Historia":60,"Buscar libros":55,"Escuchar":50,"Otras lenguas (Latín)":60,"Psicología":55,"Persuasión":60},
  per={"Ocultismo":25,"Primeros auxilios":40,"Descubrir":40,"Esquivar":30,"Otras lenguas (Euskera)":55,"Arte/Artesanía (Canto)":40,"Encanto":30}),
 dict(nombre="Luis Goikoetxea-Urrutia", edad=36, ocup="Corredor de fletes y heredero", ocup_regla="Diletante", pts=("EDU×2 + APA×2",lambda c:c["EDU"]*2+c["APA"]*2),
  ch=dict(FUE=60,CON=60,TAM=70,DES=65,APA=70,INT=65,POD=45,EDU=70), suerte=40, cred=(50,99),
  occ={"Crédito":65,"Armas de fuego (Arma corta)":45,"Otras lenguas (Inglés)":40,"Equitación":15,"Charlatanería":60,"Contabilidad":55,"Derecho":40},
  per={"Tasación":40,"Persuasión":45,"Psicología":35,"Conducir automóvil":30,"Esquivar":35,"Combatir (Pelea)":35,"Descubrir":30}),
 dict(nombre="Carmen Etxebarria", edad=27, ocup="Maestra y cronista cultural", ocup_regla="Escritor", pts=("EDU×4",lambda c:c["EDU"]*4),
  ch=dict(FUE=45,CON=60,TAM=50,DES=70,APA=65,INT=80,POD=65,EDU=75), suerte=60, cred=(9,30),
  occ={"Crédito":25,"Arte/Artesanía (Literatura)":40,"Historia":40,"Buscar libros":70,"Ocultismo":20,"Otras lenguas (Euskera)":60,"Psicología":55,"Descubrir":60},
  per={"Encanto":50,"Persuasión":35,"Escuchar":45,"Esquivar":45,"Otras lenguas (Francés)":30,"Arte/Artesanía (Canto)":35}),
 dict(nombre="Dr. Fermín Salaverria", edad=44, ocup="Médico de familia", ocup_regla="Doctor en medicina", pts=("EDU×4",lambda c:c["EDU"]*4),
  ch=dict(FUE=55,CON=60,TAM=65,DES=60,APA=50,INT=75,POD=55,EDU=85), suerte=50, cred=(30,80),
  occ={"Crédito":50,"Primeros auxilios":65,"Otras lenguas (Latín)":40,"Medicina":70,"Psicología":45,"Ciencia (Biología)":50,"Ciencia (Farmacia)":45,"Psicoanálisis":20},
  per={"Descubrir":55,"Buscar libros":40,"Persuasión":35,"Esquivar":35,"Otras lenguas (Francés)":25,"Conducir automóvil":30,"Escuchar":40,"Historia":20}),
 dict(nombre="Maialen Arrizabalaga", edad=31, ocup="Ama de llaves del caserío", ocup_regla="Granjero", pts=("EDU×2 + FUE×2",lambda c:c["EDU"]*2+c["FUE"]*2),
  ch=dict(FUE=65,CON=70,TAM=55,DES=60,APA=50,INT=65,POD=60,EDU=45), suerte=65, cred=(9,30),
  occ={"Crédito":15,"Arte/Artesanía (Cocina y labranza)":50,"Persuasión":30,"Mecánica":30,"Naturaleza":50,"Seguir rastros":50,"Trato con animales":45},
  per={"Otras lenguas (Castellano)":40,"Orientarse":40,"Escuchar":40,"Armas de fuego (Fusil/Escopeta)":40,"Sigilo":30,"Arte/Artesanía (Canto)":20}),
]
LP = {"Don Mateo de Arana":"Lengua propia (Castellano)","Luis Goikoetxea-Urrutia":"Lengua propia (Castellano)","Carmen Etxebarria":"Lengua propia (Castellano)","Dr. Fermín Salaverria":"Lengua propia (Castellano)","Maialen Arrizabalaga":"Lengua propia (Euskera)"}

def check(p):
    c=p["ch"]; rep=[]
    occ_budget=p["pts"][1](c); per_budget=c["INT"]*2
    final={}
    spent_o=0
    for sk,v in p["occ"].items():
        b=base(sk,c); final[sk]=v; spent_o+=v-b
    spent_p=0
    for sk,v in p["per"].items():
        prev=final.get(sk, base(sk,c)); final[sk]=v; spent_p+=v-prev
        assert v>=prev, sk
    final[LP[p["nombre"]]]=c["EDU"]
    lo,hi=p["cred"]; assert lo<=final["Crédito"]<=hi
    return final, occ_budget, spent_o, per_budget, spent_p

if __name__=="__main__":
    for p in PJ:
        f,ob,so,pb,sp=check(p); c=p["ch"]
        m=mov(c,p["edad"])
        print(p["nombre"], "occ",so,"/",ob," per",sp,"/",pb, "PV",(c["CON"]+c["TAM"])//10,"PM",c["POD"]//5,"DB",db(c["FUE"]+c["TAM"]),"MOV",m, "sum car", sum(c.values()))
