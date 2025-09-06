from tools.linkedin_post import LinkedInPostTool

post = LinkedInPostTool()

custom_content = "Crewai LinkedIn API post!! I'm an agent"

# Attempt to post the content
result = post.post(custom_content)

# Print the result
if result["success"]:
  print(f"Successfully posted to LinkedIn. Post ID: {result.get('post_id', 'N/A')}")
  print(f"Posted content: {result['post_content']}")
else:
  print(f"Failed to post to LinkedIn. Error: {result['message']}")
  print(f"Status code: {result['status_code']}")
  print(f"Response: {result['response']}")