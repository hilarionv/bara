# -*- coding: utf-8 -*-
"""
Contenu du portfolio BARA WRLD.
Pour ajouter / modifier un projet : éditer cette liste, puis lancer
    python3 _build/build.py
depuis la racine du site. Les pages projects/*.html, portfolio.html et la
sélection de l'accueil sont régénérées automatiquement.

Médias : assets/projects/<slug>/  (images en .webp + version "-card.webp" pour les vignettes)
"""

CATEGORIES = [
    ("branding", "Branding & Identité"),
    ("graphic", "Design graphique & Pub"),
    ("digital", "Communication digitale"),
    ("video", "Contenu & Audiovisuel"),
]

# size : lg (2x2) | tall (1x2) | wide (2x1) | sm (1x1)  -> taille de la carte dans la galerie
# home : True = affiché dans la sélection de l'accueil (dans l'ordre home_order)
PROJECTS = [
    {
        "slug": "deds", "name": "DED'S", "cat": "branding", "size": "lg",
        "home": 1,
        "subtitle": "Verrines & Tiramisu",
        "tagline": "Une pâtisserie maison, une image premium.",
        "sector": "Pâtisserie artisanale — Dakar",
        "collab": "Création d'identité visuelle",
        "roles": ["Identité visuelle", "Direction artistique", "Logo et déclinaisons",
                  "Packaging", "Signature graphique « S »", "Univers de marque"],
        "intro": "Ded's est une pâtisserie artisanale faite maison : tiramisus, verrines, tube cakes. "
                 "Le brief demandait une image premium, élégante et gourmande. Crème, bordeaux et brun "
                 "profond, un wordmark raffiné, et un « S » signature répété en motif sur tous les supports.",
        "cover": "deds/deds-abribus",
        "sections": [
            {"title": "Identité & univers de marque", "kind": "images", "layout": "stack",
             "items": [f"deds/deds-board-0{i}" for i in range(1, 8)]},
            {"title": "Publicités Tube Cake by Ded's", "kind": "images",
             "items": ["deds/deds-abribus", "deds/deds-pub-01", "deds/deds-pub-02", "deds/deds-pub-03"]},
        ],
    },
    {
        "slug": "koni-immobilier", "name": "KONI IMMOBILIER", "cat": "video", "size": "tall",
        "home": 2,
        "tagline": "Des visites qui donnent envie d'appeler.",
        "sector": "Immobilier",
        "collab": "Vidéos de présentation de biens",
        "roles": ["Production vidéo", "Mise en valeur des propriétés",
                  "Contenus pour les réseaux sociaux"],
        "intro": "Des vidéos verticales pensées pour les réseaux sociaux, qui font visiter les biens "
                 "pièce par pièce et mettent en avant ce qui les rend désirables.",
        "results": [
            {"value": "2K – 5K", "label": "vues sur certaines vidéos (environ)"},
            {"value": "Appels", "label": "de personnes intéressées par les biens après diffusion"},
        ],
        "cover": "koni-immobilier/koni-video-03-poster",
        "sections": [
            {"title": "Vidéos", "kind": "videos", "items": [
                ("koni-immobilier/koni-video-03", "vertical", "Visite — appartement"),
                ("koni-immobilier/koni-video-01", "vertical", "Visite — appartement F4"),
                ("koni-immobilier/koni-video-02", "vertical", "Visite — résidence Konimm"),
            ]},
        ],
    },
    {
        "slug": "global-finds", "name": "GLOBAL FINDS", "cat": "graphic", "size": "tall",
        "home": 6,
        "home_size": "sm",
        "tagline": "Une DA nude & or qui vend sans forcer.",
        "sector": "Achat & expédition depuis la Chine",
        "collab": "Affiches et supports pour les réseaux sociaux",
        "roles": ["Direction artistique", "Affiches", "Supports réseaux sociaux"],
        "intro": "Global Finds accompagne l'achat et l'expédition de marchandises depuis la Chine vers "
                 "l'Afrique, l'Europe et l'Amérique. Une ligne graphique nude & or, chaleureuse et "
                 "rassurante, déclinée sur l'ensemble de leurs publications.",
        "cover": "global-finds/globalfinds-01",
        "sections": [
            {"title": "Affiches & publications", "kind": "images", "items": [
                "global-finds/globalfinds-01", "global-finds/globalfinds-02",
                "global-finds/globalfinds-03", "global-finds/globalfinds-04",
                "global-finds/globalfinds-05", "global-finds/globalfinds-06"]},
        ],
        "missing": ["Vidéos Global Finds, s'il y en a (MP4, 9:16)",
                    "Versions haute définition des visuels « Qui sommes-nous » et « Moyens de paiement » (1080 × 1350)"],
    },
    {
        "slug": "esthers-kingdom", "name": "ESTHER'S KINGDOM", "cat": "graphic", "size": "tall",
        "home": 3,
        "tagline": "Flyers, social media et service design pour la mode.",
        "sector": "Mode — colorimétrie & morphologie",
        "collab": "Social media design",
        "roles": ["Flyers", "Social media", "Service design"],
        "intro": "Des visuels pour une marque de conseil en image, spécialisée en colorimétrie et en "
                 "morphologie. Une palette chaude et douce qui met en valeur les silhouettes et les "
                 "services proposés.",
        "cover": "esthers-kingdom/esthers-affiche-02",
        "sections": [
            {"title": "Social media design", "kind": "images",
             "items": ["esthers-kingdom/esthers-social-media"]},
            {"title": "Affiches", "kind": "images", "layout": "duo",
             "items": ["esthers-kingdom/esthers-affiche-02", "esthers-kingdom/esthers-affiche-01"]},
            {"title": "Univers de marque", "kind": "images",
             "items": ["esthers-kingdom/esthers-logo"]},
        ],
    },
    {
        "slug": "chambre-69", "name": "CHAMBRE 69", "cat": "digital", "size": "sm",
        "home": 5,
        "type_cover": {"big": "+2,8K", "small": "abonnés TikTok", "tone": "blue"},
        "tagline": "Du contenu qui fait vendre, pas seulement vibrer.",
        "sector": "Lingerie",
        "collab": "Community management & communication digitale — depuis octobre 2026",
        "roles": ["Gestion et animation des réseaux sociaux", "Stratégie de contenu",
                  "Concepts éditoriaux", "Création de vidéos et publications",
                  "Développement de l'engagement", "Communication orientée ventes"],
        "intro": "L'objectif n'était pas seulement de faire des vues : chaque contenu est pensé pour "
                 "susciter l'intérêt pour les produits et soutenir les ventes de la marque.",
        "results": [
            {"value": "+2,3K", "label": "abonnés Instagram (30 sept. – 28 nov. 2026)"},
            {"value": "+2 864", "label": "abonnés TikTok (60 jours, au 29 nov. 2026)"},
            {"value": "≈ 50K", "label": "vues sur une publication Instagram"},
            {"value": "≈ 20K", "label": "vues sur une vidéo TikTok"},
        ],
        "results_note": "Abonnés : chiffres des statistiques Instagram et TikTok (captures ci-dessous). Vues : estimations.",
        "sections": [
            {"title": "Statistiques", "kind": "images", "layout": "duo",
             "caption": "Instagram (à gauche) : du 30 septembre au 28 novembre 2026. "
                        "TikTok (à droite) : 60 derniers jours, au 29 novembre 2026.",
             "items": ["chambre-69/chambre69-stats-instagram", "chambre-69/chambre69-stats-tiktok"]},
        ],
        "missing": ["Vidéos TikTok / Reels réalisés (MP4, 9:16)",
                    "Captures des publications (1080 × 1350 ou 1080 × 1920)",
                    "Capture de la publication Instagram à ~50K vues et de la vidéo TikTok à ~20K vues"],
    },
    {
        "slug": "paps", "name": "PAP'S", "cat": "graphic", "size": "sm",
        "tagline": "Une campagne qui se porte.",
        "sector": "Boissons — Mali",
        "collab": "Campagne publicitaire sur t-shirts",
        "roles": ["Conception graphique de la campagne", "Composition des bouteilles", "Déclinaisons"],
        "intro": "Collaboration autour de la conception graphique d'une campagne publicitaire "
                 "portée par des t-shirts. **Le client a fixé l'essentiel du cahier des charges : le logo seul "
                 "en façade, son emplacement, et aucun autre élément sur le t-shirt.** Ma marge de création "
                 "portait sur la composition et le positionnement des bouteilles au dos.",
        "cover": "paps/paps-tshirt-02",
        "sections": [
            {"title": "Créations & déclinaisons", "kind": "images",
             "items": ["paps/paps-tshirt-02", "paps/paps-tshirt-01"]},
        ],
    },
    {
        "slug": "sama-ladoum", "name": "SAMA LADOUM", "cat": "video", "size": "wide",
        "home": 4,
        "tagline": "Le Ladoum, raconté pour le SEDAC.",
        "sector": "Élevage de moutons Ladoum",
        "collab": "Vidéo promotionnelle — SEDAC, foire internationale",
        "roles": ["Production vidéo", "Contenu promotionnel", "Communication événementielle"],
        "intro": "Une vidéo promotionnelle réalisée à l'occasion du SEDAC, la foire internationale : "
                 "présenter l'élevage et ce qui fait la valeur d'un Ladoum — sa lignée, sa beauté, "
                 "et le travail de l'éleveur.",
        "cover": "sama-ladoum/sama-ladoum-sedac-poster",
        "sections": [
            {"title": "Vidéo", "kind": "videos", "items": [
                ("sama-ladoum/sama-ladoum-sedac", "horizontal", "Vidéo promotionnelle — SEDAC")]},
        ],
    },
    {
        "slug": "dakar-gospel-drill", "name": "DAKAR GOSPEL DRILL #1", "cat": "video", "size": "lg",
        "subtitle": "Andrew 3x7",
        "label": "Clip musical",
        "feature": True,  # mis en avant sur l'accueil, le portfolio et les pages projets
        "tagline": "Un premier clip, entre Dakar et gospel drill.",
        "sector": "Musique",
        "collab": "Clip vidéo — Andrew 3x7",
        "roles": ["Réalisation du clip"],
        "intro": "Clip du titre « Dakar Gospel Drill #1 » de l'artiste Andrew 3x7 : mon tout premier clip musical.",
        "cover": "dakar-gospel-drill/dakar-gospel-drill-1-cover",
        "sections": [
            {"title": "Clip", "kind": "videos", "items": [
                ("dakar-gospel-drill/dakar-gospel-drill-1", "horizontal", "Andrew 3x7 — Dakar Gospel Drill #1")]},
        ],
    },
    {
        "slug": "tsalach", "name": "TSALACH", "cat": "branding", "size": "sm",
        "tagline": "Un monogramme, trois univers de marque.",
        "collab": "Logo & système de marque",
        "roles": ["Logo", "Monogramme", "Système de marque"],
        "cover": "tsalach/tsalach-01",
        "sections": [
            {"title": "Identité", "kind": "images",
             "items": [f"tsalach/tsalach-0{i}" for i in range(1, 6)]},
        ],
    },
    {
        "slug": "affiches", "name": "AFFICHES", "cat": "graphic", "size": "sm",
        "subtitle": "Mims · Partners Invest",
        "tagline": "Une sélection d'affiches pour différentes marques.",
        "collab": "Affiches pour les réseaux sociaux",
        "roles": ["Conception graphique", "Affiches"],
        "cover": "affiches/mims-01",
        "sections": [
            {"title": "Mims — restaurant & pâtisserie, Dakar", "kind": "images",
             "items": ["affiches/mims-01"]},
            {"title": "Partners Invest — investissement immobilier, Paris / Dakar", "kind": "images",
             "items": [f"affiches/partners-invest-0{i}" for i in range(1, 5)]},
        ],
    },
    {
        "slug": "kyzito", "name": "KYZITO", "cat": "digital", "size": "sm",
        "type_cover": {"big": "83K", "small": "vues sur 6 vidéos", "tone": "dark"},
        "tagline": "Une semaine, 800 abonnés.",
        "sector": "Hôtellerie",
        "collab": "Community management & création de contenu TikTok",
        "intro": "Des vidéos pour présenter l'hôtel, tournées en wolof afin de toucher un public "
                 "qui parle majoritairement la langue nationale.",
        "roles": ["Community management TikTok", "Création de contenu"],
        "results": [
            {"value": "2 400 → 3 400", "label": "abonnés TikTok environ, pendant la période de gestion"},
            {"value": "≈ +800", "label": "abonnés en une semaine environ"},
            {"value": "≈ 83K", "label": "vues cumulées sur six vidéos (19K, 18K, 17K, 13K, 11K, 5K)"},
        ],
        "results_note": "Résultats observés pendant ma période de gestion du compte.",
        "sections": [
            {"title": "Vidéo", "kind": "videos", "items": [
                ("kyzito/kyzito-video-01", "vertical", "Présentation de l'hôtel — en wolof")]},
        ],
        "missing": ["Les autres vidéos TikTok (MP4, 9:16)",
                    "Captures de statistiques TikTok (abonnés, vues)"],
    },
    {
        "slug": "eden-pears", "name": "EDEN PEARS", "cat": "video", "size": "sm",
        "tagline": "Des sacs en perles, mis en scène.",
        "sector": "Sacs en perles",
        "collab": "Vidéos et visuels produits",
        "roles": ["Réalisation", "Mise en scène des produits", "Cadrages", "Montage",
                  "Contenus publicitaires"],
        "intro": "Mettre en valeur les sacs : poses, cadrages et fond neutre "
                 "pour laisser toute la place aux couleurs et aux textures des sacs.",
        "cover": "eden-pears/eden-pears-video-01-poster",
        "sections": [
            {"title": "Vidéo", "kind": "videos", "items": [
                ("eden-pears/eden-pears-video-01", "vertical", "Vidéo produit — Eden Pears")]},
            {"title": "Visuels", "kind": "images",
             "items": [f"eden-pears/eden-pears-0{i}" for i in range(1, 4)]},
        ],
        "missing": ["Les autres vidéos des sacs (MP4, 9:16)"],
    },
    {
        "slug": "vero-market", "name": "VERO MARKET", "cat": "branding", "size": "sm",
        "tagline": "Le « r » devient poignée de chariot.",
        "collab": "Identité de marque",
        "roles": ["Logo", "Identité de marque"],
        "cover": "vero-market/vero-02",
        "sections": [
            {"title": "Identité", "kind": "images",
             "items": [f"vero-market/vero-0{i}" for i in range(1, 5)]},
        ],
    },
    {
        "slug": "bloomies", "name": "BLOOMIES", "cat": "video", "size": "sm",
        "subtitle": "Somone",
        "tagline": "Un événement, une marque en mouvement.",
        "sector": "Événementiel — club de femmes",
        "collab": "Couverture audiovisuelle d'événement, avec Chambre 69",
        "roles": ["Couverture audiovisuelle", "Mise en valeur de la marque Chambre 69"],
        "intro": "Couverture audiovisuelle d'un événement du club de femmes Bloomies à Somone, "
                 "auquel Chambre 69 était associée à travers ses tenues. Environ trois vidéos ont été "
                 "tournées ; j'ai fait le choix de m'en tenir à cette sélection pour la livraison.",
        "cover": "bloomies/bloomies-somone-01-poster",
        "sections": [
            {"title": "Vidéo", "kind": "videos", "items": [
                ("bloomies/bloomies-somone-01", "vertical", "Bloomies — Somone")]},
        ],
    },
    {
        "slug": "no-limit", "name": "NO LIMIT", "cat": "branding", "size": "sm",
        "tagline": "Un système qui tient sur textile comme sur écran.",
        "sector": "Sport",
        "collab": "Identité visuelle",
        "roles": ["Logo", "Identité visuelle"],
        "cover": "no-limit/nolimit-01",
        "sections": [
            {"title": "Vidéo", "kind": "videos", "items": [
                ("no-limit/nolimit-video-01", "vertical", "Vidéo — No Limit")]},
            {"title": "Identité", "kind": "images",
             "items": [f"no-limit/nolimit-0{i}" for i in range(1, 5)]},
        ],
    },
    {
        "slug": "jeunes-femmes-de-valeurs", "name": "JEUNES FEMMES DE VALEURS", "cat": "digital",
        "size": "sm",
        "tagline": "Du contenu qui fédère, semaine après semaine.",
        "collab": "Community management",
        "roles": ["Community management", "Création de visuels"],
        "cover": "jeunes-femmes-de-valeurs/jfv-02",
        "sections": [
            {"title": "Publications", "kind": "images",
             "items": [f"jeunes-femmes-de-valeurs/jfv-0{i}" for i in range(1, 5)]},
        ],
    },
    {
        "slug": "cmd", "name": "CMD", "cat": "branding", "size": "sm",
        "tagline": "Une marketplace WhatsApp pensée de zéro.",
        "collab": "Identité de marque & UI",
        "roles": ["Identité de marque", "UI", "Vidéo de présentation"],
        "cover": "cmd/cmd-video-lancement-poster",
        "sections": [
            {"title": "Vidéo de lancement", "kind": "videos", "items": [
                ("cmd/cmd-video-lancement", "horizontal", "Présentation de l'application CMD")]},
            {"title": "Identité & visuels", "kind": "images",
             "items": [f"cmd/cmd-0{i}" for i in range(1, 5)]},
        ],
    },
    {
        "slug": "bara-christ", "name": "BARA CHRIST", "cat": "graphic", "size": "sm",
        "href": "church.html",  # page existante conservée
        "tagline": "Ministère & église",
        "cover": "bara-christ/bara-christ-cover",
    },
]

ARCHIVES = [f"archives/archive-0{i}" for i in (1, 4, 5, 6)]
