\# A.R.I.A. - Cybersecurity Glossary Assistant



A voice-controlled assistant that answers cybersecurity questions using my own course glossaries instead of guessing.



\## Features

\- Glossary lookup: reads PDF glossaries and finds the best matching term using TF-IDF search

\- Secure login: passwords are salted and hashed with PBKDF2-SHA256

\- Cracker demo: a dictionary attack that shows why weak passwords fail

\- Dashboard: a dark, Jarvis-style web interface with voice input and spoken answers



\## Setup

1\. Install Python 3

2\. Create a virtual environment and activate it

3\. Run: pip install -r requirements.txt

4\. Put your glossary PDFs in a folder called glossaries

5\. Run: python ingest.py

6\. Run: python app.py and open http://127.0.0.1:5000 in Edge or Chrome



\## Adding new glossaries

Drop the new PDF into the glossaries folder and run python ingest.py again.



\## Security note

The cracker is for learning on your own test accounts only. Change the secret key in app.py before sharing this anywhere.



\## License

MIT

