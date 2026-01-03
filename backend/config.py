"""
SkySpark/Haxall configuratie.
Gebruik environment variables of een .env bestand voor credentials.
"""
import os
from typing import Optional

def get_skyspark_config():
    """
    Haal SkySpark configuratie op.
    Retourneert een dict met uri, username, password en axon_expr.
    
    Raises:
        ValueError: Als username of password niet is ingesteld
    """
    # Lees environment variables op het moment van aanroepen (lazy evaluation)
    # Dit zorgt ervoor dat load_dotenv() al is aangeroepen voordat we deze functie gebruiken
    username = os.getenv("SKYSPARK_USERNAME")
    password = os.getenv("SKYSPARK_PASSWORD")
    uri = os.getenv(
        "SKYSPARK_URI",
        "https://infinity.skyspark.nl/api/edge_scheffer_en_sminia"
    )
    axon_expr = os.getenv(
        "SKYSPARK_AXON_EXPR",
        "infChargingPolesNarrowCasting()"
    )
    
    if not username:
        raise ValueError(
            "SKYSPARK_USERNAME environment variable is not set. "
            "Please set it in your .env file or environment."
        )
    
    if not password:
        raise ValueError(
            "SKYSPARK_PASSWORD environment variable is not set. "
            "Please set it in your .env file or environment."
        )
    
    return {
        "uri": uri,
        "username": username,
        "password": password,
        "axon_expr": axon_expr
    }

