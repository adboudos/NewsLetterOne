from Classes import Newsletter, Subsection, Article, ArticleList
import os
from openai import OpenAI
from pydantic import BaseModel
import json
from datetime import date

def getClient():
    # Get API key from environment variable
    api_key = os.getenv("OPENAI_API_KEY_ONE")

    if not api_key:
        raise ValueError("OPENAI_API_KEY_ONE environment variable not set!")
    
    client = OpenAI(api_key=api_key)
    return client
    


# main function to call
def main(request):
    try:
        client = getClient()
    except Error:
        return "Could not get the OpenAI client"
    title = "Bot News"
    subtitle = "This is all AI Generated..."
   
    #subsection = Subsection(title="soccer", subtitle="this is about soccer")
    #subsection.generateArticleList(client, prompt)

    topicPrompt = {
        "Soccer" : "generate a list of five articles about soccer including. Give their title, a summary, the link to the article, and the date published",
        "Banking" : "genrate a list of five articles about the banking industry. Give their title, a summary, the link to the article, and the date published"
        }
    
    newsletter = Newsletter(title=title, subtitle=subtitle, topicPrompt=topicPrompt)
    newsletter.generateNewsletter(client)

    #print(subsection)
    #article = Article(title="Test", summary="Testing", link="Testing more", publishedDate=date(2025, 11, 11))
    #print(type(client))
    #newsletter = Newsletter(title=title, subtitle=subtitle, Subsections = None)
    #print(str(article))
    return newsletter.toHTML()
