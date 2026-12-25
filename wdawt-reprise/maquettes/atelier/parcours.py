"""Parcourt le prototype comme un visiteur : python3 parcours.py [--vrai]. Doit finir sur « ratés : 0 »."""
import sys
from playwright.sync_api import sync_playwright
import build
from outils import moteur, navigateur, pret, servir

vrai = "--vrai" in sys.argv; build.main(); adresse = f"{servir()}/{moteur(vrai)}/Main.dc.html"; rate = 0
with sync_playwright() as pw:
    nav=navigateur(pw); pg=nav.new_page(viewport={"width":1440,"height":900}); pg.set_default_timeout(4000); err=[]
    pg.on("pageerror",lambda e:err.append(str(e)[:300]))
    _c=pg.click
    def clic(*x,**k): _c(*x,**k); pg.wait_for_timeout(120)
    pg.click=clic
    pg.goto(adresse); pret(pg,vrai)
    t=lambda: pg.inner_text("body").replace("\u00a0"," ").replace("\u202f"," ")
    def vu(etape,*mots,sans=()):
        global rate
        for _ in range(12):
            x=t(); manque=[m for m in mots if m not in x]+["EN TROP "+m for m in sans if m in x]
            if not manque: break
            pg.wait_for_timeout(100)
        rate+=bool(manque); print(("ok   " if not manque else "RATÉ ")+etape, manque or "")
    vu("accueil","Ma journée","2 067 kcal","Prochain","À racheter","Dernières journées des membres","Membres")
    pg.click("text=Journée OFF >> nth=0"); vu("autre journée","1 795 kcal","Œufs, pain complet et avocat"); pg.click("text=Journée ON >> nth=0")
    pg.click(".slot >> nth=1"); vu("accueil → repas","Je cuis le riz","66,4 g","46,7 g","Valeurs des aliments : table Ciqual 2025, Anses.","Dupliquer")
    pg.click("text=Dupliquer"); vu("dupliquer","Créer un repas"); print("   nom :",pg.input_value("#m-name")); pg.fill("#m-name","Poulet léger")
    pg.fill(".line input >> nth=0","100"); vu("total en direct","474 kcal"); pg.click(".line .icon-btn >> nth=2"); vu("aliment retiré","371 kcal")
    pg.fill("#m-food","haricots"); vu("pluriel trouvé","Haricot vert, cuit","Haricot rouge")
    pg.fill("#m-food","oeuf"); vu("début des mots","Œuf dur","Œuf cru",sans=("Bœuf, steak",)); pg.click(".result >> nth=0"); vu("aliment ajouté","134 kcal")
    pg.fill("#m-food","skyr"); vu("mes aliments d'abord","Skyr nature","Perso")
    pg.fill("#m-food","kéfir"); vu("rien trouvé","Aucun aliment pour « kéfir ».","Créer « kéfir »"); pg.click("text=Créer « kéfir »")
    vu("créer un aliment","Recopie l'étiquette"); print("   nom repris :",pg.input_value("#a-name"))
    pg.click("text=Ajouter au repas"); vu("valeurs obligatoires","Il faut les calories")
    pg.fill("#a-kcal","1540"); vu("kJ repérés","Tu as peut-être recopié les kJ"); pg.fill("#a-kcal","51"); pg.fill("#a-carb","4,5"); pg.fill("#a-prot","3,3"); pg.fill("#a-fat","2"); pg.click("text=100 ml"); pg.click("text=Ajouter au repas")
    vu("aliment en ml dans le repas","Kéfir","51 kcal pour 100 ml","≥ ")
    pg.click("text=Ajouter un complément"); vu("choix du complément","Zinc","Whey native vanille"); pg.click(".result.take >> text=Whey native vanille"); vu("whey comptée","113 kcal, 24 g de protéines")
    pg.click("text=Créer le repas"); vu("repas créé","Repas créé","Poulet léger","Repas 8"); pg.click(".toast-btn"); vu("voir","Poulet léger","1 dose","24 g"); pg.click(".dialog-close")
    pg.click(".profile-tabs >> text=Mes aliments"); vu("mes aliments","Kéfir","Sauce tomate maison"); pg.click("[aria-label='Supprimer Skyr nature']"); vu("aliment utilisé","Cet aliment est dans 1 repas : Skyr, amandes et whey"); pg.click(".dialog-foot >> text=Annuler >> nth=-1"); pg.click(".dialog-close")
    pg.click("[role=tab] >> nth=2"); vu("onglet journées","Dimanche en famille","1 749 kcal"); pg.click(".supp-add"); pg.click("text=Créer la journée"); vu("journée vide refusée","Il faut un nom.","Ajoute au moins un repas.")
    pg.fill("#d-name","Essai"); pg.click("text=Ajouter un repas"); pg.click("text=Ajouter un repas"); vu("heures proposées","1 062 kcal"); print("   heures :",[pg.input_value(f"input[type=time] >> nth={k}") for k in (0,1)])
    pg.select_option("select >> nth=1","porridge"); pg.fill("input[type=time] >> nth=1","08:00"); vu("deux fois à la même heure","deux fois à la même heure"); pg.fill("input[type=time] >> nth=1","16:30"); vu("même repas deux fois","867 kcal"); pg.click("text=Créer la journée"); vu("journée créée","Journée créée","Essai","2 repas, de 08:00 à 16:30","Journées alimentaires 4")
    pg.click("text=Ranger"); pg.click("[aria-label='Monter Essai']"); pg.click("[aria-label='Monter Essai']"); pg.click("[aria-label='Monter Essai']"); pg.click(".dialog >> text=Enregistrer"); vu("rangé","Ordre enregistré"); print("   première :",pg.inner_text(".eat-name >> nth=0"))
    pg.click(".wordmark"); vu("accueil suit l'ordre","867 kcal","Essai"); pg.click(".pick-day >> text=Journée ON"); pg.click(".pick-day >> text=Modifier"); vu("modifier depuis l'accueil","Modifier la journée"); pg.click(".dialog-foot >> text=Annuler")
    pg.click("[role=tab] >> nth=1"); pg.click(".eat >> nth=0"); pg.click("text=Supprimer"); vu("repas utilisé","est dans 2 journées : Essai et Journée ON"); pg.click(".btn-destroy"); vu("supprimé","Repas supprimé","Repas 7",sans=("Porridge",))
    pg.click("[role=tab] >> nth=2"); vu("journées à jour","1 634 kcal","4 repas, de 12:00 à 22:30"); pg.click(".eat >> text=Journée ON"); pg.click("text=Poulet, riz et haricots verts >> nth=-1"); vu("journée → repas","Je cuis le riz"); pg.click(".dialog-close")
    pg.click("[role=tab] >> nth=0"); pg.click("text=Créatine monohydrate"); vu("complément : ses repas","Poulet, riz et haricots verts, Poulet léger"); pg.click("text=Supprimer"); vu("complément utilisé","il sera retiré de 2 repas"); pg.click(".btn-destroy"); pg.click("[role=tab] >> nth=1"); vu("retiré des repas","Oméga-3",sans=("Créatine",))
    pg.click("[role=tab] >> nth=0"); pg.click(".supp >> text=Zinc"); pg.click("text=Modifier >> nth=-1"); print("   unité bloquée :",pg.is_disabled("#f-unit")); pg.click("text=Ajouter les valeurs nutritionnelles"); pg.fill("#f-kcal","5"); pg.click(".dialog-foot .btn-primary"); vu("valeurs incomplètes","ou vide tout"); pg.click(".dialog-close")
    pg.click(".wordmark"); pg.click("text=Jour de muscu"); vu("journée de Théo","Cinq jours sur sept","Probiotiques, 1 gélule","2 288 kcal",sans=("Dupliquer","Supprimer")); pg.click(".dialog-close"); vu("profil de Théo, onglet journées","Jour de repos",sans=("Créer une journée","Ranger"))
    pg.click("[role=tab] >> nth=1"); vu("repas de Théo","Bœuf, quinoa et avocat",sans=("Créer un repas","Mes aliments")); pg.click(".wordmark"); pg.click(".member >> text=Alice"); pg.click("[role=tab] >> nth=1"); vu("membre sans repas","Alice n'a pas encore créé de repas.")
    pg.click(".wordmark"); pg.click("text=Créer >> nth=0"); vu("menu créer","Un repas","Une journée","Un complément"); pg.click("[role=menuitem] >> text=Un repas"); pg.click("text=Créer le repas"); vu("repas vide refusé","Ajoute au moins un aliment ou un complément."); pg.click(".dialog-close")
    pg.click("[aria-haspopup=menu] >> nth=0"); pg.click("text=Créer une journée >> nth=0"); vu("menu du profil → journée","Créer la journée"); pg.click(".dialog-close"); pg.click("[aria-haspopup=menu] >> nth=0"); pg.click(".menu .segmented button >> nth=1"); vu("anglais","Create a day","Reorder"); 
    pg.click(".scrim >> nth=0") if pg.query_selector(".scrim") else None
    pg.click(".wordmark"); vu("accueil anglais","My day","Total for the day","Running out","Carbs"); pg.click("[aria-label='Switch to dark mode']"); print("   sombre :",pg.eval_on_selector(".app","e=>e.className"))
    print("erreurs :",err,"| ratés :",rate); nav.close()
