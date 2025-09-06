from crewai import Task
from datetime import datetime
from textwrap import dedent

# Define a Pydantic model for venue details 
# (demonstrating Output as Pydantic)

                # For each selected article:
                # - Provide a brief explanation of why it was chosen
                # - Rank the selected articles from 1 to 5 (1 being the most important)

# The current time is {datetime.now()}. 

class LinkedInPost:
    def __tip_section(self):
        return "If you do your BEST WORK, I'll give you a $10,000 commission!"

    def fetch_news_task(self, agent):
        return Task(
            description=dedent(f"""
                               Fetch top 25 AI news stories from the last week. 
                               Use tools to gather all the relevant information for this tasks. Make sure to gather relevant news with great credibility.
                                    Focus on:
                                    1. Breakthrough research or technological advancements
                                    2. Major AI product launches or updates from leading tech companies
                                    3. Significant AI policy changes or regulations
                                    4. AI applications solving real-world problems
                                    5. Ethical considerations or debates in AI
                                    6. Practical applications for professional tasks
                               Give priority to new LLM developments, capabilities, and releases.
            **note**: {self.__tip_section()}
            """),
            agent=agent,
            async_execution=False,
            expected_output=
            """
            A detailed list of 25 top AI news. For each one, describe the titles, URLs, and a brief summary for each story from the past week. 
                Example Output: 
                [
                    {
                            "title": "Google's DeepMind Achieves Human-Level Performance in Complex Scientific Reasoning",
                            "url": "https://example.com/deepmind-breakthrough",
                            "summary": "DeepMind's latest AI model has demonstrated human-level performance in multi-step scientific reasoning tasks. The system successfully solved complex problems in physics and chemistry, showcasing a significant leap in AI's problem-solving capabilities.",
                            "impact": "This breakthrough could accelerate scientific research and discovery across multiple fields, potentially leading to faster innovation in areas like drug discovery and materials science."
                        },
                    {{...}}
                ]
            """
        )

    def analyze_and_select_news_task(self, agent, context):
        return Task(
            description=dedent(f"""
                Analyze the 25 AI news articles provided and select the top 5 based on the following criteria:

                1. Significance: The potential impact on the AI field or society at large
                2. Novelty: How groundbreaking or unique the development is
                3. Relevance: Current importance to the AI community or general public
                4. Credibility: Reliability of the source and supporting evidence
                5. Broad appeal: Potential interest to a wide LinkedIn audience

                Give priority to new developments about OpenAI, new LLM's, open source LLM's, and related information about other major AI companies.
                Make sure to check with a human if the selected 5 AI news are good to proceed, or if you should change one or more news.
                If the human says you should change some news, and doesn't specify the new news, give some alternatives. 
                **note**: {self.__tip_section()}
            """),
            agent=agent,
            async_execution=False,
            context=context,
            human_input=True,
            expected_output=
            """
                A list of the top 5 AI news articles, ranked and explained. 
                Example Output:
                [
                    {
                        "title": "Google's DeepMind Achieves Human-Level Performance in Complex Scientific Reasoning",
                        "url": "https://example.com/deepmind-breakthrough",
                        "summary": "DeepMind's AI model demonstrates human-level performance in multi-step scientific reasoning tasks, solving complex problems in physics and chemistry.",
                        "reason_for_selection": "This breakthrough represents a significant leap in AI's problem-solving capabilities, with potential far-reaching implications for scientific research and innovation across multiple fields."
                    },
                    {...},
                    {...},
                    {...},
                    {...}
                ]
            """
        )
    
    def write_post_task(self, agent, context):
        return Task(
            description=dedent(f"""
                               Using the top 5 AI news from the previous tasks, create a engaging post for LinkedIn. Make sure to highlight the most relevant information for the LinkedIn audience. Don't miss any important detail. It should catch the attention of the readers by generating a post that is worth to read because of the information. Don't be too formal. I want to sound cool and chill. However, it should be professional and show expertise in AI. Use emojis in the post. Only use appropiate content for the audience.
                               note: {self.__tip_section()}
                               """),
            agent=agent,
            context=context,
            async_execution=False,
            expected_output=
            """
                Write the linkedin post, considering this format:
                    1. Attention-grabbing headline.
                    2. Brief introduction
                    3. Numbered list of top 5 AI news items
                    4. Brief summary or takeaway for each news item
                    5. Link to the post
                    6. Final thoughts
                    6. Relevant hashtags about the selected news

                Expected output (Don't consider the characters "[", "", and "]" in the post): 

                [1 emoji] [Attention-Grabbing Headline] 

                [Brief, compelling introduction]

                Top 5 AI Breakthroughs from the past week:

                1. [Intriguing title for news item 1] [1 emoji]
                • [One-sentence summary highlighting key point or impact]
                • [link]

                2. [Intriguing title for news item 2] [1 emoji]
                • [One-sentence summary highlighting key point or impact]
                • [link]

                3. [Intriguing title for news item 3] [1 emoji]
                • [One-sentence summary highlighting key point or impact]
                • [link]

                4. [Intriguing title for news item 4] [1 emoji]
                • [One-sentence summary highlighting key point or impact]
                • [link]

                5. [Intriguing title for news item 5] [1 emoji]
                • [One-sentence summary highlighting key point or impact]
                • [link]

                [Thought-provoking question or call-to-action] [1 emoji]

                [Hashtag section, from 4 - 6 hashtags]
            """
        )
    
    # def edit_post(self, agent, context):
    #     return Task(
    #         description=dedent(f"""
    #                            Review the LinkedIn post created by the Senior Social Media CopyWritter and make sure that it will engage and delight the LinkedIn audience, by ensuring that it has all the attributes for being the best post in LinkedIn. Check that it is well formated, the tone is chill, cool, and professional, and it brings value to the audience. MAKE SURE NOT TO MODIFY THE STRUCTURE OF THE POST THAT YOU RECEIVED. If the output has "*" characters, delete them.
    #                            **note**: {self.__tip_section()}
    #                            """),
    #         agent=agent,
    #         context=context,
    #         async_execution=False,
    #         expected_output="A final, detailed, engaging, catching, and informative LinkedIn post that is ready to be published in the social Network. Don't modify the structure of the post you received from the previous task. Make sure the output doesn't have any '*' character"
    #     )

    def translate_post(self, agent, context):
        return Task(
            description=dedent(f"""
                               Translate the LinkedIn post to perfect spanish from Latin America. Make sure to keep coherence, and the post still delight, catch, and engage with the audience. Eliminate '*' characters from the post. 
                               **note**: {self.__tip_section()}
                               """),
            agent=agent,
            context=context,
            async_execution=False,
            human_input=True,
            expected_output="A translated LinkedIn post in perfect spanish with coherent and catching writing. Consider NOT to translate the hashtags. Eliminate '*' characters from the post."
            
        )

    def post_to_linkedin_task(self, agent, context):
        return Task(
            description=dedent(f"""
                Post the content from the previous task to LinkedIn using the LinkedIn API tool.
                Use the provided authentication credentials to access the API.
                After posting, confirm that the post was successful and provide the post URL. Consider that this task will make a real post to LinkedIn. Ensure all content is appropriate and ready for public viewing. Only make 1 post.
                {self.__tip_section()}
            """),
            agent=agent,
            context=context,
            async_execution=False,
            expected_output="A confirmation message with the URL of the successfully posted LinkedIn content."
    )
                    # 🚀 Breaking: Top 5 AI Breakthroughs in the Last 24 Hours! 🧠

                    # The AI world never sleeps! Here are the most exciting developments you need to know:

                    # 1. [First AI News Title]
                    # • [Brief summary of the first news item]
                    # • [first link]

                    # 2. [Second AI News Title]
                    # • [Brief summary of the second news item]
                    # • [second link]

                    # 3. [Third AI News Title]
                    # • [Brief summary of the third news item]
                    # • [thrid link]

                    # 4. [Fourth AI News Title]
                    # • [Brief summary of the fourth news item]
                    # • [fourth link]

                    # 5. [Fifth AI News Title]
                    # • [Brief summary of the fifth news item]
                    # • [fifth link]

                    # Which of these developments excites you the most? Share your thoughts in the comments! 👇

                    # #ArtificialIntelligence #TechNews #FutureOfAI #Innovation #MachineLearning

"""
Creating Tasks Cheat Sheet:
- Begin with the end in mind. Identify the specific outcome your tasks are aiming to achieve.
- Break down the outcome into actionable tasks, assigning each task to the appropriate agent.
- Ensure tasks are descriptive, providing clear instructions and expected deliverables.

Goal:
- Develop a detailed itinerary, including city selection, attractions, and practical travel advice.

Key Steps for Task Creation:
1. Identify the Desired Outcome: Define what success looks like for your project.
    - A detailed 7 day travel itenerary.

2. Task Breakdown: Divide the goal into smaller, manageable tasks that agents can execute.
    - Itenerary Planning: develop a detailed plan for each day of the trip.
    - City Selection: Analayze and pick the best cities to visit.
    - Local Tour Guide: Find a local expert to provide insights and recommendations.

3. Assign Tasks to Agents: Match tasks with agents based on their roles and expertise.

4. Task Description Template:
  - Use this template as a guide to define each task in your CrewAI application. 
  - This template helps ensure that each task is clearly defined, actionable, and aligned with the specific goals of your project.

  Template:
  ---------
  def [task_name](self, agent, [parameters]):
      return Task(description=dedent(f'''
      **Task**: [Provide a concise name or summary of the task.]
      **Description**: [Detailed description of what the agent is expected to do, including actionable steps and expected outcomes. This should be clear and direct, outlining the specific actions required to complete the task.]

      **Parameters**: 
      - [Parameter 1]: [Description]
      - [Parameter 2]: [Description]
      ... [Add more parameters as needed.]

      **Note**: [Optional section for incentives or encouragement for high-quality work. This can include tips, additional context, or motivations to encourage agents to deliver their best work.]

      '''), agent=agent)

"""