import os
from neo4j import GraphDatabase
from schema_parser import generate_cypher
from pathlib import Path
from dotenv import load_dotenv
import ssl
import certifi
from neo4j import GraphDatabase


import os
from pathlib import Path
from dotenv import load_dotenv
from neo4j import GraphDatabase

ENV_PATH = Path(__file__).resolve().parent.parent / ".env"

def get_driver():
    load_dotenv(dotenv_path=ENV_PATH, override=True)
    uri = (os.getenv("NEO4J_URI") or "").strip()
    user = (os.getenv("NEO4J_USER") or "").strip()
    passwd = (os.getenv("NEO4J_PASSWORD") or "").strip()

    if not uri or not user or not passwd:
        raise ValueError("Missing NEO4J_URI, NEO4J_USER, or NEO4J_PASSWORD in .env")

    ssl_context = ssl.create_default_context(cafile=certifi.where())
    driver = GraphDatabase.driver(
    "neo4j://4101dc89.databases.neo4j.io",
    auth=(user, passwd),
    ssl_context=ssl_context,
    )
    return driver

# def get_driver():
#     env_path = Path(__file__).resolve().parent.parent / ".env"  # adjust if .env is next to deploy.py
#     load_dotenv(dotenv_path=env_path, override=True)
#     print(env_path)
#     uri = (os.getenv("NEO4J_URI") or "").strip()
#     user = (os.getenv("NEO4J_USER") or "").strip()
#     passwd = (os.getenv("NEO4J_PASSWORD") or "").strip()

    # if not uri:
    #     raise ValueError(f"NEO4J_URI is empty. Checked .env at: {env_path}")

    # driver = GraphDatabase.driver(uri, auth=(user, passwd))

def deploy_schema(driver, statements):
   
    with driver.session() as session:
        for statement in statements:
            try:
                session.run(statement)
            except Exception as e:
                print(e);

def run_deployment(statements):
    driver = get_driver()

    print(driver);

    try:
        driver.verify_authentication()
        driver.verify_connectivity()
    except Exception as e:
      print(f"{type(e).__name__}: {e!r}")
      raise
    
    try:
        deploy_schema(driver, statements)
    except Exception as e:
        print(e)
    finally:
        driver.close();


##__name__ == "__main__":
cypher = generate_cypher("");
run_deployment(statements=cypher)
