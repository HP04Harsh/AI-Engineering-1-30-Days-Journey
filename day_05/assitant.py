from dotenv import load_dotenv
import groq
import os

load_dotenv()

TOUR_PACKAGE = """
 1. Goa Beach Escape : 3 Nights / 4 Days: Enjoy a relaxing holiday in Goa with beautiful beaches, exciting water sports, Fort Aguada sightseeing, sunset cruises, beach parties, and comfortable hotel accommodation. Package price starts at ₹12,999 per person.

2. Manali Mountain Adventure : 5 Nights / 6 Days: Explore the beautiful mountains of Manali with visits to Solang Valley, Hadimba Temple, Mall Road, and scenic snow-covered landscapes. Enjoy adventure activities, comfortable hotel stays, and delicious meals. Package price starts at ₹16,999 per person.

3. Kerala Backwater Tour : 4 Nights / 5 Days: Experience the natural beauty of Kerala with visits to Munnar tea gardens, Alleppey backwaters, waterfalls, and beautiful hill stations. Enjoy a houseboat stay, local cuisine, and sightseeing. Package price starts at ₹18,999 per person.

4. Rajasthan Royal Heritage Tour : 5 Nights / 6 Days: Discover Rajasthan's royal culture with visits to Jaipur, Udaipur, and Jodhpur. Explore magnificent forts, palaces, traditional markets, camel rides, and cultural performances while enjoying comfortable accommodation. Package price starts at ₹21,999 per person.

5. Kashmir Paradise Tour : 5 Nights / 6 Days: Experience the beauty of Kashmir with visits to Srinagar, Gulmarg, Pahalgam, and Dal Lake. Enjoy a Shikara ride, beautiful gardens, snow activities (seasonal), mountain views, and a memorable houseboat stay. Package price starts at ₹24,999 per person.

"""

try:
    with open("tour_packages.txt", "w", encoding="utf-8") as file:
        file.write(TOUR_PACKAGE)
except Exception as e:
    print(f"Error writing to file: {e}")

try:
    with open("tour_packages.txt", "r", encoding="utf-8") as file:
        context = file.read()
except Exception as e:
    print(f"Error reading from file: {e}")

client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))
messages = [
    {"role": "system", 
    "content": "You are a helpful travel agent. You have access to the following tour packages:\n" + context}
]

print("=" * 40)
print("          MY AI ASSISTANT (GROQ)        ")
print("=" * 40)

while True:
    query = input("You:  ")

    if query=="exit" or query=="quit":
        print("AI: Goodbye! Have a great day!")
        break 
    
    messages.append({"role": "user", "content": query})

    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL"),
        messages=messages
    )
    ai_message = response.choices[0].message.content
    messages.append({"role": "assistant", "content": ai_message})
    print(f"GenAI: {ai_message} ")

