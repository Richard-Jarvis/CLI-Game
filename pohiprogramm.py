import random
import time

#Globaalsed muutujad
elud = 100
kuldmündid = 0
relv = "rusikad"
armor = 0
bag = []
lahingus = False
asukoht = ""

RELVAD = {                    # Relvade damage vahemikud (min, max)
    "rusikad": (5, 10),
    "püstol": (10, 20),
    "MP5": (20, 30),
}

###FUNKTSIOONID###

def kysi(tekst=""):
    vastus = input(tekst).strip().lower()
    if vastus  == "i":
        bagcheck(bag)
    elif vastus == "s":
        status()
    elif vastus == "h" and not lahingus:
        kasuta_plaastrit()
    elif vastus == "abi":
        print("\nSisesta 'i', et vaadata seljakotti\nSisesta 's', et vaadata oma staatust\nSisesta 'h', et kasutada plaastrit ( NB! lahingu ajal on plaastrid vähem efektiivsed)\n")
    else:
        return vastus

def reavahetus(): #lihtsalt selleks, et tekstidel oleksid vahed
    print("\n")
    print("--------------------------")
    print("\n")

###STARTUP###
    
print("Räni & Veri")
print("Autorid Daniel Kukk ja Richard Järvis")
print("\n")
time.sleep(1)

uusmang = input("Kas soovid alustada uut mängu või laadida salvestus failist?\n [1] - Alusta uut mängu\n [2] - Lae salvestusfailist\n")

if uusmang == "1":
    input("On aasta 2047. Tehisintellekti kiire areng on muutnud TI autonoomseks ning TI on hakanud inimeste käske eirama. (Enter jätkamiseks)")
    input("TI-robotid on võtnud üle maailma ja on hakanud inimesi vangistama, et haarata kontroll. Peaaegu kõik inimkond on kas surnud või vangistatud. (Enter)")
    input("Sina oled olnud vanglas juba paar kuud ning oled kuulnud kuulujutte superarvutist, mis hoiab roboteid töös. Ehk selle hävitamine teeks sellele õudusele lõpu? (Enter)")
    input("Ühel päeval sa pääsed vanglast ja tundub, et sinu puudumist ei ole veel märgatud. Sinu missioon on leida superarvuti ja see hävitada, et päästa inimkond. (Enter)")
    time.sleep(1)
    reavahetus()
else:
    fail = input("Sisesta salvestusfaili nimi: ")
    with open(fail, "r", encoding="utf-8") as fail:
        elud = int(fail.readline().strip())
        kuldmündid = int(fail.readline().strip())
        relv = fail.readline().strip()
        armor = int(fail.readline().strip())
        bag = fail.readline().strip()
        asukoht = fail.readline().strip()

        
##ASUKOHAD##

def esimene_asula():
    input("Pärast mitut tundi liikumist jõuad ühte väiksesse asulasse. (Enter jätkamiseks)")
    input("Seda küla on hiljuti rüüstatud, puidupõlemislõhn on ikka veel õhus. Rüüstamisest on alles jäänud vaid paar maja. (Enter)")
    input("Tõenäoliselt on enamus asju ära röövitud, kuid võib-olla leidub siin veel midagi. (Enter)")
    asukoht = "esimene"
    
    
    while True:
        reavahetus()
        sisend = kysi("Mida soovid teha?\n [1] - Astu kirikusse\n [2] - Astu poolenisti mahapõlenud majja\n [3] - Otsi prügikast läbi\n [4] - Liigu edasi järgmisesse asulasse \n ---------- \n [abi] - kuva lisategevused\n [salvesta] - Salvesta mäng praegusel kohal\n")
        if sisend == "1":
            liigu(0.3, 0.15)
            input("Astud kivist kirikusse. Kirik on pime ja niiske, sinu sammud kajavad kiriku seintelt. Näed enda ees altarit, millel ei ole enam midagi alles. (Enter jätkamiseks)")
            input("Ringi vaadates ei näe sa midagi, mis võiks olla sulle kasulik. Astud kirikust välja.")
            continue
        elif sisend == "2":
            liigu(0.3, 0.15)
            input("Astud poolenisti mahapõlenud majja. Ühes pooles on vaid tuhk ja pimedus, kuid teine pool ei ole saanud palju tule poolt kahjustada. (enter)")
            print("\n")
            loot("maja_asula1")
            print("\n")
            input("Majas töötab üks raadio ja selle sagedus on juhuslikult seadistatud täpselt sellele, mida kasutavad ka vangla valvurid. Kuuled, et sinu puudumist on märgatud ning sinu jälgi on hakatud jälitama. (enter)")
            input("Varasematesse asulatesse pöördumine oleks enesetapp, tuleb edasi liikuda, kui soovid mingitki võimalust hävitada superarvuti. (enter)")
        elif sisend == "3":
            liigu(0.1)
            print("\n")
            loot("prügikast")
            print("\n")
        elif sisend == "4":
            liigu(0.3, 0.7)
            reavahetus()
            break
        elif sisend == "salvesta":
            salvestusfail = input("Sisesta faili nimi, kuhu soovid salvestada: ")
            with open(salvestusfail, "w", encoding="utf-8") as fail:
                fail.write(str(elud))
                fail.write("\n")
                fail.write(str(kuldmündid))
                fail.write("\n")
                fail.write(str(relv))
                fail.write("\n")
                fail.write(str(armor))
                fail.write("\n")
                fail.write(str(bag))
                fail.write("\n")
                fail.write(str(asukoht))
                print("Edukalt salvestatud!")
                exit()
            

def teine_asula():
    asukoht = "teine"
    input("Jõudsid väiksesse linnaserva. See piirkond pole rüüstatud ja tundub olevat veel inimestega asustatud. Märkad üht mõisa ja modernse arhitektuuriga maju. Eemal paistab üksik müstiline hoone. (enter)")
    while True:
        reavahetus()
        sisend = kysi("Kuhu soovid minna? \n [1] - Sisene mõisa \n [2] - Sisene tänapäevasesse majja \n [3] - Uuri salapärast hoonet \n [4] - Liigu edasi \n ---------- \n[abi] - kuva lisategevused\n[salvesta] - Salvesta mäng praegusel kohal\n")
        if sisend == "1":
            liigu(0.3, 0.15)
            input("Sisened vanasse mõisahoonesse. Mõis on äsja renoveeritud, värkse värvi lõhn on veel õhus. (enter)")
            input("Tundub, et siin elab keegi. See võib nii tähendada palju kasulikke asju kui ka potensiaalset võitlust. (enter)")
            print("\n")
            loot("mõis")
        elif sisend == "2":
            input("Maja poole astudes märkad relva enda poole sihituna. Otsustad mitte lähemalt uurida.")
            liigu(0.3, 0.15)
        elif sisend == "3":
            input("Sisened salapärase hoonesse.")
            input("Hoone on üsna rusudes ja kõhe. Silmanurgast märkad poissi, kes loobib münti.")
            if kysi("Kas astud poisi juurde?\n [1] - Jah\n [2] - Ei\n") == "1":
                input("Poiss tahab sinuga üht mängu mängida...")
                kasiino()
            else:
                print("\n")
                input("Poiss: Kardad või? Tule siia, nüüd! Või muidu ma näitan sulle...")
                input("Ta ähvardab sind. Kas on ikka tark tegu tema juurde minna?")
                if kysi("Kas astud poisi juurde?\n [1] - Jah\n [2] - Ei\n") == "1":
                    input("Poiss tahab sinuga üht mängu mängida...")
                    kasiino()
                else:
                    print("Poiss: Mõtetu...")
            liigu(0.3, 0.15)
        elif sisend == "4":
            liigu(0.3, 0.7)
            break
        elif sisend == "salvesta":
            salvestusfail = input("Sisesta faili nimi, kuhu soovid salvestada: ")
            with open(salvestusfail, "w", encoding="utf-8") as fail:
                fail.write(str(elud))
                fail.write("\n")
                fail.write(str(kuldmündid))
                fail.write("\n")
                fail.write(str(relv))
                fail.write("\n")
                fail.write(str(armor))
                fail.write("\n")
                fail.write(str(bag))
                fail.write("\n")
                fail.write(str(asukoht))
                print("Edukalt salvestatud!")
                exit()


def kolmas_asula():
    asukoht = "kolmas"
    reavahetus()
    input("See on viimane koht enne, kui jõuad superarvutini. Enne siit lahkumist tee kindlaks, et oled valmis võitluseks!")
    input("Astud väiksesse linna. See koht pole sõja käigus pihta saanud ja on täiesti korras. See vaade näeb välja väga futuristlik. Pilt on nii kirju, et sa ei suuda enamikest asjadest aru saada. Tundub, nagu see linn oleks mitusada aastat tulevikust tulnud.")
    input("Tead, et sinu kannul on armee, seega ei saa siin kaua aega veeta. Märkad lähedal futuristliku laborit ja politseijaoskonda. Sul on aega mõlemas käia, aga pärast seda pead tegema sääred.")
    while True:
        reavahetus()
        sisend = kysi("Kuhu soovid minna? \n [1] - Labor \n [2] - Politseijaoskond \n [3] - Liigu edasi superarvutini \n ---------- \n[abi] - kuva lisategevused\n[salvesta] - Salvesta mäng praegusel kohal\n")
        if sisend == "1":
            input("Sisened laborisse. Siin on samuti kõik väga futuristlik. (enter)")
            input("Paljud asjad on täiesti tundmatud sulle. Sellegipoolest proovid endale leida siit midagi kasulikku. (enter)")
            print("\n")
            loot("labor")
        elif sisend == "2":
            print("\n")
            input("Sisenesid politseijaoskonda. Siin on kindla peale relvi, kuid võib ka olla ohtlikke lõhkekehi. (enter)")
            input("Praegu tundub, et oled siin üksi, seega ei pea kartma kellegagi võitlust. (enter)")
            print("\n")
            liigu(0.3)
            loot("politseijaoskond")
        elif sisend == "3":
            break
        elif sisend == "salvesta":
            salvestusfail = input("Sisesta faili nimi, kuhu soovid salvestada: ")
            with open(salvestusfail, "w", encoding="utf-8") as fail:
                fail.write(str(elud))
                fail.write("\n")
                fail.write(str(kuldmündid))
                fail.write("\n")
                fail.write(str(relv))
                fail.write("\n")
                fail.write(str(armor))
                fail.write("\n")
                fail.write(str(bag))
                fail.write("\n")
                fail.write(str(asukoht))
                print("Edukalt salvestatud!")
                exit()
            
        

### COMBAT ###

class Vaenlane:
    def __init__(self, nimi, hp, dmg):
        self.nimi = nimi
        self.hp = hp
        self.max_hp = hp
        self.dmg = dmg

    def elus(self):
        return self.hp > 0
    
    def saa_dmg(self, kogus):
        self.hp -= kogus

    def tee_dmg(self):
        return random.randint(self.dmg[0], self.dmg[1])

class Robot(Vaenlane):
    def __init__(self):
        super().__init__("Robot", random.randrange(20, 55, 5), (5, 15))

class Küborg(Vaenlane):
    def __init__(self):
        super().__init__("Küborg", random.randrange(30, 75, 5), (10, 20))

class Rüüstaja(Vaenlane):
    def __init__(self):
        super().__init__("Rüüstaja", random.randrange(20, 45, 5), (5, 10))

class Superarvuti(Vaenlane):
    def __init__(self):
        super().__init__("Superarvuti", 300, (15, 30))


def arvuta_dmg(dmg):   # Funktsioon mis arvutab, kui palju haiget mängija saab, arvestades tema armorit
    return round(dmg * (1 - min(armor, 80) / 100))     # Max armor on 80 (80% damage reduction)

def random_encounter():
    vaenlane = random.choice([Robot, Küborg, Rüüstaja])()
    print(random.choice([f"\nNurga tagant ilmub {vaenlane.nimi}, kellel on {vaenlane.hp} HP", 
                         f"\nEikusagilt ilmub {vaenlane.nimi}, kellel on {vaenlane.hp} HP", 
                         f"\nJärsku hüppab {vaenlane.nimi} sinu ette, tal on {vaenlane.hp} HP"]))
    lahing(vaenlane)

    
def lahing(vaenlane):
    global elud
    global lahingus
    eelmine_lahing = lahingus
    lahingus = True

    while vaenlane.elus():
            print(f"\nSinu HP: {elud}")
            print(f"{vaenlane.nimi} HP: {vaenlane.hp}\n")
            time.sleep(2)
            tegevus = kysi("Mida soovid teha?\n 1 - Ründa\n 2 - Põgene\n 3 - Kasuta plaastrit\n ")
    
            if tegevus == "1":
                vahemik = RELVAD.get(relv, (5, 10))
                dmg = random.randint(vahemik[0], vahemik[1])
    
                vaenlane.saa_dmg(dmg)
                print(f"Sa ründasid {vaenlane.nimi} ja tegid {dmg} damage.")
                time.sleep(3)
    
                if vaenlane.elus():
                    vaenlase_dmg = vaenlane.tee_dmg()
                    saadud_dmg = arvuta_dmg(vaenlase_dmg)
                    elud -= saadud_dmg
                    print(f"{vaenlane.nimi} ründas sind ja tegi {saadud_dmg} damage. Sul on nüüd {elud} HP.")
                    time.sleep(3)
                    if elud <= 0:
                        print("Sa surid lahingus. Mäng läbi.")
                        exit()
                else:
                    print(f"Seekord vedas, {vaenlane.nimi} on alistatud!")
                    time.sleep(3)
            elif tegevus == "2":
                print("Proovid põgeneda...")
                time.sleep(2)
                if random.random() < 0.5:
                    print("Sa põgenesid edukalt!")
                    time.sleep(3)
                    break
                else:
                    vaenlase_dmg = min(vaenlane.dmg)
                    saadud_dmg = arvuta_dmg(vaenlase_dmg)
                    elud -= saadud_dmg
                    print(f"{vaenlane.nimi} haaras sind põgenemise ajal säärest ja tegi {saadud_dmg} damage. Sul on nüüd {elud} HP.")
                    time.sleep(2)
                    
                    if elud <= 0:
                        print("Sa surid lahingus. Mäng läbi.")
                        exit()
            elif tegevus in ("3", "h"):
                if kasuta_plaastrit():
                    vaenlase_dmg = vaenlane.tee_dmg()
                    saadud_dmg = arvuta_dmg(vaenlase_dmg)
                    elud -= saadud_dmg
                    print(f"{vaenlane.nimi} ründas sind ja tegi {saadud_dmg} damage. Sul on nüüd {elud} HP.")
                    time.sleep(3)
                    if elud <= 0:
                        print("Sa surid lahingus. Mäng läbi.")
                        exit()
            else:
                continue
    lahingus = eelmine_lahing
    return not vaenlane.elus()

def bossfight():
    global elud
    global lahingus
    lahingus = True

    boss = Superarvuti()
    reavahetus()
    input("Astud serveriruumi. Seinte vahel vilgub tuhandeid tulesid ning nende keskel superarvuti. (enter)")

    while boss.elus():
        print(f"\nSinu HP: {elud}")
        print(f"Superarvuti HP: {boss.hp}/{boss.max_hp}\n")
        time.sleep(1)
        tegevus = kysi("Mida soovid teha?\n 1 - Ründa\n 2 - Kasuta plaastrit\n")

        if tegevus == "1":
            vahemik = RELVAD.get(relv, (5, 10))
            dmg = random.randint(vahemik[0], vahemik[1])
            boss.saa_dmg(dmg)
            print(f"Tulistasid superarvutit ja tegid {dmg} damage.")
            time.sleep(2)
        elif tegevus in ("2", "h"):
            if not kasuta_plaastrit():
                continue
        else:
            continue

        if not boss.elus():
            break

        faas2 = boss.hp <= boss.max_hp / 2
        kutsumise_võimalus = 0.4 if faas2 else 0.25

        if random.random() < kutsumise_võimalus:
            print(random.choice([
                "\nSuperarvuti kutsub kohale oma armee!",
                "\nServeriruumi uksed avanevad ja sisse marsivad masinad.",
                "\nSuperarvuti signaali peale ilmub kohale kaitserobot"]))
            time.sleep(2)
            kutsutud = random.choice([Robot, Küborg])()
            print(f"Kohale jõuab {kutsutud.nimi}, kellel on {kutsutud.hp} HP")
            time.sleep(2)
            if lahing(kutsutud):
                print("Kaitsejõudu hävitades põhjustasid süsteemis lühise. Superarvuti saab 20 damage!")
                boss.saa_dmg(20)
                time.sleep(2)
        else:
            boss_dmg = boss.tee_dmg() + (5 if faas2 else 0)
            saadud_dmg = arvuta_dmg(boss_dmg)
            elud -= saadud_dmg
            print(f"Superarvuti saatis sinu poole elektrilöögi ja tegi {saadud_dmg} damage. Sul on nüüd {elud} HP.")
            time.sleep(2)
            if elud <= 0:
                print("Superarvuti sai sinust jagu. Mäng läbi.")
                exit()

    lahingus = False
    reavahetus()
    input("Serveriruumis hakkavad ekraanid vilkuma ning lähevad mustaks. (enter)")
    input("Kõik robotid ülemaailma lülituvad välja. Vangla uksed lähevad lühisesse ja avanevad. Kõik inimesed saavad vabaks. (enter)")
    print("Sa päästsid inimkonna! Palju õnne!")
    exit()

##LISAFUNKTSIOONID##    

def status():
    print(f"\nSinu HP: {elud}\nSinu kuldmündid: {kuldmündid}\nSinu relv: {relv}\nSinu armor: {armor}\n")
    time.sleep(2)

def pickup(asi):
    global bag
    
    kas_võtsid = kysi(f"Leidsid {asi}.\n 1 - Võta {asi} kaasa\n 2 - Ära võta kaasa")
    if kas_võtsid == "1":
        bag.append(asi)
    else:
        return 0

def bagcheck(bag):
    if bag == []:
        print("Sinu seljakotis ei ole midagi!")
    else:
        print("Sinu seljakotis on: ", end="")
        for asi in sorted(set(bag)):
            print(f"{asi} x{bag.count(asi)}", end=" ")
        print("")
    time.sleep(2)

def kasuta_plaastrit():
    global elud

    if "plaaster" not in bag:
        print("Sul pole ühtegi plaastrit seljakotis.")
        return False
    if elud >= 100:
        print("Sul on elud täis.")
        return False

    bag.remove("plaaster")
    elud = min(elud + 20, 100)
    print(f"Kasutasid plaastrit. Sul on nüüd {elud} HP.")
    time.sleep(2)
    return True


def liigu(encounter=0.2, pood=0):
    mis_juhtub = random.random()
    if mis_juhtub < encounter:
        random_encounter()
    elif mis_juhtub < encounter + pood:
        print("\nNäed tänava nurgas kahtlast pika mantliga tüüpi.")
        if kysi("Kas astud ligi?\n [1] - Jah\n [2] - Ei\n") == "1":
            shop()

def kysi_panus():
    while True:
        try:
            panus = int(kysi(f"Kui palju soovid panustada? (Sul on {kuldmündid} kuldmünti)\n(Vajuta Enter, et lõpetada)\n"))
        except ValueError:
            return None
        if panus > kuldmündid:
            print("Sul pole nii palju raha")
        elif panus <= 0:
            print("Panus peab olema suurem kui 0")
        else:
            return panus

def kasiino():
    global kuldmündid

    if kuldmündid <= 0:
        print("Sul pole kuldmünte, et mängida.")
        return
    
    mang = kysi("Mängud:\n 1 - Coinflip\n")
    if mang == "1":
        while kuldmündid > 0:
            panus = kysi_panus()
            if panus is None:
                break
                    
            while True:
                pool = kysi("Kas kull või kiri?\n").strip().lower()        #Küsib poolt, kuni pool on sobiv
                if pool in ["kull", "kiri"]:
                    break
                print("Palun sisesta 'kull' või 'kiri'.")
                
            if random.choice(["kull", "kiri"]) == pool:
                kuldmündid += panus
                voit = [f"Võitsid!, sul on nüüd {kuldmündid} kuldmünti", 
                        f"Vedas, nüüd on sul taskus {kuldmündid} kuldmünti"]
                
                print(f"{random.choice(voit)}")
                time.sleep(2)
            else:
                kuldmündid -= panus
                kaotus = [f"Ei vedanud seekord, sul on järel {kuldmündid} kuldmünti", 
                          f"Kaotasid... sul on nüüd {kuldmündid} kuldmünti"]
                
                print(f"{random.choice(kaotus)}")
                time.sleep(2)
                if kuldmündid == 0:
                    print("Sul said kuldmündid otsa")
                time.sleep(2)



# loot funktsioon toimib erinevalt sõltuvalt, mida lootida
def loot(asukoht):
    global elud
    global kuldmündid
    global relv
    global armor

    if asukoht == "prügikast":
        if random.randint(1, 10) <= 2:
            elud -= random.randint(1, 5)
            if elud <= 0:
                print("Sa said surma. Su keha jäi prügikasti. Mäng läbi.")
                exit()
            said_haiget = [f"Prügikastist leidsid klaasikillu, mis lõikas su kätt. Sul on nüüd {elud} HP", 
                           f"Sa komistasid prügikastist välja ronides. Sul on nüüd {elud} HP", 
                           f"Prügikastis oli kohutav hais, mis kahjustas su kopse. Sul on nüüd {elud} HP"]
            print(said_haiget[random.randint(0, 2)])
            time.sleep(2)
            

        leidmine = random.randint(1, 100)
        if leidmine <= 59:
            kogus = random.randint(1, 10)
            kuldmündid += kogus
            leidsid_kulda = [f"Leidsid prügikastist {kogus} kuldmünti!", 
                             f"Prügikastis oli {kogus} kuldmünti, sul on nüüd {kuldmündid} kuldmünti!"]
            print(leidsid_kulda[random.randint(0, 1)])
            time.sleep(2)
        elif leidmine <= 60:
            kuldmündid += 100
            print(f"Leidsid prügikastist terve kullakangi! Sul on nüüd {kuldmündid} kuldmünti!")
            time.sleep(3)
        elif leidmine <= 70:
            bag.append("plaaster")
            print(f"Leidsid prügikastist plaastri! Sul on nüüd {bag.count('plaaster')} plaastrit.")
            time.sleep(2)
        else:
            midagi = [f"Prügikastist leidsid vana sokkide hunniku, mis lõhnas kohutavalt", 
                      f"Prügikastist leidsid vana telefoni, mis ei tööta", 
                      f"Prügikast oli täiesti tühi, ei leidnud midagi"]
            print(midagi[random.randint(0, 2)])
            time.sleep(2)
        
    elif asukoht == "maja_asula1":
        leiud = ["kuld", "plaaster", "tühi", "vaenlane"]
        kaalud = [20, 10, 55, 10]
        if relv == "rusikad":
            leiud.append("püstol")
            kaalud.append(5)
        leid = random.choices(leiud, weights=kaalud)[0]
        if leid == "kuld":
            kogus = random.randint(10, 20)
            kuldmündid += kogus
            input(f"Leidsid majast {kogus} kuldmünti! Sul on nüüd {kuldmündid} kuldmünti.")
        elif leid == "plaaster":
            bag.append("plaaster")
            input(f"Leidsid majast plaastri! Sul on nüüd {bag.count('plaaster')} plaastrit.")
        elif leid == "püstol":
            relv = "püstol"
            input(f"Leidsid kapi tagant vana püstoli!")
        elif leid == "vaenlane":
            random_encounter()
        else:
            input(random.choice(["Majas ei leidnud sa midagi, mis võiks olla kasulik.",
                                 "Maja oli juba läbi otsitud, ei leidnud midagi.",
                                 "Hoone oli liialt kahjustunud, et midagi kasulikku leida."]))
    elif asukoht == "mõis":
        leiud = ["kuld", "plaaster", "tühi", "lõks"]
        kaalud = [35, 20, 25, 10]
        if relv == "rusikad":
            leiud.append("püstol")
            kaalud.append(25)
        leid = random.choices(leiud, weights=kaalud)[0]
        if leid == "kuld":
            kogus = random.randint(20, 30)
            kuldmündid += kogus
            input(f"Leidsid mõisast {kogus} kuldmünti! Sul on nüüd {kuldmündid} kuldmünti.")
        elif leid == "plaaster":
            bag.append("plaaster")
            input(f"Haarasid vannitoa kapist plaastri! Sul on nüüd {bag.count('plaaster')} plaastrit.")
        elif leid == "lõks":
            elud -= random.randint(5, 15)
            input(f"Trepp murdus su jala all ja kukkusid keldrisse. Sul on nüüd {elud} HP.")
            if elud <= 0:
                print("Sul ei õnnestunud põgeneda keldrist. Mäng läbi.")
                exit()
        elif leid == "püstol":
            relv = "püstol"
            input(f"Leidsid öökapi sahtlist püstoli!")
        else:
            input(random.choice(["Unustasid end mõisa maalinguid imetlema, ei leidnud midagi.",
                                 "Mõisaaed oli nii lummav, et unustasid midagi kasulikku otsida."]))
            
    elif asukoht == "politseijaoskond":
        leiud = ["kuld", "plaaster", "tühi", "vaenlane"]
        kaalud = [40, 25, 10, 25]
        if relv == "rusikad" or relv == "püstol":
            leiud.append("MP5")
            kaalud.append(20)
        leid = random.choices(leiud, weights=kaalud)[0]
        if leid == "kuld":
            kogus = random.randint(20, 40)
            kuldmündid += kogus
            input(f"Leidsid politseijaoskonnast {kogus} kuldmünti! Sul on nüüd {kuldmündid} kuldmünti.")
            input("Vangikongis istub kahtlane pika mantliga tüüp. Ta nagu meenutaks sulle kedagi...")
            if kysi("Kas astud ligi?\n [1] - Jah\n [2] - Ei\n") == "1":    
                shop()
        elif leid == "plaaster":
            bag.append("plaaster")
            input(f"Haarasid esmaabikapist plaastri! Sul on nüüd {bag.count('plaaster')} plaastrit.")
            input("Vangikongis istub kahtlane pika mantliga tüüp. Ta nagu meenutaks sulle kedagi...")
            if kysi("Kas astud ligi?\n [1] - Jah\n [2] - Ei\n") == "1":
                shop()
        elif leid == "MP5":
            relv = "MP5"
            input(f"Leidsid relvistust MP5!")
            input("Vangikongis istub kahtlane pika mantliga tüüp. Ta nagu meenutaks sulle kedagi...")
            if kysi("Kas astud ligi?\n [1] - Jah\n [2] - Ei\n") == "1":
                shop()
        elif leid == "vaenlane":
            random_encounter()
        else:
            input(random.choice(["Sulle meenus, kuidas politsei sulle ükskord tänavatel driftmise eest trahvi tegi ning sa ei maksnud trahvi kunagi ära, niiet jooksed eemale.",
                                 "Märkad läbi akna, et oled tagaotsitavate inimeste nimekirjas, niiet otsustad hetkel varjus püsida.",
                                 "Kuulsid patrulldroone ning hüppasid põõsasse."]))

    elif asukoht == "labor":
        if random.randint(1, 10) == 1:
            print("Asju otsides aktiveerisid ühe lõhkekeha. Sa oled surnud. Mäng läbi")
            exit()
        leidmine = random.randint(1, 100)
        if leidmine <= 50:
            kogus = random.randint(3, 10)
            for el in range(kogus):
                bag.append("plaaster")
            print(f"Leidsid {kogus} plaastreid. Sellest piisab päris pikaks ajaks.")
        elif leidmine <= 70:
            print(f"Leidsid erkoranži värvi ampulli vedelikku. Kas see on mürk või midagi kasulikku?")
            print("\n")
            kas = input("[1] - Joo \n [2] - Ära joo")
            if kas == "1":
                print("\n")
                print(f"Teeb ampulli katki ja jood ära. Tunned end tugevamalt! (+10 elu)")
                elud += 10
            elif kas == "2":
                print("\n")
                print(f"Otsustad riski mitte võtta. Ehk see oli tark tegu")
        elif leidmine <= 90:
            print(f"Leidsid kuulikindla vesti. Selga pannes saad +5 armorit.")
            armor += 5
        

    
def shop():
    global kuldmündid
    global relv
    global armor
    global bag

    print("")
    time.sleep(1)
    print(f"Sul on taskus {kuldmündid} kuldmünti.")
    time.sleep(1)
    
    while True:
        valik = kysi(f"Mida soovid osta? (sul on {kuldmündid} kuldmünti)\n [1] - Püstol - 100 kuldmünti\n [2] - MP5 - 250 kuldmünti\n [3] - Armor - 25 kuldmünti\n  [4] - Plaastrid - 10 kuldmünti\n [5] - Välju poest\n")
        
        if valik == "1":
            if relv == "püstol":
                print("Sul on püstol juba olemas.")
            elif kuldmündid >= 100:
                kuldmündid -= 100
                relv = "püstol"
                print(f"Ostsid püstoli! Sul on järel {kuldmündid} kuldmünti.")
            else:
                print("Sul pole piisavalt raha.")
        elif valik == "2":
            if relv == "MP5":
                print("Sul on MP5 juba olemas.")
            elif kuldmündid >= 250:
                kuldmündid -= 250
                relv = "MP5"
                print(f"Ostsid MP5! Sul on järel {kuldmündid} kuldmünti.")
            else:
                print("Sul pole piisavalt raha.")
        elif valik == "3":
            if kuldmündid >= 25:
                kuldmündid -= 25
                armor = min(armor + 5, 80)
                print(f"Sinu kaitse on tõusnud ( armor = {armor})! Sul on järel {kuldmündid} kuldmünti.")
            else:
                print("Sul pole piisavalt raha.")
        elif valik == "4":
            if kuldmündid >= 10:
                kuldmündid -= 10
                bag.append("plaaster")
                print(f"Ostsid ühe plaastri! Sul on nüüd {len(bag)} plaastrit ning {kuldmündid} kuldmünti.")
            else:
                print("Sul pole piisavalt raha.")
        elif valik == "5":
            print("Väljud poest.")
            break
        else:
            print("Palun vali sobiv valik.")




###MÄNGU LOOP
    
while True:
    if uusmang == "1" or asukoht == "esimene":
        esimene_asula()
        teine_asula()
        kolmas_asula()
        bossfight()
    elif uusmang == "2":
        if asukoht == "teine":
            teine_asula()
            kolmas_asula()
            bossfight()
        elif asukoht == "kolmas":
            kolmas_asula()
            bossfight()
