import time 
import groq 
from config import API_KEY, MODEL, MAX_RETRIES, TIMEOUT  
from logger import logger  

client = groq.Client(api_key=API_KEY,timeout=TIMEOUT)


def call_llm(messages: list, response_format=None) -> str:
    """ Central function to handle all retries and backoff."""
    
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            logger.info(f"LLM request attempt {attempt}")
            
            kwargs = {
                "model": MODEL,
                "messages": messages,
                "temperature": 0
            }
            if response_format:
                kwargs["response_format"] = response_format
                
            response = client.chat.completions.create(**kwargs)
            logger.info("LLM request successful")
            return response.choices[0].message.content.strip()

        except Exception as e:
            logger.error(f"LLM request failed: {e}")
            
            if attempt == MAX_RETRIES:
                logger.error("Maximum retry limit reached!")
                raise RuntimeError(f"LLM failed after {MAX_RETRIES} attempts. Reason: {e}")
            
            wait_time = attempt * 2
            logger.info(f"Retrying in {wait_time} seconds...")
            time.sleep(wait_time)

