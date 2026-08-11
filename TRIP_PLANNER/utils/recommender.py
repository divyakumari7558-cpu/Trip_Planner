import pandas as pd

# ---------------- LOAD DATA ----------------
df = pd.read_csv("data/places.csv")

df['description'] = df['description'].fillna("")
df['activity'] = df['activity'].fillna("")
df['type'] = df['type'].fillna("")
df['rating'] = df['rating'].fillna(4)


# ---------------- MAIN FUNCTION ----------------
def generate_itinerary(city, days, budget, travel_type, interest):

    try:
        # ---------------- FILTER CITY ----------------
        city_df = df[df['city'].str.lower() == city.lower()].copy()

        if city_df.empty:
            return ["No data available"]

        # ---------------- CLEAN DUPLICATES ----------------
        city_df = city_df.groupby("place").agg({
            "city": "first",
            "type": "first",
            "description": "first",
            "activity": "first",
            "rating": "mean",
            "cost": "mean"
        }).reset_index()

        city_df["cost"] = city_df["cost"].astype(int)

        # ---------------- FILTER BY BUDGET ----------------
        city_df = city_df[city_df["cost"] <= (budget / days)]

        if city_df.empty:
            city_df = df[df['city'].str.lower() == city.lower()]
            city_df = city_df.drop_duplicates(subset=["place"])

        # ---------------- REMOVE DUPLICATES ----------------
        city_df = city_df.drop_duplicates(subset=["place"])

        total_places = len(city_df)

        if total_places == 0:
            return ["No places available"]

        # ---------------- SMART DAY CALCULATION ----------------
        # max 3 places per day
        max_days_possible = max(1, total_places // 3)

        # use smaller of user days and possible days
        final_days = min(days, max_days_possible)

        # ---------------- SHUFFLE ----------------
        city_df = city_df.sample(frac=1).reset_index(drop=True)

        places = city_df.to_dict("records")

        # ---------------- BUILD ITINERARY ----------------
        itinerary = []
        idx = 0

        for d in range(final_days):
            day_plan = []

            for _ in range(3):
                if idx >= total_places:
                    break

                place = places[idx]

                day_plan.append({
                    "place": place.get("place", "Unknown"),
                    "activity": place.get("activity", "Explore"),
                    "cost": int(place.get("cost", 0))
                })

                idx += 1

            if day_plan:
                itinerary.append(day_plan)

        return itinerary

    except Exception as e:
        return [f"Error: {str(e)}"]