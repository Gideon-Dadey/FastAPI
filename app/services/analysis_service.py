import random
from typing import Dict, Any

class AnalysisService:
    @staticmethod
    async def analyze_image(image_id: str) -> Dict[str, Any]:
        skin_types = ["Oily", "Dry", "Combination", "Normal", "Sensitive"]
        potential_issues = ["Hyperpigmentation", "Acne", "Fine lines", "Redness", "Dark circles"]
        
        # We're just returning mock data here for the demonstration.
        return {
            "image_id": image_id,
            "skin_type": random.choice(skin_types),
            "issues": random.sample(potential_issues, k=random.randint(0, 2)),
            "confidence": round(random.uniform(0.75, 0.99), 2),
            "recommendation": "Maintain a consistent cleansing routine and use SPF daily."
        }

analysis_service = AnalysisService()
