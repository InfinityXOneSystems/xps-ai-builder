import os
import psycopg2
from firecrawl import Firecrawl

app = Firecrawl(api_key=os.environ["FIRECRAWL_API_KEY"])

conn = psycopg2.connect(os.environ["DATABASE_URL"])
cur = conn.cursor()

data = app.search("epoxy flooring contractor florida")

for r in data["results"]:
    cur.execute("""
    INSERT INTO leads (company_name, website, source)
    VALUES (%s,%s,%s)
    ON CONFLICT DO NOTHING
    """, (r.get("title"), r.get("url"), "firecrawl"))

conn.commit()
