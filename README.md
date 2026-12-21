<<<<<<< HEAD

# AI HR Policy Assistant
**Internship Task:** AI-RH-010  
**Student Code:** DAS016486

A Flask-based HR policy chatbot using Python, NLTK stemming, intent recognition, TF-IDF vectorization and cosine similarity. Policies are stored in JSON; no database is required.

## Features
- Conversational web interface with suggested questions
- Six policy areas: leave, working hours, code of conduct, benefits, grievance redressal and performance reviews
- Text preprocessing using tokenization, normalization and NLTK Porter stemming
- Rule/pattern-based intent recognition
- TF-IDF policy indexing and cosine-similarity retrieval
- Confidence score and fallback response
- JSON knowledge base, editable without a database
- Feedback collection and JSONL query logs
- Admin login, basic analytics and policy document upload (`.txt`, `.md`, `.json`)
- Responsive HTML/CSS/JavaScript interface

## Requirements
- Python 3.10 or newer
- pip
- Internet connection for the first installation of Python packages

## Windows setup (PowerShell)
```powershell
# 1. Open the project folder
cd AI_HR_Policy_Assistant

# 2. Create a virtual environment
py -m venv venv

# 3. Activate it
.\venv\Scripts\Activate.ps1

# If PowerShell blocks activation, run this for the current terminal:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1

# 4. Install packages
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# 5. Start the application
python app.py
```
Open **http://127.0.0.1:5000** in your browser.

### If `py` is not recognized
Use `python -m venv venv` instead of `py -m venv venv`.

### If pip.exe is blocked by Windows policy
Try `python -m pip install -r requirements.txt`. If your organization's Application Control policy blocks Python package installation, use an approved Python environment (for example, a permitted virtual environment or Google Colab) or contact the device administrator. Do not bypass an organization security policy.

## Admin dashboard
- Open **http://127.0.0.1:5000/admin**
- Demo password: `admin123`
- Change it before deployment by setting the `ADMIN_PASSWORD` environment variable.
- Optional: set `SECRET_KEY` to a long random value.

PowerShell example:
```powershell
$env:ADMIN_PASSWORD="your-own-password"
$env:SECRET_KEY="replace-with-a-long-random-secret"
python app.py
```

## Updating policies
Edit `data/policies.json`. Each policy must have:
```json
{
  "policy_key": {
    "title": "Policy title",
    "keywords": ["keyword one", "keyword two"],
    "content": "Policy content goes here."
  }
}
```
Restart the app after manually editing the JSON file. The admin upload form accepts `.txt`, `.md` and `.json` files. JSON uploads should contain a top-level `policies` object (or be a policy-key object).

## Project structure
```text
AI_HR_Policy_Assistant/
├── app.py
├── assistant.py
├── requirements.txt
├── README.md
├── data/
│   └── policies.json
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   └── admin.html
├── static/
│   ├── css/style.css
│   └── js/chat.js
├── uploads/
└── logs/
```

## How the NLP flow works
1. **Preprocessing:** lowercases text, extracts word tokens and applies Porter stemming.
2. **Intent recognition:** recognizes greetings/help/thanks and policy topic keywords.
3. **Vectorization:** converts policy documents to TF-IDF vectors using unigrams and bigrams.
4. **Retrieval:** vectorizes the employee question and calculates cosine similarity against policy vectors.
5. **Response generation:** returns the closest policy when the score passes the threshold; otherwise returns a helpful fallback.
6. **Logging and feedback:** records question metadata and feedback in JSONL files.

## Test questions
- Hello
- How many casual leaves do I get?
- What are the working hours?
- Can I work from home?
- Tell me about the code of conduct
- What health insurance benefits are available?
- How can I file a grievance?
- When is the annual performance review?
- What is the policy for international relocation? (should use fallback)

## Important policy-data notice
The included policy content and figures are **sample/demo data copied from the internship task brief**, not verified policies of a real employer. Replace them with approved company policy documents before using this for employee decisions. The sample contact addresses are placeholders. The assistant is a demonstration and should not be used as a source of legal, payroll or employment decisions.

## Troubleshooting
- **ModuleNotFoundError:** activate the virtual environment and run `python -m pip install -r requirements.txt`.
- **Port already in use:** close the other local server or change the port in `app.py`.
- **Admin page redirects to login:** sign in at `/admin/login` using the configured password.
- **No match:** use words present in the policy or add synonyms to that policy's `keywords` list.

## Internship submission checklist
- [x] Python chatbot
- [x] JSON policy knowledge base
- [x] Text preprocessing
- [x] Intent classification
- [x] TF-IDF and cosine similarity
- [x] Response generation and fallback
- [x] Help/FAQ and six policy categories
- [x] Web interface
- [x] Feedback and analytics
- [x] Policy upload
- [x] README and source documentation
- [ ] Capture at least five screenshots from the running app
- [ ] Record and upload a demo video
- [ ] Push the project to a public GitHub repository
- [ ] Submit the blog post with repository/video links and screenshots

## Suggested demo flow
1. Start the Flask app and show the chatbot home page.
2. Ask one question for each of the six policy topics.
3. Ask an unrelated question and demonstrate the fallback.
4. Submit helpful/not-helpful feedback.
5. Open the admin dashboard and show analytics.
6. Upload a sample `.txt` policy and ask a question about it.
=======
# AI_HR_Policy_Assistant
AI HR Policy Assistant is a Python-based chatbot that helps employees get instant answers to HR-related queries about leave policies, working hours, employee benefits, code of conduct, and grievance procedures using NLP and machine learning.
>>>>>>> 1eb9d2ec55b0a94d06bd144ebfe271f5d48a0444
