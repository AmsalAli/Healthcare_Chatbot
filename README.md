# UniBot — Healthcare Chatbot (Streamlit)

This repository contains a Streamlit front-end for the UniBot healthcare triage chatbot. The original project used Rasa for NLU and dialogue management and provided a notebook-based Colab setup. This repository provides a minimal `app.py` to run the chat UI and instructions to deploy on Streamlit Community Cloud.

Files added
- `app.py` — Streamlit chat UI that sends messages to a Rasa REST webhook.
- `requirements.txt` — minimal Python dependencies for Streamlit Community Cloud.

How it works
- The Streamlit app posts user messages to a Rasa REST webhook (default: `http://localhost:5005/webhooks/rest/webhook`). The Rasa server must be running and reachable from the Streamlit app.

Run locally
1. Create and activate a Python environment (optional but recommended).
2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Start your Rasa server (if you have the full Rasa setup):

```powershell
# activate your Rasa environment and run (example)
rasa run --enable-api
```

4. Run Streamlit:

```powershell
streamlit run app.py
```

Deploy to Streamlit Community Cloud
1. Push this repository to a public GitHub repository.
2. Create a new app on Streamlit Community Cloud and point it to the repository and branch.
3. In the app settings, set the environment variable (if needed) or update the `Rasa REST endpoint` in the sidebar of the running app to point to a publicly reachable Rasa REST endpoint.

Notes and limitations
- Streamlit Community Cloud runs your app in an isolated environment. It cannot reach services running on your local machine unless you expose them (for example, through a public URL or by deploying Rasa alongside the app). For production deployment, host Rasa on a server accessible from the Streamlit app.
- This repository does not include the full Rasa model, training data, or action server. The notebook `Healthcare_Chatbot_Updated.ipynb` contains example Rasa files and instructions for training and running Rasa.

Security
- Do not embed secrets (API keys, ngrok tokens) in the repository. Use Streamlit's secret management or environment variables when deploying.

If you want, I can:
- Add a simple fallback static bot inside `app.py` so the app works without a Rasa server.
- Add instructions and scripts to deploy Rasa to a cloud provider and wire it to Streamlit.