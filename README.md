# Context Matching Tool (Backend)

A small FastAPI service that suggests construction details based on building context.

---

## Problem

Given a host element, adjacent element, and exposure, the API returns:
- Suggested construction detail
- Confidence score
- Reason for the match

---

## Example

### Input
```json
{
  "host_element": "External Wall",
  "adjacent_element": "Slab",
  "exposure": "External"
}
```

### Output
```json
{
  "suggested_detail": "External Wall–Slab Junction Waterproofing",
  "confidence": 0.92,
  "reason": "Exact match on host, adjacent, and exposure"
}
```

## Tech Stack

- Python 3
- FastAPI
- Uvicorn
- In-memory JSON data

## Project Structure
```json
pyaxis/
├── app/
│ ├── main.py
│ ├── controllers/
│ ├── services/
│ ├── models/
│ └── data/
├── requirements.txt
└── README.md
```


---

## How to Run

```bash
cd pyaxis
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload


