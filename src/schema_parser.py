import yaml
from pathlib import Path


def generate_cypher(schema_path):

    schema_path = (Path(__file__)).parent.parent/"schemas"/"schema.yaml"
    with open(schema_path, "r") as handle:
        schema = yaml.safe_load(handle);

    statements = [];

    for label, l_configs in schema.get("nodes",{}).items():
        if "properties" in l_configs:
            for prop, p_configs in l_configs["properties"].items():
                if( p_configs.get("unique")):
                    statements.append(f"CREATE CONSTRAINT {label}_{prop}_unique IF NOT EXISTS FOR (n:{label}) REQUIRE n.{prop} IS UNIQUE")

    for rel_type, r_configs in schema.get("relationships",{}).items():
        source = r_configs["from"]
        target = r_configs["to"]
        statements.append(f"Merge (:{source}) - [:{rel_type}] -> (:{target})")

    return statements


generate_cypher("");


    
