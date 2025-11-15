import os
import yaml
from dotenv import load_dotenv
load_dotenv()

_PROMPTS = None

class Config:
    #Configurations
    API_KEY = os.getenv("GOOGLE_API_KEY")
    MODEL_NAME = os.getenv("MODEL_NAME")

    #Prompt management
    def load_prompts(self,path=None):
        global _PROMPTS
        if _PROMPTS is None:
            path = path or os.path.join(os.path.dirname(__file__), "prompts.yaml")
            with open(path, "r", encoding="utf-8") as f:
                _PROMPTS = yaml.safe_load(f).get("prompts", {})
        return _PROMPTS

    def get_prompt(self,name: str, **kwargs) -> str:
        prompts = self.load_prompts()
        template = prompts.get(name, "")
        return template.format(**kwargs)



#Gloabal configuration instance
config = Config()