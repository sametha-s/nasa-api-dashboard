import os 
import requests
from dotenv import load_dotenv

import datetime as dt
# from pprint import pprint

load_dotenv() # reads .env into environment variables
API_KEY = os.getenv("NASA_API_KEY", "DEMO_KEY") # falls back to demo key

#response = requests.get( # passes a dictionary called `params`
  #"https://science.nasa.gov/wp-json/wp/v2/apod-basic/261120", # /261120 -> get specific date (2026-11-20); type(data) is a dict
  #params={"api_key": API_KEY
  # per_page = how many pages (ex: 1)
  #}, 
  # timeout=10)

#response.raise_for_status() # stops with an error on 403/429

# data = response.json()

# for item in data:
  # print(item["date"], item["title"], item["url"])

# print(data["title"])

# * attributes to display: `date`, `title`, `hdrul`: the url of the actual image
# * `hdurl` is usually the full image. sometimes a tiny thumbnail (ex 2026-11-08) or might be missing
# * `explanation` : html (text) from API will show as it is WITH TAGS (have to deal with that)
# * `copyright`: HTML text
# * `credit`: HTML text

# ! APOD FUNCTION --------------------------------------------------
def get_apod(date_code):
  day = date_code.strftime('%y%m%d')
  response = requests.get( 
    f"https://science.nasa.gov/wp-json/wp/v2/apod-basic/{day}", 
    params={"api_key": API_KEY
    # per_page = how many entries per page (ex: 1 ; one image)
    }, 
    timeout=10)

  response.raise_for_status()
  data = response.json()
  return data

# ! ---------------------------------------------------------------------

# ! GET IMAGE FUNCTION --------------------------------------------------

def get_image(image_link):
  response = requests.get(
    image_link,
    timeout = 10
  )

  response.raise_for_status()
  data = response.content
  return data

if __name__ == "__main__":
  result = get_image("https://assets.science.nasa.gov/dynamicimage/assets/science/cds/apod/apod/2026/november/IMG_4364N_Kyriazis.jpg?w=3898&h=4724&fit=clip")
  print(type(result))
  print(len(result))

# TODO STEP 4: remove html tags and keep only the words; tell st that the text is HTML