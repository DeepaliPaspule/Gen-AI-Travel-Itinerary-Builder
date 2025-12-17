
# ✈️ Gen-AI Travel Itinerary Builder 

A beautifully designed **AI-powered travel itinerary generator** built using **Streamlit** and **Generative AI**.
This application creates **personalized, budget-aware, and destination-specific travel plans** in seconds.

Designed to feel calm, intuitive, and premium — not like a typical student project.

---

## 🌍 What This Project Does

This application allows users to:

* Enter a **destination** (Goa, Bali, Paris, Kashmir, etc.)
* Choose:

  * Number of **travellers**
  * Trip **duration**
  * **Budget level** (Low / Medium / High)
* Instantly receive a **day-wise, detailed travel itinerary**
* View **high-quality destination images**
* Get **smart travel tips** for a smoother trip

All itineraries are generated dynamically using **Generative AI (Gemini)**.

---

## 🧠 Powered By

* **Streamlit** – for the interactive UI
* **Google Gemini API** – for itinerary generation
* **Python** – backend logic
* **Unsplash Images** – for beautiful destination visuals

---

## 🖼️ Features

✔ Stable destination images (no broken links)
✔ Input validation to avoid errors
✔ Budget-aware itinerary generation
✔ Beginner-friendly explanations

---

## 📂 Project Structure

```
travel_itinerary_builder/
│
├── apps/
│   └── travel_itinerary_builder/
│       ├── app.py
│       ├── prompts.py
│       └── __init__.py
│
├── utils/
│   ├── llm_client.py
│   ├── itinerary_helper.py
│   └── __init__.py
│
├── config/
│   ├── model_config.py
│   └── config.yaml
│
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/ai-travel-itinerary-builder.git
cd ai-travel-itinerary-builder
```

---

### 2️⃣ Create a Virtual Environment

```bash
python -m venv myenv
source myenv/bin/activate  # Mac/Linux
# myenv\Scripts\activate   # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Configure Environment Variables

Create a `.env` file in the root directory:

```
GEMINI_API_KEY=your_api_key_here
```

---

### 5️⃣ Run the Application

```bash
streamlit run apps/travel_itinerary_builder/app.py
```

The app will open automatically in your browser.

---

## 🧪 Example Use Case

**Input**

* Destination: Goa
* Travellers: 2
* Days: 3
* Budget: Low

**Output**

* Day-wise itinerary
* Transport suggestions
* Food recommendations
* Budget considerations
* Safety & practicality tips
* Destination image header

---
## 🔐 Notes

* Images are handled via a **stable Unsplash mapping** to avoid broken links.
* Input validation ensures clean AI prompts.
* Modular helpers allow easy future expansion.

---

## 🚀 Future Enhancements

* Save itineraries as PDF
* Multi-city travel planning
* Seasonal travel recommendations
* User authentication
* Expense breakdown charts

---

## 👩‍💻 Author

**Deepali**
Built with intention, clarity, and real-world usability in mind.
