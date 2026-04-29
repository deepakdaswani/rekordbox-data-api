# 🎧 Rekordbox Data API

A Python project to process and analyze DJ set history exported from Rekordbox, exposing useful insights through a REST API.

---

## 🚀 Overview

This project ingests Rekordbox history files (TXT format), processes them using Python and pandas, stores the data in SQLite, and exposes endpoints via FastAPI.

This project focuses on working with real-world data workflows, including:

- data ingestion  
- data cleaning  
- storage  
- API design  
- basic analytics  

---

## ⚙️ Tech Stack

- Python  
- FastAPI  
- pandas  
- SQLite  

---

## 📂 Project Structure

```text
.
├── src/
│   ├── api.py           # FastAPI app
│   ├── db.py            # SQLite logic
│   ├── importer.py      # Data cleaning logic
│   ├── import_set.py    # Script to import Rekordbox history files
│   ├── plot_bpm.py      # Script to generate BPM progression charts
│ 
├── data/
│   └── rekordbox.db     # SQLite database
│
├── docs/
│   └── bpm_plot.png     # Example visualization
│
├── README.md
```

---

## 📥 Data Source

Rekordbox exports DJ history files in TXT format (UTF-16, tab-delimited).

The importer parses these files and extracts fields such as:

- track title  
- artist  
- BPM  
- genre  
- duration  

---

## 🧠 Features

- Import Rekordbox history files into a structured database  
- Store sets and tracks using a relational model  
- Query track data via API  
- Compute analytics:
  - BPM statistics  
  - top tracks  
  - least played tracks  
  - BPM progression within a set  
- Generate BPM progression charts
---

## ▶️ Usage

### 1. Import a Rekordbox history file

Run the import script:

```bash
python -m src/import_set.py \
  --file "data/sample_history.txt" \
  --set-name "Sample DJ Set" \
  --venue "Sample Venue" \
  --date "2026-04-01" \
  --duration 25
```
A small sample dataset is included for testing purposes
---

### 2. Run the API

```bash
uvicorn src.api:app --reload
```

Open in browser:

```text
http://127.0.0.1:8000/docs
```

---

### 3. BPM Chart Visualization

Example BPM progression from a set:

```bash
python -m src/plot_bpm.py --utput docs/bpm_plot.png  {id}
```

![BPM Plot](docs/bpm_plot.png)

---

## 🔌 API Endpoints

Examples:

- `GET /sets` → list all sets  
- `GET /sets/{set_id}/tracks` → tracks for a set  
- `GET /sets/{set_id}/stats` → Read BPM stats for a set  
- `GET /sets/{set_id}/bpm-progression` → BPM progression for a set  
- `GET /stats/top-tracks` → Most played tracks 

---

## ⚠️ Data Quality Notes

Some tracks may appear with incorrect BPM values due to double-time detection issues in Rekordbox, especially in genres like reggaeton or drum & bass.

In this version:

- suspicious BPM values were reviewed and corrected through queries in the database
- no automatic normalization is applied yet  

---

## 💡 Why this project

This project focuses on working with real-world data:

- imperfect inputs  
- manual validation  
- practical trade-offs  

---

## 🚧 Future Improvements

- Add automated tests (pytest)  
- Dockerize the application  
- Automatic BPM anomaly detection  
- More visualizations  
- Filtering by genre / artist  

---

## 👤 Author

Deepak Daswani  
DJ & Producer | Cybersecurity Engineer