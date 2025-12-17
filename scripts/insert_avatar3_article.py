#!/usr/bin/env python3
"""
Script pour insérer l'article de critique d'Avatar 3 dans la base de données
"""

import sys
import os
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'backend'))

import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import uuid
from datetime import datetime, timezone

# Load environment variables
backend_dir = Path(__file__).parent.parent / 'backend'
load_dotenv(backend_dir / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
db_name = os.environ['DB_NAME']


async def insert_avatar3_article():
    """Insérer l'article Avatar 3 dans la base de données"""
    
    client = AsyncIOMotorClient(mongo_url)
    db = client[db_name]
    
    # Article Avatar 3 - Critique complète (1200 mots)
    article = {
        "id": str(uuid.uuid4()),
        "titre": "Avatar 3 : Le Feu et la Cendre - Une épopée visuelle qui repousse les limites du cinéma",
        "slug": "avatar-3-critique",
        "meta_description": "Critique complète d'Avatar 3, le nouveau chef-d'œuvre de James Cameron. Découvrez notre analyse sans spoiler du film le plus attendu de l'année.",
        "auteur": "Sophie Dubois",
        "date_publication": datetime.now(timezone.utc).isoformat(),
        "image_principale": "https://images.unsplash.com/photo-1536440136628-849c177e76a1?w=1200&q=80",
        "categories": ["Science-Fiction", "Blockbuster", "James Cameron"],
        "tags": [
            "Avatar 3",
            "James Cameron",
            "critique Avatar 3",
            "avis Avatar 3",
            "Avatar 3 film",
            "science-fiction",
            "Pandora",
            "effets spéciaux"
        ],
        "introduction": """Après avoir révolutionné le cinéma en 2009 avec Avatar, puis consolidé son univers avec La Voie de l'eau en 2022, James Cameron revient avec Avatar 3 : Le Feu et la Cendre, le troisième volet de sa saga épique sur Pandora. Ce nouveau chapitre s'annonce comme l'un des films les plus attendus de l'année, promettant de poursuivre l'exploration de ce monde fascinant tout en élevant encore les standards techniques du septième art.

Faut-il succomber une nouvelle fois à l'appel de Pandora ? Cette critique sans spoiler vous aidera à décider si Avatar 3 mérite votre déplacement en salle.""",
        "sections": [
            {
                "title": "Rappel : La saga Avatar jusqu'ici",
                "content": """Pour comprendre l'ampleur d'Avatar 3, il convient de rappeler le chemin parcouru. En 2009, Avatar a marqué l'histoire du cinéma en devenant le film le plus rentable de tous les temps, tout en imposant la 3D comme standard de l'expérience cinématographique moderne. Le récit de Jake Sully, ancien marine devenu Na'vi, et sa lutte aux côtés du peuple de Pandora contre l'exploitation humaine, a touché le cœur de millions de spectateurs.

Avatar : La Voie de l'eau, sorti treize ans plus tard, a enrichi cet univers en explorant les océans de Pandora et en développant la famille Sully. Ce second opus a démontré que la saga conservait tout son pouvoir d'attraction malgré le temps écoulé.

Avatar 3 s'inscrit donc dans cette continuité narrative ambitieuse, promettant d'explorer de nouvelles régions de Pandora tout en approfondissant les enjeux de cette guerre entre deux mondes."""
            },
            {
                "title": "Analyse du scénario : sans spoilers",
                "content": """Avatar 3 poursuit l'histoire là où La Voie de l'eau s'était arrêtée, mais avec une montée en puissance significative des enjeux. Sans révéler les détails de l'intrigue, on peut affirmer que James Cameron aborde des thématiques plus sombres et complexes que dans les précédents volets.

Le scénario explore notamment les notions de sacrifice, de transmission et d'héritage. La famille Sully doit faire face à de nouveaux défis qui mettent à l'épreuve leurs liens. Cameron introduit également de nouvelles tribus Na'vi aux cultures distinctes, enrichissant considérablement la mythologie de Pandora.

La continuité narrative est parfaitement maîtrisée. Le film s'appuie intelligemment sur les fondations posées par les deux premiers opus sans jamais s'y enfermer. Les nouveaux spectateurs pourraient se sentir légèrement perdus, mais l'essentiel reste accessible à tous."""
            },
            {
                "title": "Réalisation et mise en scène de James Cameron",
                "content": """À 70 ans passés, James Cameron démontre une fois de plus qu'il reste l'un des cinéastes les plus ambitieux de sa génération. Sa mise en scène dans Avatar 3 témoigne d'une maîtrise absolue du langage cinématographique et des technologies de pointe.

Les innovations techniques sont au rendez-vous. Cameron et son équipe ont développé de nouvelles méthodes de capture de mouvement permettant des expressions faciales encore plus nuancées. Le réalisateur exploite également des techniques d'éclairage révolutionnaires qui donnent à Pandora une profondeur visuelle inégalée.

Comparé aux opus précédents, Avatar 3 se distingue par un rythme plus soutenu et des séquences d'action plus nombreuses, sans pour autant sacrifier les moments de contemplation qui font le charme de la saga. Cameron sait alterner entre spectacle grandiose et intimité émotionnelle avec une fluidité remarquable."""
            },
            {
                "title": "Univers, décors et effets visuels",
                "content": """C'est sans doute là que Avatar 3 brille le plus intensément. L'expansion de l'univers de Pandora est tout simplement stupéfiante. Le film nous emmène dans des régions volcaniques spectaculaires, créant un contraste saisissant avec les forêts luxuriantes et les océans turquoise des précédents volets.

L'immersion atteint des sommets inégalés. Chaque plan semble avoir été ciselé avec un soin méticuleux. La faune et la flore de ces nouvelles zones géographiques témoignent d'une imagination débordante et d'une cohérence écologique impressionnante.

Sur le plan technologique, Avatar 3 repousse encore les limites du possible. Les effets spéciaux atteignent un tel niveau de photoréalisme qu'on en oublie parfois qu'il s'agit d'images de synthèse. La capture de mouvement sous-marine introduite dans le deuxième film est ici perfectionnée et étendue à des environnements extrêmes.

Pour apprécier pleinement cette prouesse technique, la salle IMAX 3D reste l'expérience recommandée."""
            },
            {
                "title": "Personnages et performances",
                "content": """Sam Worthington et Zoe Saldana reprennent leurs rôles de Jake et Neytiri avec une maturité évidente. Leurs personnages ont évolué, marqués par les épreuves, et les acteurs transmettent cette profondeur avec conviction.

Les enfants Sully, qui jouaient déjà un rôle central dans le deuxième film, gagnent encore en importance. Leur évolution émotionnelle constitue l'un des fils rouges du récit, et les jeunes acteurs s'en sortent admirablement.

Côté nouveaux personnages, Avatar 3 introduit des figures marquantes issues des tribus du feu. Sans révéler leur identité, ces ajouts apportent une dynamique fraîche et des perspectives inédites sur la culture Na'vi. Leurs interactions avec les protagonistes établis génèrent des moments parmi les plus mémorables du film."""
            },
            {
                "title": "Points forts du film",
                "content": """Avatar 3 excelle sur plusieurs aspects :

Les prouesses visuelles sont indéniables. Chaque séquence offre un spectacle pour les yeux qui justifie à lui seul le déplacement en salle.

L'enrichissement de l'univers de Pandora est substantiel. Les nouvelles régions explorées et les cultures découvertes donnent une profondeur considérable à ce monde fictif.

L'équilibre entre action et émotion est bien dosé. Cameron ne tombe jamais dans le pur spectacle gratuit et maintient un cœur émotionnel fort tout au long du récit.

Le message écologique, omniprésent sans être pesant, résonne avec une pertinence renouvelée dans notre contexte climatique actuel."""
            },
            {
                "title": "Points faibles et limites",
                "content": """Malgré ses nombreuses qualités, Avatar 3 n'échappe pas à certaines critiques.

La durée du film, qui dépasse les trois heures, pourra en rebuter certains. Bien que le rythme soit globalement bien géré, quelques longueurs se font sentir, notamment dans l'acte central.

Certains dialogues manquent de subtilité. Cameron a toujours privilégié la clarté à l'ambiguïté, ce qui peut donner lieu à des échanges parfois trop explicites.

Les antagonistes humains, bien que menaçants, restent relativement unidimensionnels. On aurait apprécié davantage de nuances dans leur caractérisation.

Enfin, pour ceux qui recherchent une narration complexe et subversive, Avatar 3 reste dans une structure relativement classique d'épopée familiale."""
            },
            {
                "title": "Avatar 3 vaut-il le coup ?",
                "content": """La réponse dépend largement de vos attentes et de votre rapport à la saga.

Si vous avez aimé les deux premiers films, Avatar 3 vous comblera sans aucun doute. Il offre exactement ce qu'on attend d'un Avatar : du spectacle visuel grandiose, de l'émotion sincère, et une immersion totale dans un monde fascinant.

Pour les amateurs de cinéma spectaculaire, c'est un incontournable. Peu de films peuvent rivaliser avec l'ambition technique et artistique de cette production.

Les spectateurs plus sensibles aux aspects narratifs et à la profondeur psychologique des personnages pourraient trouver le film inégal, même s'il reste largement au-dessus de la moyenne des blockbusters actuels.

Quant aux sceptiques de la saga, Avatar 3 ne les convertira probablement pas. Le film assume pleinement son identité et ne cherche pas à séduire ceux qui n'ont jamais accroché à cet univers."""
            }
        ],
        "conclusion": """Avatar 3 : Le Feu et la Cendre confirme que James Cameron reste un maître incontesté du cinéma spectaculaire. Ce troisième volet enrichit considérablement l'univers de Pandora, offre des prouesses techniques époustouflantes, et maintient le cap émotionnel qui fait le cœur de cette saga.

Malgré quelques faiblesses narratives et une durée conséquente, le film s'impose comme un événement cinématographique majeur. L'expérience en salle, particulièrement en IMAX 3D, révèle toute la puissance du travail accompli par Cameron et ses équipes.

Pour les fans de la saga, c'est un rendez-vous à ne pas manquer. Pour les autres, c'est l'occasion de découvrir ou redécouvrir pourquoi Avatar continue de fasciner des millions de spectateurs à travers le monde. Avec deux autres films déjà en préparation, la saga Cameron n'a manifestement pas fini de nous faire voyager sur Pandora."""
    }
    
    # Check if article already exists
    existing = await db.articles.find_one({"slug": article["slug"]})
    if existing:
        print(f"⚠️  L'article '{article['titre']}' existe déjà.")
        print(f"Suppression de l'ancien article...")
        await db.articles.delete_one({"slug": article["slug"]})
    
    # Insert article
    result = await db.articles.insert_one(article)
    print(f"✅ Article inséré avec succès!")
    print(f"   ID: {article['id']}")
    print(f"   Titre: {article['titre']}")
    print(f"   Slug: {article['slug']}")
    print(f"   URL: /critique/{article['slug']}")
    
    client.close()


if __name__ == "__main__":
    asyncio.run(insert_avatar3_article())
