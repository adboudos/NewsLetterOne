from pydantic import BaseModel
from datetime import date
from openai import OpenAI
from typing import Optional, Dict


class Article(BaseModel):
    title : str
    summary : str
    link : str
    publishedDate : date 

class ArticleList(BaseModel):
    articles : list[Article]

class Subsection(BaseModel):
    title : str
    subtitle : str
    articles : Optional[ArticleList] = None

    def generateArticleList(self, client, prompt):
        response = client.responses.parse(
            model="gpt-4o-mini",  # cheaper & fast model for testing
            input = prompt,
            tools=[{"type": "web_search_preview"}],
            text_format= ArticleList 
        )
        self.articles = response.output_parsed
        print(str(self.articles))
        return self.articles

    def toHTML(self):
        htmlString = "<section>"
        htmlString += "<h3>" + self.title + "</h3>"
        htmlString += "<h4" + self.subtitle + "</h4>"
        
        for article in self.articles.articles:
            htmlString += "<article>"
            htmlString += "<h5>" + article.title + "</h5>"
            htmlString += "<p>" + article.summary + "</p>"
            htmlString += "<p><a href=" + article.link + " class=article-link> (Link Here)</a></p>"
            htmlString += "</article>" 

        htmlString += "</section>"
        return htmlString

class Newsletter(BaseModel):
    title : str
    subtitle : str
    topicPrompt : Dict[str, str]
    subsections : Optional[list[Subsection]] = []

    def generateNewsletter(self, client):
        for topic, prompt in self.topicPrompt.items():
            subsection = Subsection(title=topic, subtitle="")
            subsection.generateArticleList(client, prompt)
            self.subsections.append(subsection)
    
    def toHTML(self):
        subsectionsString = ""
        for subsection in self.subsections:
            subsectionsString += subsection.toHTML()
        
        htmlString = """

        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>My Fun Newsletter</title>

            <!-- Import Open Sans font -->
            <link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">

            <style>
                body {{
                    font-family: 'Open Sans', sans-serif;
                    background-color: #fef9f8;
                    color: #333;
                    margin: 0;
                    padding: 20px;
                }}

                header {{
                    text-align: center;
                    background: linear-gradient(135deg, #ffafbd, #ffc3a0);
                    padding: 30px;
                    border-radius: 12px;
                    color: #fff;
                }}

                header h1 {{
                    margin: 0;
                    font-size: 2.5rem;
                    font-weight: 700;
                }}

                header h2 {{
                    margin: 5px 0 0;
                    font-size: 1.2rem;
                    font-weight: 400;
                }}

                section {{
                    margin: 40px auto;
                    padding: 20px;
                    background: #fff;
                    border-radius: 12px;
                    max-width: 700px;
                    box-shadow: 0 4px 10px rgba(0,0,0,0.05);
                }}

                section h3 {{
                    font-size: 1.5rem;
                    color: #ff6f61;
                    margin-bottom: 5px;
                }}

                section h4 {{
                    font-size: 1.1rem;
                    color: #555;
                    margin-top: 0;
                    margin-bottom: 15px;
                }}

                article h5 {{
                    font-size: 1.2rem;
                    color: #2d87f0;
                    margin-bottom: 10px;
                }}

                article p {{
                    font-size: 1rem;
                    line-height: 1.6;
                    color: #444;
                }}
                .article-link {{
                    color: #2d87f0;           /* Fun blue to match your scheme */
                    text-decoration: none;    /* Remove underline */
                    font-weight: 600;         /* Make it pop */
                    transition: color 0.3s ease;
                }}

                .article-link:hover {{
                    color: #ff6f61;           /* Coral hover effect */
                    text-decoration: underline;
                }}
            </style>
        </head>
        <body>
            <header>
                <h1>{title}</h1>
                <h2>{subtitle}</h2>
            </header>
            {subsections}
        </body>
        </html>"""
        print(htmlString.format(title = self.title, subtitle=self.subtitle, subsections=subsectionsString))
        return htmlString.format(title = self.title, subtitle=self.subtitle, subsections=subsectionsString)













    
