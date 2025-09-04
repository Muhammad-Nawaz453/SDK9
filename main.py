from openai import OpenAI
from openai import Agent, function_tool
import re

# Initialize client
client = OpenAI()

# ---------------------------
# Hotel Data (Dynamic Storage)
# ---------------------------
hotels_db = {
    "grand plaza": {
        "name": "Grand Plaza",
        "location": "Downtown Karachi",
        "rooms": "Deluxe, Suite, Standard",
        "price": "$120 per night",
        "amenities": ["Free Wi-Fi", "Pool", "Gym", "Spa"]
    },
    "seaview resort": {
        "name": "Seaview Resort",
        "location": "Clifton Beach, Karachi",
        "rooms": "Beach View, Deluxe",
        "price": "$200 per night",
        "amenities": ["Beach Access", "Breakfast Included", "Bar"]
    },
    "city inn": {
        "name": "City Inn",
        "location": "Saddar, Karachi",
        "rooms": "Standard, Economy",
        "price": "$60 per night",
        "amenities": ["Wi-Fi", "Restaurant", "Parking"]
    }
}


# ---------------------------
# Tool: Get Hotel Info
# ---------------------------
@function_tool
def get_hotel_info(hotel_name: str) -> dict:
    """
    Retrieve information about a specific hotel.
    """
    hotel_key = hotel_name.lower()
    if hotel_key in hotels_db:
        return hotels_db[hotel_key]
    else:
        return {"error": f"Hotel '{hotel_name}' not found in the database."}


# ---------------------------
# Tool: List All Hotels
# ---------------------------
@function_tool
def list_hotels() -> list:
    """
    Return a list of all available hotels.
    """
    return list(hotels_db.keys())


# ---------------------------
# Agent with Context
# ---------------------------
hotel_agent = Agent(
    client=client,
    model="gpt-4.1-mini",
    tools=[get_hotel_info, list_hotels]
)


# ---------------------------
# Conversation Loop
# ---------------------------
if __name__ == "__main__":
    print("🏨 Hotel Assistant Agent (Dynamic). Ask about hotels or type 'exit' to quit.\n")
    while True:
        query = input("You: ")
        if query.lower() == "exit":
            break

        try:
            response = hotel_agent.run(query)
            print(f"Bot: {response.output_text}")
        except Exception as e:
            print(f"⚠️ Error: {e}")
