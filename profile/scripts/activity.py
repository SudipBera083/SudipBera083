"""Draw weekly GitHub contributions as assets/activity.svg."""
import json, os, urllib.request

def fetch():
    query = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{
      totalContributions weeks{contributionDays{contributionCount}}}}}}"""
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"u": os.environ["GH_USER"]}}).encode(),
        headers={"Authorization": "bearer " + os.environ["GH_TOKEN"]})
    with urllib.request.urlopen(req) as r:
        body = json.load(r)
    return body["data"]["user"]["contributionsCollection"]["contributionCalendar"]

def draw(cal):
    weeks = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in cal["weeks"]]
    top = max(weeks) or 1
    bars = "".join(
        f'<rect x="{20 + i * 16}" y="{150 - max(2, v / top * 100):.1f}" width="10" '
        f'height="{max(2, v / top * 100):.1f}" rx="3" fill="#14b8a6"/>'
        for i, v in enumerate(weeks))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 170" '
            f'font-family="sans-serif" fill="#8b949e">'
            f'<text x="20" y="28" font-size="15">{cal["totalContributions"]} contributions '
            f'in the last year, by week</text>{bars}</svg>')

if __name__ == "__main__":
    with open("assets/activity.svg", "w") as f:
        f.write(draw(fetch()))
