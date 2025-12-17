from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
import uuid
from datetime import datetime, timezone


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Models for Articles
class ArticleSection(BaseModel):
    title: str
    content: str

class Article(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    titre: str
    slug: str
    meta_description: str
    auteur: str
    date_publication: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    image_principale: Optional[str] = None
    introduction: str
    sections: List[ArticleSection]
    conclusion: str
    categories: List[str] = Field(default_factory=list)
    tags: List[str] = Field(default_factory=list)

class ArticleCreate(BaseModel):
    titre: str
    slug: str
    meta_description: str
    auteur: str
    image_principale: Optional[str] = None
    introduction: str
    sections: List[ArticleSection]
    conclusion: str
    categories: List[str] = Field(default_factory=list)
    tags: List[str] = Field(default_factory=list)

class ArticleSummary(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str
    titre: str
    slug: str
    meta_description: str
    auteur: str
    date_publication: datetime
    image_principale: Optional[str] = None
    categories: List[str]


# Article Routes
@api_router.post("/articles", response_model=Article)
async def create_article(article_input: ArticleCreate):
    """Créer un nouvel article"""
    article_dict = article_input.model_dump()
    article_obj = Article(**article_dict)
    
    # Convert to dict and serialize datetime
    doc = article_obj.model_dump()
    doc['date_publication'] = doc['date_publication'].isoformat()
    
    _ = await db.articles.insert_one(doc)
    return article_obj

@api_router.get("/articles", response_model=List[ArticleSummary])
async def get_articles():
    """Récupérer la liste de tous les articles (résumé)"""
    articles = await db.articles.find({}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime
    for article in articles:
        if isinstance(article['date_publication'], str):
            article['date_publication'] = datetime.fromisoformat(article['date_publication'])
    
    # Return only summary fields
    summaries = [
        ArticleSummary(
            id=a['id'],
            titre=a['titre'],
            slug=a['slug'],
            meta_description=a['meta_description'],
            auteur=a['auteur'],
            date_publication=a['date_publication'],
            image_principale=a.get('image_principale'),
            categories=a.get('categories', [])
        )
        for a in articles
    ]
    
    return summaries

@api_router.get("/articles/{slug}", response_model=Article)
async def get_article_by_slug(slug: str):
    """Récupérer un article par son slug"""
    article = await db.articles.find_one({"slug": slug}, {"_id": 0})
    
    if not article:
        raise HTTPException(status_code=404, detail="Article non trouvé")
    
    # Convert ISO string timestamp back to datetime
    if isinstance(article['date_publication'], str):
        article['date_publication'] = datetime.fromisoformat(article['date_publication'])
    
    return Article(**article)

# Legacy status routes (kept for compatibility)
class StatusCheck(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class StatusCheckCreate(BaseModel):
    client_name: str

@api_router.get("/")
async def root():
    return {"message": "Bienvenue sur le site de critiques cinéma"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.model_dump()
    status_obj = StatusCheck(**status_dict)
    
    doc = status_obj.model_dump()
    doc['timestamp'] = doc['timestamp'].isoformat()
    
    _ = await db.status_checks.insert_one(doc)
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    status_checks = await db.status_checks.find({}, {"_id": 0}).to_list(1000)
    
    for check in status_checks:
        if isinstance(check['timestamp'], str):
            check['timestamp'] = datetime.fromisoformat(check['timestamp'])
    
    return status_checks

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()