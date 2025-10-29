from serpapi import GoogleSearch
from urllib.parse import urlsplit, parse_qsl
import json
import pandas as pd
import os

params = {
    "api_key": "95432c32013e1454dcf9508107717c03e99e9c35e7cd2141b078d40dd4246897",
    "engine": "google_maps_reviews",  
    "hl": "id",                       
    "data_id": "0x2dd7fb75b2a0b091:0x7991751e1cec4b1a"  
}
 
search = GoogleSearch(params)

reviews = []

page_num = 0
while True:
    page_num += 1
    results = search.get_dict()

    print(f"Extracting reviews from page {page_num}.")

    if "error" in results:
        print(f"API Error: {results['error']}")
        break

    for result in results.get("reviews", []):
        user = result.get("user", {})
        snippet_lowercased = result.get("snippet", "").lower()
        reviews.append({
            "page": page_num,
            "name": user.get("name"),
            "link": user.get("link"),
            "thumbnail": user.get("thumbnail"),
            "rating": result.get("rating"),
            "date": result.get("date"),
            "snippet": snippet_lowercased,
            # "snippet": result.get("snippet"),
            "images": result.get("images"),
            "local_guide": user.get("local_guide"),
            # other data
        })

    pagination = results.get("serpapi_pagination")
    if pagination:
        next_page_url = pagination.get("next")
        next_page_token = pagination.get("next_page_token")
        
        if next_page_url and next_page_token:
            
            search.params_dict.update(dict(parse_qsl(urlsplit(next_page_url).query)))
        else:
            print("No further pages available.")
            break
    else:
        print("No serpapi_pagination found in the results.")
        break


print(json.dumps(reviews, indent=2, ensure_ascii=False))

df = pd.DataFrame(reviews)
df.to_csv("data.KFC.csv", index=False)

print("Scraping completed. Data saved to data.KFC.csv.")