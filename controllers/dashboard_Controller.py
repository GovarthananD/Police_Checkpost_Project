import pandas as pd
from config.db_config import engine


def get_total_stops():

    query = """
    SELECT COUNT(*) AS total
    FROM traffic_rule
    """

    df = pd.read_sql(query, engine)

    return int(df.iloc[0]["total"])


def get_total_arrests():

    query = """
    SELECT COUNT(*) AS total
    FROM traffic_rule
    WHERE is_arrested = TRUE
    """

    df = pd.read_sql(query, engine)

    return int(df.iloc[0]["total"])


def get_drug_stops():

    query = """
    SELECT COUNT(*) AS total
    FROM traffic_rule
    WHERE drugs_related_stop = TRUE
    """

    df = pd.read_sql(query, engine)

    return int(df.iloc[0]["total"])


def get_searches():

    query = """
    SELECT COUNT(*) AS total
    FROM traffic_rule
    WHERE search_conducted = TRUE
    """

    df = pd.read_sql(query, engine)

    return int(df.iloc[0]["total"])


def get_country_stops():

    query = """
    SELECT country_name,
           COUNT(*) AS total_stops
    FROM traffic_rule
    GROUP BY country_name
    ORDER BY total_stops DESC
    """

    return pd.read_sql(query, engine)


def get_top10_drug_vehicle():

    query = """
    SELECT vehicle_number,
           COUNT(*) AS total_drug_stops
    FROM traffic_rule
    WHERE drugs_related_stop = TRUE
    GROUP BY vehicle_number
    ORDER BY total_drug_stops DESC
    LIMIT 10
    """

    return pd.read_sql(query, engine)


def search_vehicle(vehicle_number):

    query = f"""
    SELECT *
    FROM traffic_rule
    WHERE vehicle_number = '{vehicle_number}'
    """

    return pd.read_sql(query, engine)