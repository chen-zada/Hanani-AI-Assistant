# חנני (Hanani) — עוזר אישי מבוסס AI 🤖

## תיאור הפרויקט / Hebrew Description
**חנני** הוא עוזר אישי חכם לניהול משימות ולימודים שנבנה ב-Python עם ממשק משתמש אינטראקטיבי מבוסס **Streamlit** ומתממשק למודל השפה **Google Gemini**. המערכת תומכת בהפעלת כלים חיצוניים (Function Calling) לבדיקת תאריכים ופרטי מפגשי הקורס, ומציגה בזמן אמת פאנל "מאחורי הקלעים" מתחת לכל תשובה עם פירוט הכלים שהופעלו, מספר קריאות ה-API ועלות השימוש המדויקת בדולרים.

### יכולות עיקריות
* **ממשק צ'אט מעוצב בעברית (Streamlit RTL):** שיחה רציפה עם סרגל צד המציג את מפגשי הקורס (כולל סימון אוטומטי של מפגש המתקיים היום) וכפתורי שאלות לדוגמה.
* **סוכן חכם עם הפעלת כלים (Function Calling):** חיבור לכלים ייעודיים (`get_today`, `get_lesson_info`) לחישוב זמנים ושליפת מועדי הגשה ללא ניחושים.
* **שקיפות ובקרה ("מאחורי הקלעים"):** הצגת הכלים שהופעלו, כמות קריאות ה-API וחישוב העלות לכל הודעה ולשיחה כולה (`usage_metadata`).

---

## Project Description / English
**Hanani** is a personal AI study and task-management assistant built with **Python**, **Streamlit**, and the **Google Gemini API**. The application leverages **Function Calling** to retrieve course schedules and calculate dates, and features a built-in "Behind the Scenes" panel under every response displaying tool execution logs, API call counts, and real-time token cost tracking.

### Key Features
* **Interactive Hebrew RTL Web UI:** Clean chat interface built with Streamlit, featuring a course-session sidebar and one-click example prompts.
* **Tool-Augmented AI Agent:** Integrates custom Python functions (`get_today`, `get_lesson_info`) inside a controlled agent loop (`MAX_ROUNDS = 5`).
* **Usage & Cost Transparency:** Real-time tracking of API calls and per-message/total cost calculation.

### Project Structure
* `app.py` — Streamlit web interface, RTL styling, sidebar, and cost/metadata display
* `agent.py` — Core agent logic, Gemini API client, tool definitions, and execution loop
* `my_bot.py` — Bot persona configuration, welcome message, example prompts, and system instructions
* `requirements.txt` — Required Python packages
* `run_bot.bat` — Quick-launch script for Windows

### Setup & Installation
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
