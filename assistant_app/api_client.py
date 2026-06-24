import sys
import logging
import requests
from datetime import datetime
from typing import Dict, Any

from config import N8N_WEBHOOK_URL, WEBHOOK_TIMEOUT

# Setup logger for stdout
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger("api_client")

def send_message_to_webhook(message: str, session_id: str) -> Dict[str, Any]:
    """
    Sends a message to the n8n webhook and returns a parsed dictionary response.
    
    Returns:
        Dict: {
            "success": bool,
            "reply": str,       # The assistant's text response (if success=True)
            "error_msg": str    # The user-friendly error message (if success=False)
        }
    """
    if not message.strip():
        return {
            "success": False,
            "error_msg": "Cannot send empty message."
        }
        
    payload = {
        "message": message,
        "session_id": session_id,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }
    
    logger.info(f"Sending payload to webhook: {payload} (URL: {N8N_WEBHOOK_URL})")
    
    try:
        response = requests.post(
            N8N_WEBHOOK_URL,
            json=payload,
            timeout=WEBHOOK_TIMEOUT
        )
        
        # Log status code
        logger.info(f"Received status code: {response.status_code}")
        
        # Check HTTP status
        response.raise_for_status()
        
    except requests.exceptions.Timeout as e:
        logger.error(f"Request timed out after {WEBHOOK_TIMEOUT}s: {e}")
        return {
            "success": False,
            "error_msg": "I'm having trouble connecting right now — the request timed out. Please try again in a moment."
        }
    except requests.exceptions.ConnectionError as e:
        logger.error(f"Connection error occurred: {e}")
        return {
            "success": False,
            "error_msg": "I'm having trouble connecting right now — connection failed. Please check your internet connection or backend status."
        }
    except requests.exceptions.HTTPError as e:
        logger.error(f"HTTP error occurred (Status {response.status_code}): {e}")
        return {
            "success": False,
            "error_msg": f"I'm having trouble connecting right now — received an error (Status {response.status_code}). Please try again."
        }
    except Exception as e:
        logger.error(f"Unexpected exception during requests.post: {e}", exc_info=True)
        return {
            "success": False,
            "error_msg": "I'm having trouble connecting right now — an unexpected error occurred. Please try again."
        }
        
    # Parse JSON defensively
    try:
        response_data = response.json()
        logger.info(f"Successfully parsed JSON response: {response_data}")
    except ValueError as e:
        logger.error(f"Failed to parse JSON response. Raw content: {response.text[:500]}")
        # Try if response text is a raw string that could be treated as the reply
        if response.text.strip():
            return {
                "success": True,
                "reply": response.text.strip()
            }
        return {
            "success": False,
            "error_msg": "I received an invalid response format from the server. Please try again."
        }
        
    # Extract reply/output text from the parsed JSON structure
    return extract_text_from_response(response_data)

def extract_text_from_response(data: Any) -> Dict[str, Any]:
    """
    Defensively extracts the assistant's reply from n8n response data.
    n8n can return dict, list of dicts, or other formats depending on workflow nodes.
    """
    # If it is a list, try taking the first element
    if isinstance(data, list):
        if len(data) > 0:
            return extract_text_from_response(data[0])
        else:
            return {
                "success": False,
                "error_msg": "The assistant returned an empty response list."
            }
            
    if isinstance(data, dict):
        # Check common key variants in order of priority
        keys_to_try = [
            "reply", "output", "text", "response", "message", 
            "content", "result", "data", "msg", "value"
        ]
        for key in keys_to_try:
            val = data.get(key)
            if val is not None and isinstance(val, str) and val.strip():
                return {
                    "success": True,
                    "reply": val.strip()
                }
            # Handle if the nested value is a dict or list that might have the text
            if val is not None and isinstance(val, (dict, list)):
                nested_res = extract_text_from_response(val)
                if nested_res["success"]:
                    return nested_res
        
        # If no common string key matches but we have a text representation, fallback
        if len(data) == 1:
            val = list(data.values())[0]
            if isinstance(val, str) and val.strip():
                return {
                    "success": True,
                    "reply": val.strip()
                }
            elif isinstance(val, (dict, list)):
                return extract_text_from_response(val)
                
        # If we couldn't find a clean string field, return the full dict serialized or error msg
        logger.warning(f"Could not extract standard key from dict: {data}")
        # Sometimes n8n returns a dict containing raw text fields like {'message': ...} but they are objects.
        # As a fallback, check if there's any text value anywhere in the dictionary.
        for k, v in data.items():
            if isinstance(v, str) and len(v.strip()) > 10:  # arbitrary threshold for actual content
                return {
                    "success": True,
                    "reply": v.strip()
                }
        return {
            "success": False,
            "error_msg": "I couldn't parse the assistant's response structure correctly."
        }
        
    if isinstance(data, str):
        if data.strip():
            return {
                "success": True,
                "reply": data.strip()
            }
            
    # Fallback
    return {
        "success": False,
        "error_msg": "I received a response but was unable to read the message content."
    }
