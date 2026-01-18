# Test

## Pre-requisites

1. Create a new virtual environment

```sh
python -m venv venv
source venv/bin/activate
```

2. Install the dependancies

```sh
pip install -r requirements.txt
```

3. Init the database

```sh
python init.py
```

4. Launch the application

```sh
python run.py
```

4. Go to http://localhost:8000 for the UI

Login: alice@example.com
Pass: pass1

## Exercise

1. Implement accent removal (/api/analyze)
   - Convert accented characters to their ASCII equivalent (é -> e, à -> a, etc.)
   - Each characters removed by 1 is considered as a letter changed
   - Return the transformed text

2. Implement word removal (/api/analyze)
   - Use the provided dictionary (UNWANTED_WORD) to remove unwanted words from the text
   - Each word removed by 1 is considered as a word changed
   - Return the transformed text

3. Implement statistics (/api/stats)
   - Count the number of modified characters (accents removed)
   - Count the number of words removed
   - Save these stats to the database
   - Return global stats (history)
