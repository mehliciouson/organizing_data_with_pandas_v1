#My Libraries: japc to save it locally so pandas can read it, pandas will organize the data after it
#has been un nested, and requests will pull the data.
import japc
import pandas as pd
import requests
# The URL and keys needed
response = requests.get(
  'https://api.restcountries.com/countries/v5?limit=100',
  headers={'Authorization': 'Bearer rc_live_65a16010072143a3b18878542efe4a1b'}
)
# Storing the data from the API so Pandas can work with it
# Step 1: Saving the requested data so Pandas can work with it
japc.savejson(response.json(), "readable.json")

# Step 2: Making sure Pandas reads the file
df = pd.read_json("readable.json")

# Handling the data
# Step 1: Making Pandas recognize .json
df = pd.json_normalize(df.loc["objects"]["data"])

# Data I want organized
# Rename the data so SQL doesn't get upset
non_raw = df[[
"names.common",
    "region",
    "subregion",
    "population",
    "area.kilometers",
    "government_type"
]]
non_raw = non_raw.rename(columns={
    "names.common": "name",
    "area.kilometers": "area_kilometers",

})
#Step 2: Organizing the Data with DataFrame
pd.DataFrame(non_raw)
# Add the set_option so pandas doesn't .head, .tail automatically
pd.set_option("display.max_columns", None)
pd.set_option("display.max_rows", None)
pd.set_option("display.width", None)
pd.set_option("display.max_colwidth", None)
print(non_raw)