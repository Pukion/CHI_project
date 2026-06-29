# How to run this? 

## Frontend 
Make sure you have **npm** installed on your machine. 

`npm install`

Then navigate to the `CHI_project/Frontend/CHI-project`
And run the following command to start: 

`npm run dev`

For any help with that part you can visit [Vite Guide](https://vite.dev/guide/)

## Backend 
Firstly navigate to `CHI_project/Backend/server`

Create a virtual environment and activate it 

```
python -m venv .venv

.venv\Scripts\Activate.ps1
```
After that, download or upgrade pip 

`python -m pip install --upgrade pip`

Then install FastAPI 

`pip install "fastapi[standard]"`

Finally, to start the server run the following command: 

`fastapi dev`

Additional help can be found [here](https://fastapi.tiangolo.com/virtual-environments/)

## API & Database
You can either create `database.db` file inside the Backend folder or add `SQLModel.metadata.create_all(engine)`
such that correct database will be created for you.

Make sure to install `pip install python-dotenv` and create `.env` file in the server folder so you can safely store your API Key. `export GEMINI_API_KEY="your_api_key"`

To correctly communicate with google LLMs install `pip install google-genai` and check out their [guide](https://ai.google.dev/gemini-api/docs/get-started).
