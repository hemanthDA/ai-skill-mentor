
 AI Skill Mentor – Your Personal AI Learning Assistant
 AI Skill Mentor is a browser-based AI-powered assistant that helps you learn any skill step-by-step, with a personalized roadmap, smart recommendations, and interactive support — all from your browser using Streamlit.

🚀 Features
🧭 Skill Roadmap Generator
Get a custom learning plan based on the skill you want to master (e.g., Python, Cooking, Data Analysis).

💡 AI-Powered Explanations & Q&A
Ask any question, get instant answers, summaries, or concept breakdowns via GPT.

📊 Progress Tracker
Check off completed tasks and visually track your learning journey.

📚 Curated Resources
Get high-quality tutorials, articles, and video links relevant to each stage of your roadmap.

🧠 Interactive Chat Interface
A built-in chatbot interface helps you learn like you're talking to a mentor.

🛠️ Lightweight & Fully Browser-Based
Built with Streamlit — no heavy installs needed, works instantly in any modern browser.

📁 Folder Structure
graphql
Copy code
ai-skill-mentor/
│
├── app.py              # Main Streamlit app
├── prompts.py          # Prompt templates for LLM
├── requirements.txt    # Project dependencies
└── .streamlit/
    └── secrets.toml    # API keys for deployment
⚙️ Setup Instructions
Clone the repository:

bash
Copy code
git clone https://github.com/your-username/ai-skill-mentor.git
cd ai-skill-mentor
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Add your OpenAI API key to .streamlit/secrets.toml:

toml
Copy code
OPENAI_API_KEY = "sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxx"
Run the app:

bash
Copy code
streamlit run app.py
🌐 Live Demo (Optional)
Coming Soon on Streamlit Cloud 🚀

🤖 Tech Stack
Python

Streamlit

OpenAI GPT (or compatible LLMs)

Prompt Engineering

Session State for tracking

📌 Use Cases
Learn coding, design, writing, music, finance, cooking — anything!

Personalized learning assistant for students and self-learners

Ideal for creating structured, distraction-free skill journeys


