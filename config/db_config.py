from sqlalchemy import create_engine

DATABASE_URL = "postgresql://traffic_rules_user:2UoUMvDHEjIzqZfDiIh0Q6gW2vEF3rQX@dpg-d89i3977f7vs73c839s0-a.singapore-postgres.render.com/traffic_rules"

engine = create_engine(DATABASE_URL)