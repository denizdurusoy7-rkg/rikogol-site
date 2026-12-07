# Texte français. Formulations reprises du texte en ligne de la page Steam (appdetails, l=french) ;
# faits des mises à jour (ligne de la dernière mise à jour) tirés des annonces publiées sur Steam.
# _typo() pose les espaces insécables de la typographie française (avant : ; ! ? et dans « »).
import re


def _typo(obj):
    if isinstance(obj, str):
        s = re.sub(r" ([:;!?»])", " \\1", obj)
        return s.replace("« ", "« ")
    if isinstance(obj, list):
        return [_typo(x) for x in obj]
    if isinstance(obj, tuple):
        return tuple(_typo(x) for x in obj)
    if isinstance(obj, dict):
        return {k: _typo(v) for k, v in obj.items()}
    return obj


C = _typo({
    "code": "fr",
    "lang": "fr",
    "hreflang": "fr",
    "og_locale": "fr_FR",
    "steam_l": "french",
    "native": "Français",
    "short": "FR",
    "path": "/fr/",
    "title": "Rikogol — Foot arcade à la physique réelle, en ligne entre amis",
    "description": "Du foot arcade à la physique bien réelle, en ligne avec tes amis : du duel 1v1 au derby 11v11, "
                   "une Carrière hors ligne et des ordres en temps réel comme entraîneur. Rikogol 1.0 est disponible "
                   "sur Steam.",
    "og_image_alt": "Illustration de Rikogol : un disque rouge et un disque bleu se disputent le ballon au point central, "
                    "sous le logo Rikogol.",
    "ui": {
        "skip": "Aller au contenu",
        "nav_label": "Menu principal",
        "nav": ["Points forts", "Captures", "Communauté", "Kit presse"],
        "lang_label": "Langue",
        "cta": "Liste de souhaits ou achat sur Steam",
        "watch": "Voir la bande-annonce",
        "play": "Lancer la bande-annonce",
        "trailer_title": "Bande-annonce 1.0",
        "trailer_caption": "Rikogol — Bande-annonce 1.0 (0:36) · en anglais (version française sur la page Steam)",
        "video_fallback": "Ton navigateur ne peut pas lire cette vidéo.",
        "download_mp4": "Télécharger la bande-annonce (MP4)",
        "widget_title": "Rikogol sur Steam",
        "close": "Fermer",
        "prev": "Capture précédente",
        "next": "Capture suivante",
        "full": "Taille réelle (JPG 1920×1080)",
        "viewer": "Visionneuse de captures",
        "footer_nav": "Liens",
        "contact": "Contact",
        "store_link": "Rikogol sur Steam",
        "dev_link": "Deniz Durusoy sur Steam",
        "press": "Kit presse (en anglais)",
        "not_affiliated": "Rikogol n’est pas affilié à Haxball.",
        "made_by": "Par Deniz Durusoy",
    },
    "hero": {
        "tagline": "Du foot arcade à la physique bien réelle, en ligne avec tes amis.",
        "sub": "Du duel 1v1 au derby 11v11 via les salons Steam. Deux commandes, ni faute ni hors-jeu. Mène un club "
               "au sommet en Carrière hors ligne, donne tes ordres en temps réel comme entraîneur, ou affronte des "
               "bots à deux sur un seul PC.",
        "facts": ["1.0 — Version complète", "Windows et macOS", "Jusqu’à 24 joueurs", "8 langues"],
    },
    "band": {
        "kicker": "Disponible",
        "title": "Rikogol 1.0 — la version complète est disponible",
        "text": "Rikogol a quitté l’accès anticipé le 7 décembre 2026. Le même football arcade — se déplacer et "
                "frapper, une vraie physique, aucun bonus — avec désormais une Carrière hors ligne, des ordres en "
                "temps réel en tant qu’entraîneur, 286 joueurs nommés venus de 56 pays, chacun à un vrai poste de "
                "football, des profils de joueur optionnels et la Ligue des Entraîneurs avec ses classements Steam.",
        "link": "Lire les notes de mise à jour",
    },
    "pitch": {
        "kicker": "Le jeu",
        "title": "Bouge. Tire. Marque.",
        "paras": [
            "Rikogol, c’est du football arcade que tu joues en ligne avec tes amis. Deux commandes — bouger et tirer "
            "— et un moteur physique qui s’occupe du reste : chaque passe, chaque rebond sur le mur, chaque tir qui "
            "frôle le poteau et rentre. Pas de fautes, pas de hors-jeu, pas de pouvoirs spéciaux. Tu gagnes, tu l’as "
            "mérité. Tu perds, tu sais exactement pourquoi.",
            "Si tu as grandi avec le foot physique vu du dessus dans un onglet de navigateur, tu sais déjà jouer. "
            "Aujourd’hui, ça vit sur Steam — avec des salons, ta liste d’amis et un terrain à 24 joueurs.",
        ],
        "fans": "Pensé pour les fans de foot physique à la Haxball, et pour tous ceux qui veulent un match rapide entre "
                "amis.",
    },
    "features": [
        {
            "id": "match-sizes",
            "kicker": "Du 1v1 au 11v11",
            "title": "Du duel 1v1 au derby 11v11",
            "body": [
                "Règle ça en un contre un sur un minuscule terrain, enchaîne des 3v3 rapides, ou remplis un stade "
                "immense avec 22 joueurs et un entraîneur de chaque côté. Quatre stades, des équipes de 1 à 11, et les "
                "règles du salon t’appartiennent : limite de buts, chrono, puissance de tir, mot de passe.",
            ],
            "stat": ["24", "joueurs dans un même match : 22 sur le terrain, un entraîneur de chaque côté"],
            "img": 16,
        },
        {
            "id": "head-coach",
            "kicker": "La touche propre à Rikogol",
            "title": "Sois l’entraîneur",
            "body": [
                "Un joueur par équipe peut quitter le terrain et diriger l’équipe depuis la touche. Change de formation "
                "en plein match, pose des pings sur la pelouse — passe, monte, recule — et trace des flèches que seule "
                "ton équipe voit.",
                "L’adversaire ne reçoit jamais tes pings ni tes flèches : l’hôte les filtre avant qu’ils ne partent.",
            ],
            "img": 15,
        },
        {
            "id": "bots",
            "kicker": "Contre les Bots",
            "title": "Salon pas plein ? Joue tout de suite",
            "body": [
                "Entraînement › Contre les Bots, c’est un vrai match, mi-temps et écran de résultats compris, jouable "
                "même hors ligne. Choisis la taille d’équipe de 1v1 à 11v11, le stade, les limites de buts et de temps "
                "et la difficulté des bots (Facile, Moyenne ou Difficile) : ils complètent ton équipe et forment toute "
                "l’équipe adverse.",
                "Dans les salons en ligne, l’hôte ajoute des bots aux équipes ou active « Compléter avec des Bots », et "
                "un ami qui rejoint le salon prend aussitôt la place d’un bot, même en plein match. Les bots ne jouent "
                "que sur le terrain : ils ne prennent jamais la place de l’entraîneur.",
            ],
            "img": 14,
        },
        {
            "id": "invites",
            "kicker": "Invitations Steam",
            "title": "Des amis sur le terrain en quelques secondes",
            "list": [
                "Invite directement depuis ta liste d’amis Steam, ou rejoins un salon ouvert via le navigateur de parties",
                "Steam Relay sous le capot : pas de redirection de port, pas de compte en plus, aucune configuration",
                "Jusqu’à 24 joueurs dans un match — 22 sur le terrain, un entraîneur de chaque côté",
                "Chat de salon et chat en match",
            ],
            "img": 11,
        },
        {
            "id": "atmospheres",
            "kicker": "Atmosphères et supporters",
            "title": "Chaque but a des airs de finale",
            "body": [
                "Projecteurs de nuit, soleil de midi, coucher de soleil doré, neige ou pluie : cinq atmosphères, à toi "
                "de choisir. Plus il y a de joueurs, plus les tribunes sont pleines — et quand le ballon fait trembler "
                "les filets, les supporters derrière le but explosent de joie.",
                "Chaque joueur sur le terrain porte son nom et son numéro de maillot, et le nom du buteur apparaît "
                "sur le bandeau du but. C’est l’hôte qui choisit l’atmosphère des matchs en ligne (Nuit, Jour, "
                "Coucher de Soleil, Neige ou Pluie) via la ligne « Atmosphère » dans les Paramètres de l’Hôte du "
                "salon.",
            ],
            "img": 17,
        },
    ],
    "extras_title": "Et aussi",
    "extras": [
        {
            "icon": "access",
            "title": "Accessibilité",
            "text": "Des palettes d’équipe adaptées aux daltoniens et un mode contraste élevé. Toutes les commandes sont "
                    "réassignables, et les menus s’utilisent entièrement au clavier.",
        },
        {
            "icon": "trophy",
            "title": "73 succès Steam",
            "text": "L’entraînement à tout moment : affûte tes tirs en solo ou affronte des bots. Steam Cloud garde tes "
                    "réglages sur chaque machine.",
        },
        {"icon": "globe", "title": "8 langues", "langs": True},
    ],
    "gallery": {
        "kicker": "Captures",
        "title": "Sur le terrain",
        "hint": "Sélectionne une capture pour l’agrandir.",
    },
    "alts": {
        1: "Un but face à des bots nommés : le bandeau de but affiche le nom du buteur sous les confettis, avec les "
           "cartes tactiques du Capitaine dans le coin.",
        2: "Coup d’envoi : des joueurs nommés venus de nombreux pays, drapeau à côté du nom, alignés avec leurs "
           "numéros classiques.",
        3: "Deux joueurs sur un seul PC, P1 et P2, dans la même équipe face à des bots nommés.",
        4: "L’entraîneur fait glisser un joueur vers un endroit du terrain et un menu circulaire demande « Que faire "
           "là-bas ? » : Rester là, Demander le ballon, Tirer en une touche, Passer en une touche, Fermer l’accès, "
           "Marquer le plus proche et d’autres encore.",
        5: "Le Tableau tactique pendant un match de Carrière : mentalité, couloir d’attaque, construction, pression "
           "et les 4 cartes tactiques.",
        6: "L’écran du club en Carrière : le prochain match, l’objectif de saison et la confiance de la direction.",
        7: "Le classement de la Division 4 en Carrière : huit clubs, avec les résultats de la journée.",
        8: "Une fiche de joueur : 7 caractéristiques et une note globale (GÉN).",
        9: "La Ligue des Entraîneurs : 10 adversaires, chacun avec son propre entraîneur, son style et son QI.",
        10: "Profil du Joueur : Vitesse, Agilité, Tir et Puissance, de 1 à 5 chacune et toujours 12 au total, avec "
            "des préréglages comme Ailier Rapide et Le Mur.",
        11: "But ! Le bandeau de but affiche le nom du buteur pendant que les confettis tombent devant une tribune "
            "pleine.",
        12: "P1 et P2 attaquent ensemble sur un seul PC face à des bots.",
        13: "Des bots, chacun avec l’étiquette BOT à côté de son nom, s’approchent du but en seconde période.",
        14: "Un bot marque : le bandeau de but affiche son nom pendant que les confettis volent autour du filet.",
        15: "Un ping de l’entraîneur et une flèche de passe sur un terrain bien rempli.",
        16: "Les deux équipes alignées pour le coup d’envoi d’un 11v11, tribunes pleines de supporters rouges et "
            "bleus.",
        17: "Un match sous la pluie : les gouttes rebondissent sur la pelouse, près d’une tribune pleine.",
        18: "Un duel en un contre un sous la neige.",
        19: "Un match de jour près de la ligne médiane, devant des tribunes remplies de supporters rouges et bleus.",
        20: "Un 3v3 autour du rond central, en plein jour.",
        21: "Un match sous un coucher de soleil doré : un joueur file vers le but, ballon au pied.",
        22: "Le bandeau de seconde période à la reprise d’un match 11v11 sous la pluie.",
    },
    "community": {
        "kicker": "Communauté",
        "title": "Rikogol Cup",
        "text": "Des tournois communautaires se préparent. Tu veux en organiser un pour tes amis, ton club ou ta ligue ? "
                "Écris à {email} et parle-nous de ton projet.",
        "button": "Organiser un tournoi",
        "subject": "Rikogol Cup",
    },
    "finale": {
        "title": "Rendez-vous sur le terrain",
        "text": "Rikogol 1.0 est disponible sur Steam pour Windows et macOS.",
        "dev": "Rikogol est un jeu indépendant développé en Turquie par {dev}.",
    },
})
