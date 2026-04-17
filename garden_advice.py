# Gardening Advice Program
# This script gives gardening advice based on the season and plant type.
# Improvements implemented:
# - User input instead of hardcoded values
# - Refactored into functions for readability
# - Added explanatory comments
# - Advice stored in a dictionary for easy expansion

advice_dict = {
    "summer": {
        "general": "Water your plants regularly and provide some shade.\n",
        "flower": "Use fertiliser to encourage blooms.",
        "vegetable": "Keep an eye out for pests!"
    },
    "winter": {
        "general": "Protect your plants from frost with covers.\n",
        "flower": "Mulch around flowers to protect roots.",
        "vegetable": "Consider using a greenhouse for vegetables."
    }
}

def get_season_advice(season: str) -> str:
    """Return general advice based on the season."""
    if season in advice_dict:
        return advice_dict[season]["general"]
    else:
        return "No advice for this season.\n"

def get_plant_advice(season: str, plant_type: str) -> str:
    """Return plant-specific advice based on season and plant type."""
    if season in advice_dict and plant_type in advice_dict[season]:
        return advice_dict[season][plant_type]
    else:
        return "No advice for this type of plant."

def main():
    """Main program to interact with the user and display advice."""
    season = ""
    while season not in ["summer", "winter"]:
        season = input("Enter the season (summer/winter): ").lower().strip()
        if season not in ["summer", "winter"]:
            print("Please enter 'summer' or 'winter'.")

    plant_type = ""
    while plant_type not in ["flower", "vegetable"]:
        plant_type = input("Enter the plant type (flower/vegetable): ").lower().strip()
        if plant_type not in ["flower", "vegetable"]:
            print("Please enter 'flower' or 'vegetable'.")

    advice = get_season_advice(season) + get_plant_advice(season, plant_type)
    print("\nGardening Advice:")
    print(advice)

if __name__ == "__main__":
    main()