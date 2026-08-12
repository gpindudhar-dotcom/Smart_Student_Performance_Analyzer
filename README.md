# Smart Student Performance Analyzer — Streamlit

This project is the Streamlit web/deployment version of the original Tkinter Smart Student Performance Analyzer.

## Features

- Login page
- Student data entry
- Total and average calculation
- Grade calculation
- PASS/FAIL calculation
- Excel storage using `students.xlsx`
- Student search and table view
- Performance analysis
- Subject-wise charts
- Report preview and TXT download
- Excel download
- Responsive Streamlit web UI
- Ready for Streamlit Community Cloud

## Demo Login

Username: `spoorthi b`
Password: `123456`

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL shown by Streamlit.

## Deploy on Streamlit Community Cloud

1. Create a GitHub repository.
2. Upload:
   - `app.py`
   - `requirements.txt`
   - `README.md`
   - optionally `students.xlsx`
3. Open Streamlit Community Cloud.
4. Select your GitHub repository.
5. Set the main file to `app.py`.
6. Deploy.

### Important

The original application used Tkinter windows, `os.startfile()`, SMTP email entry, and local desktop popups. Those desktop-specific features were replaced with Streamlit-compatible pages and download buttons so the application can run in a browser and deploy to Streamlit Community Cloud.

For production, do not hard-code credentials. Use Streamlit secrets or another authentication system.
