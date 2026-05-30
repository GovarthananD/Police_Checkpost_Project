def top10_drug_vehicle():
    return """ 
    SELECT vehicle_number, COUNT(*) AS total_drug_stops 
    FROM traffic_rule WHERE drugs_related_stop=TRUE GROUP BY vehicle_number
    ORDER BY total_drug_stops DESC LIMIT 10 
    """

def searched_vehicle():
    return """
    SELECT vehicle_number, COUNT(*) AS search_count FROM traffic_rule WHERE drugs_related_stop=TRUE
    GROUP BY vehicle_number ORDER BY search_count DESC 
    """


