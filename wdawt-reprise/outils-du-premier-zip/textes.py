"""Les textes du site dans les deux langues, au format d'i18next. NB = espace insécable."""
import json, pathlib
NB = "\u00a0"
T = {
 "common": {
  "close": ("Fermer", "Close"), "cancel": ("Annuler", "Cancel"), "save": ("Enregistrer", "Save"), "delete": ("Supprimer", "Delete"),
  "edit": ("Modifier", "Edit"), "change": ("Changer", "Change"), "remove": ("Retirer", "Remove"), "undo": ("Annuler", "Undo"),
  "optional": ("(facultatif)", "(optional)"), "showMore": ("Voir plus", "Show more"), "retry": ("Réessayer", "Try again"),
  "saved": ("Modifications enregistrées", "Changes saved"), "loading": ("Chargement", "Loading"),
 },
 "nav": {
  "home": ("Accueil", "Home"), "openMenu": ("Ouvrir le menu du profil", "Open the profile menu"),
  "viewProfile": ("Voir mon profil", "View my profile"), "editProfile": ("Modifier mon profil", "Edit my profile"),
  "addSupplement": ("Ajouter un complément", "Add a supplement"), "language": ("Langue", "Language"),
  "logOut": ("Se déconnecter", "Log out"), "logIn": ("Se connecter", "Log in"), "signUp": ("Créer un compte", "Sign up"),
  "toDark": ("Passer en mode sombre", "Switch to dark mode"), "toLight": ("Passer en mode clair", "Switch to light mode"),
  "changeLanguage": ("Changer de langue", "Change language"),
 },
 "notifications": {
  "title": ("Notifications", "Notifications"),
  "bell_one": ("Notifications, {{count}} non lue", "Notifications, {{count}} unread"), "bell_other": ("Notifications, {{count}} non lues", "Notifications, {{count}} unread"),
  "markAllRead": ("Tout marquer comme lu", "Mark all as read"), "markRead": ("Marquer comme lue", "Mark as read"),
  "buyAgain": ("Racheter", "Buy again"),
  "reminderTitle": ("{{name}}"+NB+": pense à en racheter", "{{name}}: time to buy more"),
  "reminderText": ("Regarde ce qu'il te reste et la date de rupture.", "See what you have left and when it runs out."),
  "emptyTitle": ("Rien pour l'instant", "Nothing yet"),
  "emptyRemindersOff": ("Active les rappels"+NB+": on te préviendra une semaine avant la fin d'un complément.", "Turn on reminders and we'll tell you a week before a supplement runs out."),
  "emptyRemindersOn": ("On te préviendra une semaine avant la fin d'un complément.", "We'll tell you a week before a supplement runs out."),
  "turnOnReminders": ("Activer les rappels", "Turn on reminders"),
 },
 "time": {
  "today": ("aujourd'hui", "today"), "daysAgo_one": ("il y a {{count}} j", "{{count}} day ago"), "daysAgo_other": ("il y a {{count}} j", "{{count}} days ago"),
 },
 "members": {
  "title": ("Membres", "Members"), "hint": ("Clique sur un membre pour voir ses compléments.", "Pick a member to see their supplements."), "you": ("Toi", "You"),
 },
 "profile": {
  "supplements_zero": ("Aucun complément", "No supplements yet"), "supplements_one": ("{{count}} complément", "{{count}} supplement"), "supplements_other": ("{{count}} compléments", "{{count}} supplements"),
  "nothingYet": ("{{username}} n'a encore rien ajouté.", "{{username}} hasn't added anything yet."),
  "notFoundTitle": ("Profil introuvable", "Profile not found"), "notFoundText": ("Ce compte n'existe pas, ou il a été supprimé.", "This account doesn't exist, or it has been deleted."),
  "deleteAccount": ("Supprimer ce compte", "Delete this account"),
  "deleteAccountTitle": ("Supprimer le compte de {{username}}"+NB+"?", "Delete {{username}}'s account?"),
  "deleteAccountText": ("Son profil, ses compléments et ses images seront effacés. C'est définitif.", "The profile, supplements and pictures will be erased. This can't be undone."),
  "accountDeleted": ("Compte supprimé", "Account deleted"),
 },
 "dose": {
  "capsule_one": ("{{value}}"+NB+"gélule", "{{value}}"+NB+"capsule"), "capsule_other": ("{{value}}"+NB+"gélules", "{{value}}"+NB+"capsules"),
  "tablet_one": ("{{value}}"+NB+"comprimé", "{{value}}"+NB+"tablet"), "tablet_other": ("{{value}}"+NB+"comprimés", "{{value}}"+NB+"tablets"),
  "gram_one": ("{{value}}"+NB+"g", "{{value}}"+NB+"g"), "gram_other": ("{{value}}"+NB+"g", "{{value}}"+NB+"g"),
  "milliliter_one": ("{{value}}"+NB+"ml", "{{value}}"+NB+"ml"), "milliliter_other": ("{{value}}"+NB+"ml", "{{value}}"+NB+"ml"),
  "scoop_one": ("{{value}}"+NB+"dose", "{{value}}"+NB+"scoop"), "scoop_other": ("{{value}}"+NB+"doses", "{{value}}"+NB+"scoops"),
  "drop_one": ("{{value}}"+NB+"goutte", "{{value}}"+NB+"drop"), "drop_other": ("{{value}}"+NB+"gouttes", "{{value}}"+NB+"drops"),
  "sachet_one": ("{{value}}"+NB+"sachet", "{{value}}"+NB+"sachet"), "sachet_other": ("{{value}}"+NB+"sachets", "{{value}}"+NB+"sachets"),
  "timesADay_one": ("{{count}} fois par jour", "once a day"), "timesADay_two": ("{{count}} fois par jour", "twice a day"), "timesADay_other": ("{{count}} fois par jour", "{{count}} times a day"),
  "daysAWeek_one": ("{{count}} jour par semaine", "{{count}} day a week"), "daysAWeek_other": ("{{count}} jours par semaine", "{{count}} days a week"),
  "daysAWeekShort_one": ("{{count}}"+NB+"j/7", "{{count}} day a week"), "daysAWeekShort_other": ("{{count}}"+NB+"j/7", "{{count}} days a week"),
  "everyDay": ("tous les jours", "every day"), "both": ("{{times}}, {{days}}", "{{times}}, {{days}}"),
 },
 "units": {
  "capsule": ("gélule", "capsule"), "tablet": ("comprimé", "tablet"), "gram": ("gramme", "gram"), "milliliter": ("millilitre", "milliliter"), "scoop": ("dose", "scoop"), "drop": ("goutte", "drop"), "sachet": ("sachet", "sachet"),
 },
 "unitSuffix": {
  "capsule": ("gélules", "capsules"), "tablet": ("comprimés", "tablets"), "gram": ("g", "g"), "milliliter": ("ml", "ml"), "scoop": ("doses", "scoops"), "drop": ("gouttes", "drops"), "sachet": ("sachets", "sachets"),
 },
 "stock": {
  "left": ("Reste {{amount}}", "{{amount}} left"), "ends": ("Fin le {{date}}", "Ends {{date}}"),
  "endsIn_one": ("Fin dans {{count}} jour", "Ends in {{count}} day"), "endsIn_other": ("Fin dans {{count}} jours", "Ends in {{count}} days"),
  "out": ("Épuisé", "Out of stock"), "none": ("Aucun achat noté", "No purchase yet"), "addPurchase": ("Noter un achat", "Add a purchase"),
  "youHaveLeft": ("Il te reste", "You have left"), "estimatedToday": ("estimation du jour", "estimated today"), "runsOutOn": ("Rupture prévue", "Runs out on"),
  "inDays_one": ("dans {{count}} jour", "in {{count}} day"), "inDays_other": ("dans {{count}} jours", "in {{count}} days"),
  "outToday": ("épuisé aujourd'hui", "out today"), "outFor_one": ("épuisé depuis {{count}} jour", "out for {{count}} day"), "outFor_other": ("épuisé depuis {{count}} jours", "out for {{count}} days"),
  "first": ("Note ton premier achat pour connaître ton stock et la date de rupture.", "Add your first purchase to see your stock and when it runs out."),
  "purchaseDate": ("Date d'achat", "Purchase date"), "quantity": ("Quantité", "Quantity"), "add": ("Ajouter", "Add"), "boughtOn": ("Achat du", "Bought on"),
  "deletePurchase": ("Supprimer cet achat", "Delete this purchase"), "purchaseDeleted": ("Achat supprimé", "Purchase deleted"),
  "reminderOn": ("Rappel activé, une semaine avant la rupture.", "Reminder on, one week before it runs out."), "remindersOff": ("Les rappels sont désactivés.", "Reminders are off."),
 },
 "supplement": {
  "tabDetails": ("Fiche", "Details"), "tabStock": ("Stock et achats", "Stock and purchases"),
  "when": ("Moment", "When"), "description": ("Description", "Description"), "buyAt": ("Acheter sur {{shop}}", "Buy at {{shop}}"),
  "code": ("Code", "Code"), "copyCode": ("Copier le code", "Copy the code"), "codeCopied": ("Code copié", "Code copied"),
  "deleteTitle": ("Supprimer {{name}}"+NB+"?", "Delete {{name}}?"), "deleteText": ("Son image et ses achats seront supprimés aussi. C'est définitif.", "Its picture and purchases will be deleted too. This can't be undone."),
  "added": ("Complément ajouté", "Supplement added"), "deleted": ("Complément supprimé", "Supplement deleted"),
  "photoFailed": ("La photo n'a pas pu être envoyée. Le reste est enregistré.", "The photo could not be sent. The rest is saved."),
 },
 "form": {
  "addTitle": ("Ajouter un complément", "Add a supplement"), "editTitle": ("Modifier le complément", "Edit the supplement"),
  "addPhoto": ("Ajouter une photo", "Add a photo"), "photoRules": ("JPEG, PNG ou WebP, 5 Mo max", "JPEG, PNG or WebP, 5 MB max"), "changePhoto": ("Changer la photo", "Change the photo"), "removePhoto": ("Retirer la photo", "Remove the photo"),
  "name": ("Nom", "Name"), "strength": ("Dosage", "Strength"), "strengthExample": ("Ex. : 400 mg par gélule", "E.g. 400 mg per capsule"),
  "amount": ("Quantité", "Amount"), "unit": ("Unité", "Unit"), "timesADay": ("Fois par jour", "Times a day"), "oneLess": ("Une fois de moins", "One less"), "oneMore": ("Une fois de plus", "One more"), "daysAWeek": ("Jours par semaine", "Days a week"),
  "newDose": ("La nouvelle dose compte à partir d'aujourd'hui.", "The new dose starts today."), "unitLocked": ("L'unité est bloquée, car tes achats sont comptés dedans.", "The unit is locked because your purchases are counted in it."),
  "timing": ("Moment de la prise", "When you take it"), "timingExample": ("Ex. : au réveil et au coucher", "E.g. when waking up and at bedtime"),
  "purchaseUrl": ("Lien d'achat", "Where to buy"), "affiliateCode": ("Code d'affiliation", "Affiliate code"), "description": ("Description", "Description"),
  "submitAdd": ("Ajouter le complément", "Add the supplement"),
 },
 "settings": {
  "title": ("Modifier mon profil", "Edit my profile"), "photos": ("Photos", "Photos"), "photosRules": ("JPEG, PNG ou WebP, 5 Mo maximum.", "JPEG, PNG or WebP, 5 MB at most."), "avatar": ("Photo de profil", "Profile picture"), "cover": ("Image de couverture", "Cover image"),
  "identity": ("Identité", "Identity"), "identityHint": ("Seul ton nom d'utilisateur est public.", "Only your username is public."), "username": ("Nom d'utilisateur", "Username"), "usernameHint": ("De 3 à 30 caractères.", "3 to 30 characters."), "email": ("E-mail", "E-mail"), "emailHint": ("Sert à te connecter. Il ne peut pas être changé.", "Used to log in. It can't be changed."),
  "password": ("Mot de passe", "Password"), "passwordHint": ("Le changer déconnecte tes autres appareils.", "Changing it logs out your other devices."), "currentPassword": ("Mot de passe actuel", "Current password"), "newPassword": ("Nouveau mot de passe", "New password"), "newPasswordHint": ("Au moins 8 caractères.", "At least 8 characters."), "changePassword": ("Changer le mot de passe", "Change password"), "passwordChanged": ("Mot de passe changé", "Password changed"),
  "preferences": ("Préférences", "Preferences"), "reminders": ("Rappels de stock", "Stock reminders"), "remindersHint": ("Une notification une semaine avant la fin d'un complément.", "A notification one week before a supplement runs out."),
  "language": ("Langue", "Language"), "theme": ("Thème", "Theme"), "light": ("Clair", "Light"), "dark": ("Sombre", "Dark"), "system": ("Système", "System"),
  "deleteAccount": ("Supprimer mon compte", "Delete my account"), "deleteAccountHint": ("Ton profil, tes compléments, tes achats et tes images seront effacés. C'est définitif.", "Your profile, supplements, purchases and pictures will be erased. This can't be undone."),
  "deleteAccountTitle": ("Supprimer ton compte"+NB+"?", "Delete your account?"), "deleteAccountText": ("Tout ce que tu as ajouté sera effacé, images comprises. C'est définitif.", "Everything you added will be erased, pictures included. This can't be undone."),
 },
 "auth": {
  "tagline": ("Rassure-toi, on ne parle que de compléments alimentaires.", "Relax, it's only about food supplements."),
  "logInTitle": ("Connexion", "Log in"), "logIn": ("Se connecter", "Log in"), "noAccount": ("Pas encore de compte"+NB+"?", "No account yet?"), "visit": ("Voir les membres sans me connecter", "Browse members without logging in"),
  "signUpTitle": ("Créer un compte", "Sign up"), "signUp": ("Créer mon compte", "Create my account"), "haveAccount": ("Déjà un compte"+NB+"?", "Already have an account?"),
  "email": ("E-mail", "E-mail"), "password": ("Mot de passe", "Password"), "username": ("Nom d'utilisateur", "Username"),
  "usernameHint": ("De 3 à 30 caractères, visible par tous.", "3 to 30 characters, visible to everyone."), "emailHint": ("Jamais affiché aux autres.", "Never shown to others."), "passwordHint": ("Au moins 8 caractères.", "At least 8 characters."),
  "showPassword": ("Afficher le mot de passe", "Show the password"), "hidePassword": ("Masquer le mot de passe", "Hide the password"),
  "sessionExpired": ("Ta session a expiré. Reconnecte-toi.", "Your session has expired. Log in again."),
 },
 "notFound": {
  "title": ("Page introuvable", "Page not found"), "text": ("Cette page n'existe pas, ou plus.", "This page doesn't exist, or not any more."), "back": ("Revenir à l'accueil", "Back to the home page"),
 },
 "errors": {
  "wrong_credentials": ("E-mail ou mot de passe incorrect.", "Wrong e-mail or password."),
  "email_taken": ("Un compte existe déjà avec cet e-mail.", "An account already uses this e-mail."),
  "username_taken": ("Ce nom est déjà pris.", "This username is taken."),
  "invalid_email": ("Cet e-mail n'est pas valide.", "This e-mail isn't valid."),
  "invalid_username": ("Il faut de 3 à 30 caractères.", "Use 3 to 30 characters."),
  "invalid_password": ("Il faut au moins 8 caractères.", "Use at least 8 characters."),
  "wrong_password": ("Ce n'est pas ton mot de passe actuel.", "This isn't your current password."),
  "invalid_dose": ("Vérifie la dose"+NB+": plus de 0, avec 3 décimales au plus.", "Check the dose: more than 0, with 3 decimals at most."),
  "dose_unit_in_use": ("L'unité ne peut plus changer"+NB+": tes achats sont comptés dedans.", "The unit can't change any more: your purchases are counted in it."),
  "invalid_purchase_url": ("Il faut une adresse qui commence par http:// ou https://.", "Use an address that starts with http:// or https://."),
  "invalid_quantity": ("Vérifie la date et la quantité.", "Check the date and the quantity."),
  "future_purchase": ("La date d'achat ne peut pas être dans le futur.", "The purchase date can't be in the future."),
  "invalid_image": ("Cette image ne peut pas être lue. Essaie un fichier JPEG, PNG ou WebP.", "This picture can't be read. Try a JPEG, PNG or WebP file."),
  "image_too_large": ("Cette image dépasse 5 Mo.", "This picture is over 5 MB."),
  "invalid_input": ("Un champ n'est pas valide. Vérifie le formulaire.", "A field isn't valid. Check the form."),
  "validation_error": ("Un champ n'est pas valide. Vérifie le formulaire.", "A field isn't valid. Check the form."),
  "name_missing": ("Il faut un nom.", "Give it a name."),
  "required": ("Ce champ est obligatoire.", "This field is required."),
  "forbidden": ("Tu ne peux pas faire ça.", "You can't do this."),
  "not_found": ("Ça n'existe plus. Recharge la page.", "It no longer exists. Reload the page."),
  "network": ("Impossible de joindre le serveur. Vérifie ta connexion.", "Can't reach the server. Check your connection."),
  "unknown": ("Quelque chose n'a pas marché. Réessaie.", "Something went wrong. Try again."),
 },
}
D = pathlib.Path(__file__).parent/"design/locales"; D.mkdir(parents=True, exist_ok=True)
# "two" n'existe pas en français ni en anglais pour Intl.PluralRules : i18next lit "_two" seulement en ordinal. On l'écrit donc à part.
for i, lang in enumerate(("fr", "en")):
    out = {}
    for ns, cles in T.items():
        out[ns] = {k: v[i] for k, v in cles.items()}
    out["dose"].pop("timesADay_two")
    if lang == "en": out["dose"]["twiceADay"] = "twice a day"
    else: out["dose"]["twiceADay"] = "2 fois par jour"
    (D/f"{lang}.json").write_text(json.dumps(out, ensure_ascii=False, indent=2)+"\n")
print(sum(len(v) for v in T.values()), "textes")
