# CST1510 Data App

This app lets people register, log in, search and manage data, and view charts. It is for anyone who wants a simple way to explore country-level COVID-19 information.

**Data:** The app gets country data from the [disease.sh COVID-19 API](https://disease.sh/v3/covid-19/countries).

## Run it

Open a terminal in the `CST1510_CW2` folder and run:

```bash
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put the data in the database
streamlit run main.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and add your own API key. Keep `secrets.toml` private. Do not upload it.

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | Gets data from the API and saves it as a CSV file. |
| `load_data.py` | Copies the CSV data into the database. |
| `main.py`, `pages/` | Run the Streamlit app and its pages. |
| `app_model/` | Holds the database, user, data, login, and AI code. |
| `tests/` | Holds automatic checks for the app. |
| `DATA/` | Holds local data and the database. Keep private database and user files off GitHub. |

## Final check

Use a new test account. For a fresh database test, first make a backup if you need to keep your current local data. Then remove `DATA/app.db` and run `python load_data.py` before starting the app.

- [ ] Register a new user and log in.
- [ ] Search and sort on the Data page.
- [ ] Change the filters on the Dashboard and check that the charts change.
- [ ] Add, edit, and delete a row on the Manage page.
- [ ] Check the Ask AI page. It should answer with a valid key, or show the instructions for adding a key.
- [ ] If you completed the optional testing step, run `python -m pytest` from this folder and check that all tests pass.
- [ ] Run `git status`. Make sure `DATA/app.db`, `DATA/users.txt`, and `.streamlit/secrets.toml` are not listed to upload.

## Commit your work

When your checks are done, run these commands in the terminal from the `CST1510_CW2` folder:

```bash
git add .
git commit -m "Week 12: finish the project"
git push
```

Then check the project on GitHub. Make sure `.streamlit/secrets.toml` is not there.
