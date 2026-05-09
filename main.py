from utils.logger import logger
from ats_engine.ats import calculate_ats_score

logger.info("Zecpath AI System Started")

skills = ["Python", "React", "FastAPI"]

score = calculate_ats_score(skills)

print(f"ATS Score: {score}")