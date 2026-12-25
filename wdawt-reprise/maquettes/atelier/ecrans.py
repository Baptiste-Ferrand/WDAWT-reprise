"""Tous les plans de travail du canevas : ce qu'ils montrent, leur taille et leur place."""

T, F = "{{ true }}", "{{ false }}"
SOMBRE = {"theme": "dark"}
TEL = {"w": 390, "h": 844, "fixe": True}


def e(fichier, titre, w=1440, h=900, de=None, props=None, **plus):
    d = {"fichier": fichier, "titre": titre, "w": w, "h": h, **plus}
    if de:
        d |= {"de": de, "props": props or {}}
    return d


def moi(fichier, titre, vue, ouvert=None, h=900, **plus):
    """Un écran de mon profil. Avec une fenêtre ouverte, la page s'arrête en bas de l'écran."""
    props = {"mine": T, "view": vue, **({"open": ouvert, "shell": T} if ouvert else {}), **plus.pop("props", {})}
    return e(fichier, titre, h=h, de="Profile", props=props, clic=True, **plus)


def tel(fichier, titre, de="Profile", h=844, **props):
    return e(fichier, titre, de=de, props=props, w=390, h=h, fixe=True)


# Une liste par rangée : (titre de la rangée, plans de travail).
PAGES = {
    "full-diet": ("Full Diet v0.2.0", [
        ("Prototype à parcourir", [e("Main", "Prototype", clic=True)]),
        ("Accueil", [
            e("Home", "Accueil", h=1840, clic=True),
            e("Home-dark", "Accueil, sombre", h=1840, de="Home", props=SOMBRE, clic=True),
            e("Guest", "Accueil d'un visiteur", h=1090, de="Home", props={"guest": T}, clic=True),
            e("Home-first", "Accueil avant la première journée", h=1450, de="Home", props={"first": T}, clic=True),
            e("Home-later", "Plus tard, avec Entraînement et Santé", h=1910, de="Home", props={"later": T}, clic=True),
        ]),
        ("Mon profil", [
            moi("Mine-meals", "Mon profil, onglet Repas", "meals", h=1120),
            moi("Mine-days", "Mon profil, onglet Journées", "days", h=1200),
            e("Mine", "Mon profil, onglet Compléments", h=1030, de="Profile", props={"mine": T}, clic=True),
            moi("Mine-days-dark", "Mon profil, onglet Journées, sombre", "days", h=1200, props=SOMBRE),
        ]),
        ("Profil public", [
            e("Profile-days", "Profil de Théo, onglet Journées", h=900, de="Profile", props={"view": "days"}, clic=True),
            e("Profile-meals", "Profil de Théo, onglet Repas", h=1090, de="Profile", props={"view": "meals"}, clic=True),
            e("Profile", "Profil de Théo, onglet Compléments", h=1000, clic=True),
            e("Profile-dark", "Profil de Théo, onglet Repas, sombre", h=1090, de="Profile", props={"view": "meals", **SOMBRE}, clic=True),
        ]),
        ("Repas", [
            e("Meal", "Repas de Théo, en lecture", de="Profile", props={"view": "meals", "open": "meal:avoineTheo", "shell": T}, clic=True),
            moi("Meal-mine-dark", "Mon repas, avec ses actions, sombre", "meals", "meal:poulet", props=SOMBRE),
            moi("Meal-edit", "Créer ou modifier un repas", "meals", "edit-meal:poulet", h=1040),
            moi("Meal-search", "Chercher un aliment", "meals", "add-meal", props={"query": "poulet filet"}),
            e("FoodForm", "Créer un aliment introuvable", h=760, clic=True),
            moi("Foods", "Mes aliments", "meals", "foods"),
        ]),
        ("Journées", [
            e("Day", "Journée de Théo, en lecture", h=1180, de="Profile", props={"view": "days", "open": "day:muscu", "shell": T}, clic=True),
            moi("Day-mine-dark", "Ma journée, avec ses actions, sombre", "days", "day:on", h=1180, props=SOMBRE),
            moi("Day-edit", "Créer ou modifier une journée", "days", "edit-day:on", h=1040),
            moi("Day-sort", "Ranger mes journées", "days", "sort"),
        ]),
        ("Suppressions, onglets vides, valeurs d'un complément, anglais", [
            moi("Meal-delete", "Supprimer un repas utilisé", "meals", "delete-meal:poulet"),
            e("Empty-meals", "Aucun repas", h=700, de="Profile", props={"mine": T, "blank": T, "view": "meals"}),
            e("Empty-days", "Aucune journée, aucun repas", h=760, de="Profile", props={"mine": T, "blank": T, "view": "days"}),
            moi("Whey", "Fiche d'un complément qui compte dans les repas", "supplements", "whey"),
            moi("Whey-edit", "Valeurs nutritionnelles d'un complément", "supplements", "edit:whey", h=1200),
            moi("English", "Mes journées en anglais", "days", h=1200, props={"lang": "en"}),
        ]),
    ]),
    "full-diet-mobile": ("Full Diet mobile", [
        ("Accueil et profils", [
            tel("m-Home", "Accueil", de="Home", h=3340),
            tel("m-Home-dark", "Accueil, sombre", de="Home", shell=T, theme="dark"),
            tel("m-Mine-meals", "Mon profil, onglet Repas", h=2170, mine=T, view="meals"),
            tel("m-Mine-days-dark", "Mon profil, onglet Journées, sombre", h=1770, mine=T, view="days", theme="dark"),
            tel("m-Profile-days", "Profil de Théo, onglet Journées", h=1150, view="days"),
            tel("m-Tabs", "Plus tard : la barre d'onglets défile", view="supplements", shell=T, later=T),
        ]),
        ("Repas et journées", [
            tel("m-Meal", "Repas de Théo", view="meals", open="meal:avoineTheo", shell=T),
            tel("m-Meal-edit", "Modifier un repas", h=1230, mine=T, view="meals", open="edit-meal:poulet", shell=T),
            tel("m-Meal-search-dark", "Chercher un aliment, sombre", mine=T, view="meals", open="add-meal", query="poulet filet", shell=T, theme="dark"),
            tel("m-Food", "Créer un aliment", de="FoodForm"),
            tel("m-Day-dark", "Ma journée, sombre", mine=T, view="days", open="day:on", shell=T, theme="dark"),
            tel("m-Day-edit", "Modifier une journée", h=1240, mine=T, view="days", open="edit-day:on", shell=T),
        ]),
    ]),
    "ecrans": ("Écrans de la v0.1", [
        ("Connexion et inscription", [
            e("Auth", "Connexion", clic=True),
            e("Login-dark", "Connexion, sombre", de="Auth", props=SOMBRE),
            e("Register", "Inscription avec erreurs", de="Auth", props={"mode": "register", "errors": T}),
            e("Register-dark", "Inscription, sombre", de="Auth", props={"mode": "register", **SOMBRE}),
        ]),
        ("Compléments", [
            e("Mine-dark", "Mon profil, sombre", h=1030, de="Profile", props={"mine": T, **SOMBRE}, clic=True),
            e("Details", "Fiche vue par tout le monde", de="Profile", props={"open": "wheyTheo", "shell": T}, clic=True),
            e("Details-dark", "Fiche, sombre", de="Profile", props={"open": "wheyTheo", "shell": T, **SOMBRE}, clic=True),
            e("Stock", "Stock et achats", de="Profile", props={"mine": T, "open": "magnesium", "tab": "stock", "shell": T}, clic=True),
            e("Stock-dark", "Stock presque fini, sombre", de="Profile", props={"mine": T, "open": "d3", "tab": "stock", "shell": T, **SOMBRE}, clic=True),
            e("Add", "Ajouter un complément", h=1080, de="Profile", props={"mine": T, "open": "add", "shell": T}, clic=True),
            e("Edit-dark", "Modifier un complément, sombre", h=1140, de="Profile", props={"mine": T, "open": "edit:magnesium", "shell": T, **SOMBRE}, clic=True),
        ]),
        ("Menu, notifications et réglages", [
            e("Menu", "Menu du profil", de="Home", props={"open": "menu", "shell": T}, clic=True),
            e("Notifications-dark", "Notifications, sombre", de="Home", props={"open": "notifications", "shell": T, **SOMBRE}, clic=True),
            e("Settings", "Modifier mon profil", h=1850, clic=True),
            e("Settings-dark", "Modifier mon profil, sombre", h=1850, de="Settings", props=SOMBRE, clic=True),
        ]),
    ]),
    "mobile": ("Mobile de la v0.1", [
        ("Découvrir", [
            tel("m-Login", "Connexion", de="Auth"),
            tel("m-Menu", "Menu du profil", de="Home", shell=T, open="menu"),
            tel("m-Notifications", "Notifications", de="Home", shell=T, open="notifications"),
            tel("m-Profile", "Profil public", shell=T),
            tel("m-Details-dark", "Fiche, sombre", shell=T, open="wheyTheo", theme="dark"),
        ]),
        ("Gérer", [
            tel("m-Mine", "Mon profil", h=1840, mine=T),
            tel("m-Mine-dark", "Mon profil, sombre", h=1840, mine=T, theme="dark"),
            tel("m-Stock", "Stock et achats", mine=T, shell=T, open="d3", tab="stock"),
            tel("m-Add-dark", "Ajouter, sombre", mine=T, shell=T, open="add", theme="dark"),
            tel("m-Settings", "Modifier mon profil", de="Settings", h=2264),
        ]),
    ]),
    "etats": ("États et composants", [
        ("Cas particuliers", [
            e("Empty", "Nouveau compte, rien d'ajouté", de="Profile", props={"mine": T, "blank": T, "nav": "notifications", "shell": T}),
            e("Delete", "Confirmer une suppression", de="Profile", props={"mine": T, "open": "delete:whey", "shell": T}),
            e("Admin", "Profil public vu par un admin", de="Profile", props={"admin": T, "shell": T}),
        ]),
        ("Composants à reprendre", [
            e("Navbar", "Barre de navigation", h=660, clic=True),
            e("SupplementDialog", "Fiche d'un complément", h=860, clic=True),
            e("SupplementForm", "Formulaire d'un complément", h=1100, clic=True),
            e("MealDialog", "Fiche d'un repas", h=860, clic=True),
            e("MealForm", "Formulaire d'un repas", h=1040, clic=True),
        ]),
        ("", [
            e("FoodsDialog", "Liste de mes aliments", h=760, clic=True),
            e("DayDialog", "Fiche d'une journée", h=1180, clic=True),
            e("DayForm", "Formulaire d'une journée", h=1040, clic=True),
            e("SortDialog", "Ordre des journées", h=720, clic=True),
        ]),
    ]),
}
# Le choix est fait : les trois directions restent en images, telles qu'elles étaient.
BLOBS = {"A-light": "d6993c5f054e2ff390a2805cae44d450", "A-dark": "2303eb045d8a96a98913031a4a86471d", "B-light": "265446e82b43fbe0e8932e2a6cdc2f96", "B-dark": "bf51c8f2b52e25b53eea7b23d93000f5", "C-light": "660c7542ca887028177f3f47dfce55ec", "C-dark": "c9480fc7a34d70ec4892ad55d365fa8f"}
DIRECTIONS = [("A : indigo, grandes photos", 1400), ("B : neutre, cartes compactes", 960), ("C : émeraude, jours restants en grand", 1080)]
PAGES["directions"] = ("Directions d'origine", [(titre, [e(f"{titre[0]}-{s}", f"{titre[0]}, {'clair' if s == 'light' else 'sombre'}", h=h, image=BLOBS[f"{titre[0]}-{s}"]) for s in ("light", "dark")]) for titre, h in DIRECTIONS])
ECRANS = [x for _, rangees in PAGES.values() for _, plans in rangees for x in plans]
