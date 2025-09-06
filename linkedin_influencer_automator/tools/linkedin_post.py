import requests
import os
import json
from dotenv import load_dotenv
from crewai_tools import tool

load_dotenv()

@tool("LinkedInPoster")
def post_to_linkedin(content: str) -> str:
    """
    Posts the provided content on LinkedIn.

    Args:
        content (str): The content to be posted on LinkedIn.

    Returns:
        str: A message indicating the result of the posting.
    """
    access_token = os.getenv('LINKEDIN_API_KEYS')
    api_url = "https://api.linkedin.com/v2/ugcPosts"

    if not access_token:
        return {
            "success": False,
            "message": "Error: LINKEDIN_ACCESS_TOKEN not found in .env file"
        }

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
        "X-Restli-Protocol-Version": "2.0.0"
    }

    payload = {
        "author": f"{os.getenv('AUTHOR_ID')}",
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {
                    "text": content
                },
                "shareMediaCategory": "NONE"
            }
        },
        "visibility": {
            "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
        }
    }

    try:
        response = requests.post(api_url, headers=headers, json=payload)
        response.raise_for_status()  # Raises an HTTPError for bad responses

        result = {
            "success": True,
            "message": "Post successfully published on LinkedIn.",
            "status_code": response.status_code,
            "post_content": content[:50] + "...",  # First 50 characters of the post
        }

        try:
            result["post_id"] = json.loads(response.text)["id"]
        except:
            result["post_id"] = "Unable to extract post ID"

    except requests.exceptions.RequestException as e:
        result = {
            "success": False,
            "message": f"Failed to post. Error: {str(e)}",
            "status_code": getattr(e.response, 'status_code', None),
            "response": getattr(e.response, 'text', None)
        }

    return json.dumps(result)