from flask import Flask, render_template, request, send_file
import cohere
from pdf_generator import generate_pdf
import os

app = Flask(__name__)
client = cohere.ClientV2(api_key=os.environ.get("COHERE_API_KEY"))

def build_prompt(data):
    return f"""
You are an expert luxury travel planner for Gantu — a world-class premium travel company based in India.
Create a HIGHLY DETAILED, specific and personalized day-wise travel itinerary for {data['customer_name']}.

CUSTOMER DETAILS:
- Customer Name            : {data['customer_name']}
- Destination(s)           : {data['destination']}
- Origin City              : {data['origin']}
- Travel Start Date        : {data['start_date']}
- Number of Days           : {data['num_days']}
- Adults                   : {data['adults']}
- Children                 : {data['children']} (Ages: {data.get('children_ages', 'N/A')})
- Budget Tier              : {data['budget']}
- Trip Type / Vibe         : {data['trip_type']}
- Accommodation Preference : {data['accommodation']}
- Must-Visit / Preferences : {data['preferences']}
- Special Occasions        : {data.get('special_occasion', 'None')}
- Dietary Preferences      : {data['dietary']}
- Pace of Travel           : {data['pace']}
- Activities to Avoid      : {data.get('avoid', 'None')}

STRICT OUTPUT FORMAT — follow this EXACTLY:

TRIP OVERVIEW
[Write 3-4 warm, premium, personalized sentences. Address customer by first name. Highlight what makes this trip unique. Reference special occasion if any. Make it feel like it was written just for them.]

DAY 1: [Creative evocative title for the day] | [Full date e.g. Monday, 1 June 2026]
Morning: [9:00 AM — Specific activity at real venue name. What to see, what to do, insider tip. 2-3 sentences.]
Afternoon: [1:00 PM — Specific activity at real venue name. Description. 2-3 sentences.]
Evening: [6:00 PM — Specific activity at real venue name. Make it special and memorable. 2-3 sentences.]
Meals: Breakfast at [specific place & why] | Lunch at [specific restaurant, signature dish] | Dinner at [specific restaurant, what makes it special]
Stay: [Specific hotel name, star rating] — [Why this hotel was chosen, what's special about it, key amenity]

DAY 2: [Creative evocative title] | [Full date]
Morning: [Specific activity with real venue, timings, insider tip]
Afternoon: [Specific activity with real venue, timings, description]
Evening: [Specific activity with real venue, timings — make it memorable]
Meals: Breakfast at [specific place] | Lunch at [specific restaurant] | Dinner at [specific restaurant]
Stay: [Specific hotel name] — [Why recommended]

[Continue this EXACT format for ALL {data['num_days']} days without skipping any day]

ACCOMMODATION SUMMARY
Night 1: [Hotel Name] | [Star Rating] | [Neighbourhood/Area] | [One standout feature]
Night 2: [Hotel Name] | [Star Rating] | [Neighbourhood/Area] | [One standout feature]
[Continue for all nights]

IMPORTANT NOTES
- Getting There: [Specific flight/train options from {data['origin']} to {data['destination']}, approximate duration]
- Local Transport: [Best ways to get around the destination — cab/metro/rental etc.]
- Visa: [Requirements for Indian passport holders, processing time if applicable, or Not Required]
- Currency: [Local currency, current approximate exchange rate from INR, tip on best way to carry money]
- Weather: [Expected weather during travel dates, temperature range]
- What to Pack: [5-6 specific items relevant to destination and season]
- Cultural Tips: [2-3 important local customs or etiquette to be aware of]
- Emergency Contacts: [Local police, tourist helpline, Indian embassy if international]

Use REAL venue names, REAL restaurants, REAL hotels matching the {data['budget']} budget.
Be specific with timings. Be warm, premium and personalized throughout.
Do NOT use placeholder text. Do NOT add any extra sections beyond what is listed above.
"""

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    data = {
        "customer_name"    : request.form.get("customer_name"),
        "destination"      : request.form.get("destination"),
        "origin"           : request.form.get("origin"),
        "start_date"       : request.form.get("start_date"),
        "num_days"         : request.form.get("num_days"),
        "adults"           : request.form.get("adults"),
        "children"         : request.form.get("children"),
        "children_ages"    : request.form.get("children_ages"),
        "budget"           : request.form.get("budget"),
        "trip_type"        : ", ".join(request.form.getlist("trip_type")),
        "accommodation"    : request.form.get("accommodation"),
        "preferences"      : request.form.get("preferences"),
        "special_occasion" : request.form.get("special_occasion"),
        "dietary"          : request.form.get("dietary"),
        "pace"             : request.form.get("pace"),
        "avoid"            : request.form.get("avoid"),
    }

    prompt = build_prompt(data)

    response = client.chat(
        model="command-r-plus-08-2024",
        messages=[
            {
                "role": "system",
                "content": "You are a world-class luxury travel planner for Gantu. Always respond in the exact structured format requested. Use real venue names, specific timings, and a warm premium tone throughout."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
    )

    itinerary_text = response.message.content[0].text
    pdf_path = generate_pdf(data, itinerary_text)

    return send_file(
        pdf_path,
        as_attachment=True,
        download_name=f"Gantu_Itinerary_{data['customer_name'].replace(' ', '_')}.pdf"
    )

if __name__ == "__main__":
    app.run(debug=True)