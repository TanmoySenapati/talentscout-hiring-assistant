\# 🤖 TalentScout – AI Hiring Assistant



TalentScout is a \*\*ChatGPT-style AI-powered hiring assistant\*\* built as part of the \*\*PG-AGI Internship Assessment\*\*. The application conducts an initial candidate screening by collecting essential details and dynamically generating technical interview questions based on the candidate’s tech stack.



The project demonstrates practical usage of \*\*LLMs, prompt engineering, UI/UX design, and robust input handling\*\* in a real-world hiring scenario.



---



\## 🚀 Features



\* 💬 \*\*ChatGPT-style conversational UI\*\* using Streamlit

\* 🧠 \*\*Context-aware conversation flow\*\* with session memory

\* 📋 \*\*Structured candidate screening\*\* (name, email, phone, experience, role, location)

\* ✅ \*\*Input validation\*\* for email and phone number

\* 🛠️ \*\*Dynamic technical question generation\*\* using OpenAI API

\* 🔁 \*\*Fallback handling\*\* for unexpected inputs

\* 🛑 \*\*Graceful exit handling\*\* (exit / quit / bye)



---



\## 🧑‍💻 Tech Stack



\* \*\*Python 3.10+\*\*

\* \*\*Streamlit\*\* – frontend UI

\* \*\*OpenAI API\*\* – LLM-based question generation

\* \*\*dotenv\*\* – environment variable management



---



\## 📂 Project Structure



```

talentscout-chatbox/

│── app.py              # Main Streamlit application

│── .env                # Environment variables (not pushed to GitHub)

│── requirements.txt    # Project dependencies

│── README.md           # Project documentation

│── venv/               # Virtual environment (ignored)

```



---



\## 🔐 Environment Setup



\### 1️⃣ Clone the Repository



```bash

git clone <your-github-repo-url>

cd talentscout-chatbox

```



\### 2️⃣ Create \& Activate Virtual Environment



```bash

python -m venv venv

venv\\Scripts\\activate   # Windows

```



\### 3️⃣ Install Dependencies



```bash

pip install -r requirements.txt

```



\### 4️⃣ Configure OpenAI API Key



Create a `.env` file in the project root:



```env

OPENAI\_API\_KEY=your\_api\_key\_here

```



⚠️ \*\*Important:\*\* Never commit your `.env` file to GitHub.



---



\## ▶️ Run the Application



```bash

streamlit run app.py

```



The app will open automatically in your browser.



---



\## 🧠 How It Works



1\. The assistant greets the candidate and asks for basic details

2\. User inputs are validated (email \& phone)

3\. Conversation state is preserved using `st.session\_state`

4\. Based on the provided tech stack, the OpenAI API generates \*\*custom interview questions\*\*

5\. The session ends gracefully after questions are displayed



---



\## 🛡️ Security Considerations



\* API keys are stored securely using environment variables

\* `.env` file is excluded from version control

\* No sensitive data is logged or persisted



---



\## 📈 Future Enhancements



\* Candidate summary report

\* Sentiment analysis

\* Multilingual support

\* Admin dashboard for recruiters

\* Resume upload \& parsing



---



\## 📄 License



This project is created solely for evaluation purposes as part of the \*\*PG-AGI Internship Assessment\*\*.



---



\## 🙌 Author



\*\*Tanmoy\*\*

PG-AGI Internship Applicant



