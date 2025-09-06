import os

from crewai import Crew, Process
from dotenv import load_dotenv

from agents import AINewsLetterAgents
from task import LinkedInPost

from langchain_openai import ChatOpenAI

load_dotenv()

manager_llm = ChatOpenAI(model="gpt-4o-mini-2024-07-18", 
                                api_key=os.getenv("OPENAI_API_KEY"), 
                                temperature=0.7)

agents = AINewsLetterAgents()

news_fetcher = agents.news_fetcher_agent()
news_analizer = agents.news_analyzer_agent()
writter = agents.linkedIn_writter_agent()
# community_manager = agents.community_manager_agent()
translator = agents.content_translator_agent()
poster = agents.linkedin_poster_agent()

tasks = LinkedInPost()

fetch_news = tasks.fetch_news_task(agent=news_fetcher)
analyze_news = tasks.analyze_and_select_news_task(agent=news_analizer, context=[fetch_news])
write_post = tasks.write_post_task(agent=writter, context=[analyze_news])
# edit_news = tasks.edit_post(agent=community_manager, context=[write_post])
translate_post = tasks.translate_post(agent=translator, context=[write_post])
posting = tasks.post_to_linkedin_task(agent=poster, context=[translate_post])

crew = Crew(
            agents=[
                news_fetcher,
                news_analizer,
                writter,
                # community_manager,
                translator,
                poster
            ],
            tasks=[
                fetch_news,
                analyze_news,
                write_post,
                # edit_news,
                translate_post,
                # post_on_linkedin,
                posting
            ],
            verbose=True,
            memory=True,
            process=Process.sequential
        )

result = crew.kickoff()

# print("Here is the result: ")
# print(result)