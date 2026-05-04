from ibm_watson_machine_learning.foundation_models import Model
from ibm_watson_machine_learning.metanames import GenTextParamsMetaNames as GenParams
from config.settings import settings

class WatsonxService:
    def __init__(self):
        self.credentials = {
            "url": settings.watsonx_url,
            "apikey": settings.watsonx_api_key
        }
        self.project_id = settings.watsonx_project_id
        self.model_id = settings.watsonx_model
    
    async def generate(self, prompt: str, max_tokens: int = None) -> str:
        """Generate text using watsonx.ai"""
        if max_tokens is None:
            max_tokens = settings.watsonx_max_tokens
            
        model = Model(
            model_id=self.model_id,
            params={
                GenParams.MAX_NEW_TOKENS: max_tokens,
                GenParams.TEMPERATURE: settings.watsonx_temperature,
                GenParams.TOP_P: settings.watsonx_top_p,
                GenParams.TOP_K: settings.watsonx_top_k,
            },
            credentials=self.credentials,
            project_id=self.project_id
        )
        
        response = model.generate_text(prompt)
        return response.strip()

# Made with Bob
