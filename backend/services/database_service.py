from cloudant.client import Cloudant
from cloudant.error import CloudantException
from config.settings import settings
from models.session import VivaSession
from typing import Optional
import json

class DatabaseService:
    def __init__(self):
        self.client = None
        self.connect()
    
    def connect(self):
        """Connect to Cloudant"""
        self.client = Cloudant.iam(
            settings.cloudant_username,
            settings.cloudant_api_key,
            connect=True,
            url=settings.cloudant_url
        )
    
    async def save_session(self, session: VivaSession) -> bool:
        """Save or update a viva session"""
        try:
            db = self.client[settings.cloudant_db_sessions]
            doc = session.model_dump(mode='json')
            doc['_id'] = session.session_id
            
            # Check if document exists
            if session.session_id in db:
                existing = db[session.session_id]
                doc['_rev'] = existing['_rev']
            
            db.create_document(doc)
            return True
        except CloudantException as e:
            print(f"Error saving session: {e}")
            return False
    
    async def get_session(self, session_id: str) -> Optional[VivaSession]:
        """Retrieve a viva session"""
        try:
            db = self.client[settings.cloudant_db_sessions]
            doc = db[session_id]
            return VivaSession(**doc)
        except CloudantException:
            return None
    
    def disconnect(self):
        """Disconnect from Cloudant"""
        if self.client:
            self.client.disconnect()

# Made with Bob
