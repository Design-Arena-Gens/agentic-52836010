from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import random
from datetime import datetime

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ContentCard(BaseModel):
    id: str
    title: str
    description: str
    category: str
    imageUrl: str
    url: Optional[str] = None
    tags: List[str] = []

class ChatMessage(BaseModel):
    message: str
    preferences: Optional[dict] = None

class SwipeAction(BaseModel):
    cardId: str
    action: str

content_database = [
    {
        "id": "1",
        "title": "The Future of AI in Healthcare",
        "description": "Exploring how artificial intelligence is revolutionizing medical diagnosis and patient care.",
        "category": "Technology",
        "imageUrl": "https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?w=800",
        "url": "https://example.com/ai-healthcare",
        "tags": ["AI", "Healthcare", "Innovation"]
    },
    {
        "id": "2",
        "title": "Sustainable Living: 10 Easy Steps",
        "description": "Simple changes you can make today to reduce your environmental impact.",
        "category": "Lifestyle",
        "imageUrl": "https://images.unsplash.com/photo-1542601906990-b4d3fb778b09?w=800",
        "url": "https://example.com/sustainable-living",
        "tags": ["Sustainability", "Environment", "Lifestyle"]
    },
    {
        "id": "3",
        "title": "Mastering Python for Data Science",
        "description": "A comprehensive guide to using Python libraries for data analysis and visualization.",
        "category": "Education",
        "imageUrl": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=800",
        "url": "https://example.com/python-data-science",
        "tags": ["Python", "Data Science", "Programming"]
    },
    {
        "id": "4",
        "title": "The Art of Minimalist Design",
        "description": "Understanding the principles of minimalism in modern design and architecture.",
        "category": "Design",
        "imageUrl": "https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?w=800",
        "url": "https://example.com/minimalist-design",
        "tags": ["Design", "Minimalism", "Architecture"]
    },
    {
        "id": "5",
        "title": "Exploring the Mediterranean Diet",
        "description": "Health benefits and delicious recipes from the Mediterranean region.",
        "category": "Food",
        "imageUrl": "https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?w=800",
        "url": "https://example.com/mediterranean-diet",
        "tags": ["Food", "Health", "Nutrition"]
    },
    {
        "id": "6",
        "title": "Remote Work Best Practices",
        "description": "Tips and tools for staying productive while working from home.",
        "category": "Business",
        "imageUrl": "https://images.unsplash.com/photo-1587825140708-dfaf72ae4b04?w=800",
        "url": "https://example.com/remote-work",
        "tags": ["Remote Work", "Productivity", "Business"]
    },
    {
        "id": "7",
        "title": "Introduction to Quantum Computing",
        "description": "Breaking down the complex world of quantum mechanics and computing.",
        "category": "Technology",
        "imageUrl": "https://images.unsplash.com/photo-1635070041078-e363dbe005cb?w=800",
        "url": "https://example.com/quantum-computing",
        "tags": ["Quantum", "Computing", "Science"]
    },
    {
        "id": "8",
        "title": "Mindfulness and Mental Health",
        "description": "Practical techniques for reducing stress and improving well-being.",
        "category": "Health",
        "imageUrl": "https://images.unsplash.com/photo-1506126613408-eca07ce68773?w=800",
        "url": "https://example.com/mindfulness",
        "tags": ["Mental Health", "Mindfulness", "Wellness"]
    },
    {
        "id": "9",
        "title": "The Rise of Electric Vehicles",
        "description": "How EVs are changing the automotive industry and reducing emissions.",
        "category": "Technology",
        "imageUrl": "https://images.unsplash.com/photo-1593941707882-a5bba14938c7?w=800",
        "url": "https://example.com/electric-vehicles",
        "tags": ["EV", "Technology", "Sustainability"]
    },
    {
        "id": "10",
        "title": "Photography Tips for Beginners",
        "description": "Essential techniques to improve your photography skills.",
        "category": "Arts",
        "imageUrl": "https://images.unsplash.com/photo-1452587925148-ce544e77e70d?w=800",
        "url": "https://example.com/photography-tips",
        "tags": ["Photography", "Arts", "Tutorial"]
    },
    {
        "id": "11",
        "title": "Blockchain Beyond Cryptocurrency",
        "description": "Real-world applications of blockchain technology in various industries.",
        "category": "Technology",
        "imageUrl": "https://images.unsplash.com/photo-1639762681485-074b7f938ba0?w=800",
        "url": "https://example.com/blockchain",
        "tags": ["Blockchain", "Technology", "Innovation"]
    },
    {
        "id": "12",
        "title": "Urban Gardening Guide",
        "description": "Growing your own food in small spaces and city environments.",
        "category": "Lifestyle",
        "imageUrl": "https://images.unsplash.com/photo-1466692476868-aef1dfb1e735?w=800",
        "url": "https://example.com/urban-gardening",
        "tags": ["Gardening", "Urban", "Sustainability"]
    },
    {
        "id": "13",
        "title": "The Science of Sleep",
        "description": "Understanding sleep cycles and how to improve your rest quality.",
        "category": "Health",
        "imageUrl": "https://images.unsplash.com/photo-1541781774459-bb2af2f05b55?w=800",
        "url": "https://example.com/sleep-science",
        "tags": ["Sleep", "Health", "Science"]
    },
    {
        "id": "14",
        "title": "Machine Learning Fundamentals",
        "description": "A beginner's guide to understanding ML algorithms and applications.",
        "category": "Education",
        "imageUrl": "https://images.unsplash.com/photo-1555949963-aa79dcee981c?w=800",
        "url": "https://example.com/machine-learning",
        "tags": ["Machine Learning", "AI", "Education"]
    },
    {
        "id": "15",
        "title": "Travel Hacking 101",
        "description": "How to travel the world on a budget using points and miles.",
        "category": "Travel",
        "imageUrl": "https://images.unsplash.com/photo-1488646953014-85cb44e25828?w=800",
        "url": "https://example.com/travel-hacking",
        "tags": ["Travel", "Budget", "Tips"]
    }
]

user_preferences = {}
user_swipes = {}

@app.get("/healthz")
async def healthz():
    return {"status": "ok"}

@app.post("/api/chat")
async def chat(message: ChatMessage):
    user_message = message.message.lower()
    
    categories = set()
    tags = set()
    
    if "technology" in user_message or "tech" in user_message or "ai" in user_message:
        categories.add("Technology")
        tags.update(["AI", "Technology", "Innovation"])
    if "health" in user_message or "wellness" in user_message or "fitness" in user_message:
        categories.add("Health")
        tags.update(["Health", "Wellness", "Mental Health"])
    if "design" in user_message or "art" in user_message:
        categories.add("Design")
        categories.add("Arts")
        tags.update(["Design", "Arts"])
    if "food" in user_message or "cooking" in user_message or "recipe" in user_message:
        categories.add("Food")
        tags.update(["Food", "Nutrition"])
    if "business" in user_message or "work" in user_message or "productivity" in user_message:
        categories.add("Business")
        tags.update(["Business", "Productivity"])
    if "education" in user_message or "learning" in user_message or "tutorial" in user_message:
        categories.add("Education")
        tags.update(["Education", "Tutorial"])
    if "lifestyle" in user_message or "living" in user_message:
        categories.add("Lifestyle")
        tags.update(["Lifestyle"])
    if "travel" in user_message:
        categories.add("Travel")
        tags.update(["Travel"])
    
    if not categories:
        categories = {"Technology", "Health", "Lifestyle"}
        tags = {"Innovation", "Wellness", "Lifestyle"}
    
    filtered_content = [
        card for card in content_database
        if card["category"] in categories or any(tag in card["tags"] for tag in tags)
    ]
    
    if not filtered_content:
        filtered_content = random.sample(content_database, min(5, len(content_database)))
    
    response_text = f"I found {len(filtered_content)} pieces of content that match your interests! Start swiping to discover more."
    
    return {
        "response": response_text,
        "cards": filtered_content[:10],
        "preferences": {
            "categories": list(categories),
            "tags": list(tags)
        }
    }

@app.get("/api/cards")
async def get_cards(category: Optional[str] = None, limit: int = 10):
    if category:
        filtered = [card for card in content_database if card["category"] == category]
        return random.sample(filtered, min(limit, len(filtered)))
    return random.sample(content_database, min(limit, len(content_database)))

@app.post("/api/swipe")
async def swipe(action: SwipeAction):
    if action.cardId not in user_swipes:
        user_swipes[action.cardId] = []
    
    user_swipes[action.cardId].append({
        "action": action.action,
        "timestamp": datetime.now().isoformat()
    })
    
    card = next((c for c in content_database if c["id"] == action.cardId), None)
    
    if action.action == "like":
        return {
            "message": "Content saved to your collection!",
            "card": card
        }
    elif action.action == "dislike":
        return {
            "message": "Thanks for the feedback!",
            "card": card
        }
    else:
        return {
            "message": "Action recorded",
            "card": card
        }

@app.get("/api/liked")
async def get_liked_cards():
    liked_card_ids = [card_id for card_id, swipes in user_swipes.items() 
                      if any(s["action"] == "like" for s in swipes)]
    liked_cards = [card for card in content_database if card["id"] in liked_card_ids]
    return liked_cards

@app.get("/api/categories")
async def get_categories():
    categories = list(set(card["category"] for card in content_database))
    return {"categories": categories}
