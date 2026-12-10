import os, json, requests
from bs4 import BeautifulSoup
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

HEADERS = {"User-Agent": "Mozilla/5.0"}
research_notes = []

def search_web(query: str):
    resp = requests.post("https://html.duckduckgo.com/html/", data={"q": query}, headers=HEADERS)
    soup = BeautifulSoup(resp.text, "html.parser")
    results = []
    for item in soup.select(".result")[:3]:
        results.append({
            "title": item.select_one(".result__title").get_text(strip=True),
            "url": item.select_one(".result__url").get_text(strip=True),
            "snippet": item.select_one(".result__snippet").get_text(strip=True)
        })
    return results

def read_webpage(url: str):
    if not url.startswith("http"):
        url = "https://" + url
    try:
        resp = requests.get(url, headers=HEADERS, timeout=10)
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style"]):
            tag.decompose()
        return soup.get_text("\n", strip=True)[:3000]
    except Exception as e:
        return f"Error reading page: {e}"

def add_research_note(source: str, finding: str, evidence: str):
    research_notes.append({
        "source": source,
        "finding": finding,
        "evidence": evidence,
        "verified": False
    })
    return {"status": "saved", "finding": finding}

def verify_finding(source: str, finding: str, evidence: str):
    prompt = f"""Does this evidence support the finding?
Finding: {finding}
Evidence: {evidence}
Reply in JSON: {{"supported": true/false, "reason": "short text"}}"""

    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"}
    )
    result = json.loads(resp.choices[0].message.content)
    if result.get("supported"):
        for note in research_notes:
            if note["finding"] == finding:
                note["verified"] = True
    return result