"""Les textes de la v0.2.0 : ceux du site (src/locales), plus les nouveaux. Écrit v0.2.0/locales/{fr,en}.json."""
import json, pathlib
from chemins import BASE, SORTIE
F = BASE / "locales"; NB = "\u00a0"
FIN, END = "C'est définitif.", "This can't be undone."
UNITES = {"capsule": ("gélule", "capsule"), "tablet": ("comprimé", "tablet"), "scoop": ("dose", "scoop"), "drop": ("goutte", "drop"), "sachet": ("sachet", "sachet")}
RETIRES = ["members.hint", "profile.supplements_zero", "profile.supplements_one", "profile.supplements_other", "profile.nothingYet"]
CHANGES = {
 "auth.tagline": ("Rassure-toi, on ne parle que de repas et de compléments alimentaires.", "Relax, it's only about meals and food supplements."),
 "profile.deleteAccountText": (f"Son profil, ses compléments, ses repas, ses journées et ses images seront effacés. {FIN}", f"The profile, supplements, meals, days and pictures will be erased. {END}"),
 "errors.dose_unit_in_use": (f"L'unité ne peut plus changer{NB}: tes achats ou tes repas sont comptés dedans.", "The unit can't change any more: your purchases or your meals are counted in it."),
 "settings.deleteAccountHint": (f"Ton profil, tes compléments, tes repas, tes journées et tes images seront effacés. {FIN}", f"Your profile, supplements, meals, days and pictures will be erased. {END}"),
}
NOUVEAUX = {
 "common": {"create": ("Créer", "Create"), "duplicate": ("Dupliquer", "Duplicate"), "view": ("Voir", "View")},
 "nav": {"createMeal": ("Créer un repas", "Create a meal"), "createDay": ("Créer une journée", "Create a day")},
 "nutrition": {
  "titleFor": ("Valeurs nutritionnelles pour {{amount}}", "Nutrition for {{amount}}"),
  "energy": ("Calories", "Calories"), "carbs": ("Glucides", "Carbs"), "protein": ("Protéines", "Protein"), "fiber": ("Fibres", "Fibre"), "fat": ("Lipides", "Fat"),
  "kcal": ("{{value}}" + NB + "kcal",) * 2, "grams": ("{{value}}" + NB + "g",) * 2, "atLeast": ("≥" + NB + "{{value}}",) * 2, "unknown": ("–", "–"),
  "source": (f"Valeurs des aliments{NB}: table Ciqual 2025, Anses.", "Food values: Ciqual table 2025, Anses."),
 },
 "time": {"yesterday": ("hier", "yesterday")},
 "per": {**{u: (f"par {a}", f"per {b}") for u, (a, b) in UNITES.items()}, "gram": (f"pour 100{NB}g", f"per 100{NB}g"), "milliliter": (f"pour 100{NB}ml", f"per 100{NB}ml")},
 "home": {
  "title": ("Ma journée", "My day"), "pickDay": ("Choisir une journée", "Pick a day"), "next": ("Prochain", "Next"),
  "createMeal": ("Un repas", "A meal"), "createDay": ("Une journée", "A day"), "createSupplement": ("Un complément", "A supplement"),
  "firstTitle": ("Compose ta première journée", "Put your first day together"),
  "firstText": ("Crée tes repas, puis place-les dans une journée avec leur heure. Tu verras ici quoi manger et quoi prendre.", "Create your meals, then place them in a day with a time. You will see here what to eat and what to take."),
  "total": ("Total de la journée", "Total for the day"), "buyAgain": ("À racheter", "Running out"),
  "latestDays": ("Dernières journées des membres", "Latest days from members"), "latestDaysVisitor": ("Dernières journées", "Latest days"),
  "latestDaysHint": ("Ce que les membres mangent, et les compléments qu'ils prennent avec.", "What members eat, and the supplements they take with it."),
 },
 "members": {"supplements_one": ("{{count}} complément", "{{count}} supplement"), "supplements_other": ("{{count}} compléments", "{{count}} supplements"),
  "meals_one": ("{{count}} repas", "{{count}} meal"), "meals_other": ("{{count}} repas", "{{count}} meals"), "days_one": ("{{count}} journée", "{{count}} day"), "days_other": ("{{count}} journées", "{{count}} days")},
 "profile": {
  "tabs": ("Rubriques du profil", "Sections of the profile"), "tabSupplements": ("Compléments alimentaires", "Supplements"), "tabSupplementsShort": ("Compléments", "Supplements"),
  "tabMeals": ("Repas", "Meals"), "tabDays": ("Journées alimentaires", "Days"), "tabDaysShort": ("Journées", "Days"),
  "noSupplements": ("{{username}} n'a pas encore ajouté de complément.", "{{username}} has not added any supplement yet."),
  "noMeals": ("{{username}} n'a pas encore créé de repas.", "{{username}} has not created any meal yet."), "noDays": ("{{username}} n'a pas encore créé de journée.", "{{username}} has not created any day yet."),
 },
 "supplement": {
  "nutrition": ("Valeurs", "Nutrition"), "meals": ("Repas", "Meals"),
  "nutritionText": ("{{energy}}, {{protein}} de protéines, {{carbs}} de glucides, {{fat}} de lipides {{per}}", "{{energy}}, {{protein}} of protein, {{carbs}} of carbs, {{fat}} of fat {{per}}"),
  "deleteTextInMeals_one": (f"Son image et ses achats seront supprimés aussi, et il sera retiré de {{{{count}}}} repas. {FIN}", f"Its picture and purchases will be deleted too, and it will be removed from {{{{count}}}} meal. {END}"),
  "deleteTextInMeals_other": (f"Son image et ses achats seront supprimés aussi, et il sera retiré de {{{{count}}}} repas. {FIN}", f"Its picture and purchases will be deleted too, and it will be removed from {{{{count}}}} meals. {END}"),
 },
 "form": {
  "unitLockedByMeals": ("L'unité est bloquée, car tes repas sont comptés dedans.", "The unit is locked because your meals are counted in it."),
  "unitLockedByBoth": ("L'unité est bloquée, car tes achats et tes repas sont comptés dedans.", "The unit is locked because your purchases and your meals are counted in it."),
  "addNutrition": ("Ajouter les valeurs nutritionnelles", "Add the nutrition"), "addNutritionHint": (f"Pour une whey ou un gainer{NB}: elles comptent dans tes repas.", "For a whey or a gainer: they count in your meals."),
  "nutritionHint": ("Elles comptent dans le total de tes repas.", "They count in the total of your meals."),
 },
 "meal": {
  "addTitle": ("Créer un repas", "Create a meal"), "editTitle": ("Modifier le repas", "Edit the meal"), "submitAdd": ("Créer le repas", "Create the meal"),
  "title": ("Repas", "Meal"), "nameExample": (f"Ex.{NB}: Poulet, riz et haricots", "E.g. Chicken, rice and beans"), "search": (f"Chercher un aliment{NB}: riz, poulet, banane…", "Search for a food: rice, chicken, banana…"),
  "notes": ("Notes", "Notes"), "notesExample": (f"Ex.{NB}: la recette, ou le jour où tu le prépares", "E.g. the recipe, or the day you prepare it"),
  "foods": ("Aliments", "Foods"), "supplements": ("Compléments", "Supplements"), "mine": ("Perso", "Mine"),
  "noFood": (f"Aucun aliment pour «{NB}{{{{query}}}}{NB}».", "No food for “{{query}}”."), "createNamed": (f"Créer «{NB}{{{{query}}}}{NB}»", "Create “{{query}}”"),
  "searchSource": (f"Calories pour 100{NB}g. Table Ciqual 2025, Anses.", f"Calories for 100{NB}g. Ciqual table 2025, Anses."),
  "energyFor": ("{{energy}} pour {{amount}}", "{{energy}} for {{amount}}"), "supplementGives": ("{{energy}}, {{protein}} de protéines", "{{energy}}, {{protein}} of protein"),
  "amountOf": ("Quantité de {{name}}", "Amount of {{name}}"), "removeItem": ("Retirer {{name}}", "Remove {{name}}"),
  "foodWeight": ("{{amount}} d'aliments", "{{amount}} of food"), "onlySupplements": ("Seulement des compléments", "Supplements only"), "empty": ("Plus rien dedans", "Nothing left in it"),
  "added": ("Repas créé", "Meal created"), "deleted": ("Repas supprimé", "Meal deleted"), "copyName": ("{{name}} (copie)", "{{name}} (copy)"),
  "deleteUsed_one": (f"Ce repas est dans {{{{count}}}} journée{NB}: {{{{days}}}}. Il en sera retiré. {FIN}", f"This meal is in {{{{count}}}} day: {{{{days}}}}. It will be removed from it. {END}"),
  "deleteUsed_other": (f"Ce repas est dans {{{{count}}}} journées{NB}: {{{{days}}}}. Il en sera retiré. {FIN}", f"This meal is in {{{{count}}}} days: {{{{days}}}}. It will be removed from them. {END}"),
  "deleteUnused": (f"Ce repas n'est dans aucune journée. {FIN}", f"This meal is not in any day. {END}"),
 },
 "food": {
  "addTitle": ("Créer un aliment", "Create a food"), "editTitle": ("Modifier l'aliment", "Edit the food"),
  "hint": ("Recopie l'étiquette. Toi seul le retrouves dans la recherche.", "Copy the label. Only you can find it in the search."),
  "title": ("Aliment", "Food"), "nameExample": (f"Ex.{NB}: Skyr nature", "E.g. Plain skyr"), "nutritionFor": ("Valeurs nutritionnelles pour", "Nutrition for"), "values": ("Valeurs pour", "Values for"),
  "fiberHint": ("Laisse les fibres vides si l'étiquette n'en parle pas.", "Leave the fibre empty when the label does not give it."),
  "backToMeal": ("Retour au repas", "Back to the meal"), "addToMeal": ("Ajouter au repas", "Add to the meal"),
  "listTitle": ("Mes aliments", "My foods"), "listHint": ("Ceux que tu as créés. Si tu corriges une valeur, tes repas suivent.", "The ones you created. When you correct a value, your meals follow."),
  "listFor": (f"Pour 100{NB}g ou 100{NB}ml", f"For 100{NB}g or 100{NB}ml"), "listEmpty": ("Aucun pour l'instant. Crée un aliment quand la recherche ne le trouve pas.", "None yet. Create a food when the search does not find it."),
  "editNamed": ("Modifier {{name}}", "Edit {{name}}"), "deleteNamed": ("Supprimer {{name}}", "Delete {{name}}"),
  "deleteUsed_one": (f"Cet aliment est dans {{{{count}}}} repas{NB}: {{{{meals}}}}. Il en sera retiré, et le total changera. {FIN}", f"This food is in {{{{count}}}} meal: {{{{meals}}}}. It will be removed, and the total will change. {END}"),
  "deleteUsed_other": (f"Cet aliment est dans {{{{count}}}} repas{NB}: {{{{meals}}}}. Il en sera retiré, et le total changera. {FIN}", f"This food is in {{{{count}}}} meals: {{{{meals}}}}. It will be removed, and the total will change. {END}"),
  "deleteUnused": (f"Aucun repas ne l'utilise. {FIN}", f"No meal uses it. {END}"),
 },
 "day": {
  "addTitle": ("Créer une journée", "Create a day"), "editTitle": ("Modifier la journée", "Edit the day"), "submitAdd": ("Créer la journée", "Create the day"),
  "title": ("Journée", "Day"), "nameExample": (f"Ex.{NB}: Journée ON", "E.g. Training day"), "notes": ("Notes", "Notes"), "notesExample": (f"Ex.{NB}: les jours où tu la suis", "E.g. the days when you follow it"),
  "time": ("Heure", "Time"), "meal": ("Repas", "Meal"), "meals": ("Repas", "Meals"), "addMeal": ("Ajouter un repas", "Add a meal"),
  "timeOf": ("Heure de {{name}}", "Time of {{name}}"), "mealAt": ("Repas de {{time}}", "Meal at {{time}}"),
  "summary_zero": ("Aucun repas", "No meals"), "summary_one": ("{{count}} repas, à {{from}}", "{{count}} meal, at {{from}}"), "summary_other": ("{{count}} repas, de {{from}} à {{to}}", "{{count}} meals, {{from}} to {{to}}"),
  "more_one": ("et {{count}} autre", "and {{count}} more"), "more_other": ("et {{count}} autres", "and {{count}} more"),
  "needsMealTitle": ("Crée d'abord un repas", "Create a meal first"), "needsMealText": ("Une journée réunit tes repas, chacun avec son heure.", "A day brings your meals together, each with its time."),
  "added": ("Journée créée", "Day created"), "deleted": ("Journée supprimée", "Day deleted"), "deleteText": (f"Tes repas restent dans l'onglet Repas. {FIN}", f"Your meals stay in the Meals tab. {END}"),
  "deleteTextAdmin": (f"Ses repas restent sur le profil. {FIN}", f"Its meals stay on the profile. {END}"),
  "reorder": ("Ranger", "Reorder"), "reorderTitle": ("Ranger mes journées", "Reorder my days"), "reorderHint": ("La première s'ouvre à l'accueil.", "The first one opens on the home page."),
  "moveUp": ("Monter {{name}}", "Move {{name}} up"), "moveDown": ("Descendre {{name}}", "Move {{name}} down"), "reordered": ("Ordre enregistré", "Order saved"),
 },
 "errors": {
  "nutrition_incomplete": ("Il faut les calories, les glucides, les protéines et les lipides.", "Calories, carbs, protein and fat are needed."),
  "nutrition_all_or_none": ("Remplis les calories, les glucides, les protéines et les lipides, ou vide tout.", "Fill in calories, carbs, protein and fat, or empty them all."),
  "energy_too_high": (f"Au plus 900{NB}kcal pour {{{{amount}}}}. Tu as peut-être recopié les kJ.", f"At most 900{NB}kcal for {{{{amount}}}}. You may have copied the kJ."),
  "nutrient_out_of_range": (f"Entre 0 et 100{NB}g pour {{{{amount}}}}.", f"From 0 to 100{NB}g for {{{{amount}}}}."),
  "empty_meal": ("Ajoute au moins un aliment ou un complément.", "Add at least one food or supplement."), "empty_day": ("Ajoute au moins un repas.", "Add at least one meal."),
  "repeated_meal": ("Le même repas est deux fois à la même heure.", "The same meal is there twice at the same time."),
  "invalid_amount": (f"Vérifie les quantités{NB}: plus de 0, avec 3 décimales au plus.", "Check the amounts: more than 0, with 3 decimals at most."),
  "time_missing": ("Il faut une heure à chaque repas.", "Every meal needs a time."),
  "invalid_nutrition": ("Vérifie les valeurs nutritionnelles.", "Check the nutrition."),
  "food_unit_in_use": (f"L'unité ne peut plus changer{NB}: tes repas sont comptés dedans.", "The unit can't change any more: your meals are counted in it."),
 },
}


def fabriquer():
    D = SORTIE / "locales"; D.mkdir(parents=True, exist_ok=True); out = {}
    for i, l in enumerate(("fr", "en")):
        t = json.loads((F / f"{l}.json").read_text())
        for c in RETIRES: n, k = c.split("."); del t[n][k]
        for c, v in CHANGES.items(): n, k = c.split("."); assert k in t[n], c; t[n][k] = v[i]
        for n, c in NOUVEAUX.items():
            for k, v in c.items(): assert k not in t.setdefault(n, {}), (n, k); t[n][k] = v[i]
        (D / f"{l}.json").write_text(json.dumps(t, ensure_ascii=False, indent=2) + "\n"); out[l] = t
    return out


if __name__ == "__main__":
    t = fabriquer(); print({l: sum(len(c) for c in x.values()) for l, x in t.items()}, "textes, dont", sum(len(c) for c in NOUVEAUX.values()), "nouveaux")
