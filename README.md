# PlotSense Anomaly Detection Plugin
## User ID: PSH2025-261

## 🔎 Project Description
This project extends **PlotSense** with a lightweight **Anomaly Detection Plugin.**
It demonstrates how developers can integrate custom modules into PlotSense pipelines — in this case, detecting outliers in numerical data using simple statistical methods.
* Detection: Z-score–based anomaly detection (outliers flagged beyond a threshold).
* Visualization: Integration with PlotSense to highlight anomalies in scatter plots.
* Use Case: Quickly detect unusual values in datasets before deeper analysis.

This was built as part of the PlotSense AI Hackathon 2025 (Dev Track).


---

## ⚙️ Tech Stack

Python 3.11+
PlotSense
Pandas
Matplotlib
Pytest (for tests)


---

## 🗂️ Repository Structure
plotsense-anomaly-plugin/
├── plotsense_anomaly/
│   ├── detection.py        # Z-score anomaly detection
│   └── visualization.py    # PlotSense visualization of anomalies
├── examples/
│   └── demo_anomaly_detection.py
├── tests/
│   └── test_detection.py
├── requirements.txt
├── .gitignore
├── README.md
└── assets/


---

## 🚀 Setup Instructions
1. Clone the repository:
```bash
git clone https://github.com/kingsoduah/plotsenseai-hackathon-PSH2025-261.git
cd plotsenseai-hackathon-PSH2025-261
```

2. Create virtual environment (recommended)
```bash
python -m venv .venv
source .venv/bin/activate    # Mac/Linux
.venv\Scripts\activate       # Windows
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Run the demo
```bash
python -m examples.demo_anomaly_detection
```

When prompted, paste your Groq API key to enable PlotSense explanations.


---

## 🧪 Running Tests
pytest tests/test_detection.py


---

## 🌍 Social Media Posts

Twitter/X Post: https://x.com/devekings/status/1979122674174468258

LinkedIn Post: https://www.linkedin.com/posts/kings-oduah_plotsenseai-plotsenseaihackathon2025-havilahacademy-activity-7384889277702127617-ni9L?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEHkT1UBII70s0xxV5zXUX-tt19uP3ka0DI


---


## 🌍 Video Demo Link
Google Drive: https://drive.google.com/file/d/1agze7WEsjecmJu4ixC5kDUFAn1y6Obrq/view?usp=sharing

---


## 👥 Team

Kings – Developer, Data Enthusiast
Havilah Team Member A - Developer



⚡ With this plugin, PlotSense can be easily extended to highlight anomalies, making data quality checks more intuitive.

