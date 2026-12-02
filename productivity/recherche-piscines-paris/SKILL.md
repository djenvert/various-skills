---
name: recherche-piscines-paris
description: "Use when finding a pool open at a given time near Paris."
version: 2.0.1
author: djenvert
license: GPL-3.0-only
platforms: [macos, linux, windows]
metadata:
  hermes:
    tags: [piscine, paris, horaires, petite-couronne, natation]
---

# Recherche de piscines ouvertes (Paris et petite couronne)

## When to Use

Quand l'utilisateur cherche une piscine ouverte au public à une heure donnée, à Paris ou en petite couronne (Clichy, Levallois, Saint-Ouen, Saint-Denis, Asnières, Gennevilliers...), éventuellement avec une durée de nage minimale. Répondre dans la langue de l'utilisateur.

## Paramètres

- Date et heure cibles : résoudre « aujourd'hui », « demain » dans le fuseau Europe/Paris, quel que soit le fuseau de la machine (sur macOS ou Linux : `TZ=Europe/Paris date '+%Y-%m-%d %A %H:%M'`).
- Durée de nage voulue : si l'utilisateur dit « une bonne heure », exiger au moins 1 h dans l'eau après l'heure d'arrivée, plus le temps de vestiaire.
- Zone et ordre de classement, dans cet ordre de priorité :
  1. la zone ou l'ordre demandé explicitement dans la requête ;
  2. à défaut, une préférence de zone connue de l'utilisateur (mémoire, profil) ;
  3. sinon, regrouper par arrondissement ou commune, sans supposer de domicile.
- Période : scolaire, petites vacances (Paris = zone C) ou été. Les horaires changent selon la période.

## Procédure

1. Paris intra-muros : ouvrir dans un navigateur (sous Hermes : `browser_exec`) le tableau officiel `https://www.paris.fr/lieux/piscines/tous-les-horaires` (créneaux grand public du jour) pour présélectionner. La recherche `https://www.paris.fr/recherche/lieux?q=piscine` (paginée) donne l'inventaire et les liens des fiches ; son statut « ouvert/fermé » ne vaut que pour l'instant présent.
2. Ouvrir la fiche individuelle Paris.fr de chaque piscine retenue : le délai d'accueil des derniers baigneurs et d'évacuation du bassin y figure quand il est publié, souvent sous les onglets, avant « S'y rendre ». Chercher « évacuation », « derniers baigneurs », « dernière entrée », « caisse », « sortie », « fin de baignade », « avant la fermeture », et les blocs dépliables, avant de conclure « non indiqué ». Le tableau général ne donne pas ces délais.
3. Fiches muettes (« Non renseigné », « Horaires indisponibles ») : suivre le site de l'exploitant (`references/sources.md`). Un horaire inconnu ne vaut jamais fermeture : le dire.
4. Petite couronne : lire la page officielle de la mairie ou de l'exploitant (`references/sources.md`) pour le jour de la semaine et la période en cours. Trouver une URL manquante par une recherche web (sous Hermes : `web_search`), puis lire la page officielle ; les agrégateurs (piscines.org, horaires-piscine.info...) sont souvent périmés.
5. Pour chaque piscine, contrôler : bassin de nage ouvert au public (pas seulement le bâtiment, l'espace détente, le bassin ludique ou un créneau scolaire/associatif), créneau qui englobe l'heure cible, fermetures exceptionnelles (travaux, vidange, compétition, jours fériés), réservation obligatoire.
6. Distinguer trois heures : dernière entrée en caisse, sortie de l'eau (évacuation) et fermeture affichée. Une piscine convient si l'heure d'arrivée précède la dernière entrée ET si l'évacuation laisse la durée de nage demandée. Calculer depuis l'évacuation, jamais depuis la fermeture affichée, et n'appliquer aucune marge forfaitaire : les délais varient selon les sites. Si le délai n'est pas publié, classer la piscine « ouverte à l'arrivée, durée de nage non confirmée ».
7. Restituer selon l'ordre retenu (voir Paramètres) : options confirmées d'abord, puis cas incertains à part, puis les piscines fermées à l'heure cible en une ligne. Pour chaque option : nom, arrondissement ou commune, adresse, créneau utile, sortie de l'eau (ou « non indiquée »), contrainte d'accès. Citer la source et l'heure de consultation ; recommander de revérifier avant de partir. Pas de temps de trajet inventé.

## Format de restitution

- Par défaut : réponse courte, un tableau acceptable.
- Si l'utilisateur demande un message à transmettre (WhatsApp, SMS) : pas de tableau. Donner un bloc de texte prêt à copier, une ligne par piscine avec le nom en *gras WhatsApp*, l'adresse, le créneau utile et la sortie de l'eau. Commencer par la meilleure option confirmée de la zone prioritaire, finir par la liste des fermées et la mention « horaires relevés à HH:MM sur les sites officiels, à revérifier ». Une phrase de conseil au plus en dehors du bloc.
- Quand l'utilisateur signale un délai ou une source oubliée, corriger aussi la réponse déjà donnée, piscine par piscine, au lieu d'ajouter une estimation.

## Références

- `references/sources.md` : URLs officielles de Paris et de la petite couronne, et contraintes d'accès connues, à revérifier à chaque recherche.

## Pièges

- Ne pas recopier les horaires dans ce skill : ils changent. Relire la source à chaque recherche.
- Si la lecture directe d'une page donne un contenu vide ou incomplet, notamment quand les horaires sont chargés en JavaScript, l'ouvrir dans un navigateur et lire le texte affiché (sous Hermes : `browser_exec`).
- Les créneaux du midi s'arrêtent souvent vers 13h30-14h, et ceux du soir reprennent vers 16h-17h : l'après-midi en semaine scolaire est le créneau le plus difficile ; les grands centres aquatiques de petite couronne y sont souvent les seules options.
