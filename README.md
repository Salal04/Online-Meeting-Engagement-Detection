Bilkul 👍
Neeche **pure GitHub README–style Markdown formatting** mein likh raha hoon — headings, bullets, code blocks, bilkul repo-ready.
Aap seedha `README.md` mein paste kar sakte ho.

---

# 🎥 Online Meeting Engagement Detection

An AI-based system for detecting **participant engagement levels** in online meetings using deep learning. The system analyzes visual features extracted from video streams and predicts engagement in both **multi-class** and **binary** settings.

---

## 🚀 Project Overview

Online meetings often lack effective mechanisms to monitor participant attention and engagement. This project aims to automatically detect engagement levels of participants to support:

* Online learning platforms
* Virtual classrooms
* Corporate meeting analytics

The system predicts engagement levels from video-based features using trained deep learning models.

---

## 🧠 Engagement Categories

### 🔹 4-Level Classification

* Very Low
* Low
* High
* Very High

### 🔹 Binary Classification

* Very Low (Disengaged)
* Very High (Engaged)

---

## 📊 Model Performance

### 🟦 4-Level Engagement Classification

* **Test Loss:** `1.1430`
* **Test Accuracy:** `60.73%`

#### Classification Report

```text
              precision    recall  f1-score   support

    Very Low       0.85      0.50      0.63       457
         Low       0.24      0.22      0.23       246
        High       0.34      0.15      0.20       419
   Very High       0.65      0.91      0.76      1134

    accuracy                           0.61      2256
   macro avg       0.52      0.44      0.45      2256
weighted avg       0.59      0.61      0.57      2256
```

#### 📌 Observations

* Strong performance on **Very High** engagement (Recall: `0.91`)
* Lower accuracy for **Low** and **High** classes
* Performance affected by class imbalance
* Suitable for coarse-grained engagement analysis

---

### 🟩 Binary Engagement Classification

* **Test Loss:** `0.6485`
* **Test Accuracy:** `77.17%`

#### Classification Report

```text
              precision    recall  f1-score   support

    Very Low       0.66      0.55      0.60       703
   Very High       0.81      0.87      0.84      1553

    accuracy                           0.77      2256
   macro avg       0.74      0.71      0.72      2256
weighted avg       0.76      0.77      0.77      2256
```

#### 📌 Observations

* Binary classification significantly improves performance
* High recall for **engaged participants**
* More reliable for real-time deployment
* Ideal for alert-based engagement monitoring

---

## 📈 Comparison Summary

| Task Type              | Accuracy | Stability | Deployment Suitability |
| ---------------------- | -------- | --------- | ---------------------- |
| 4-Level Classification | 60.7%    | Medium    | Analytics / Research   |
| Binary Classification  | 77.1%    | High      | Real-Time Systems      |

---

## 🧩 Key Insights

* Binary engagement detection is more robust and scalable
* Multi-class classification provides richer insights but needs:

  * Better class balance
  * Advanced loss functions
* System can be integrated into:

  * Online meeting platforms
  * Learning Management Systems (LMS)
  * Instructor dashboards


---

## 📌 Applications

* Virtual classrooms
* Corporate meetings
* Online examinations
* Engagement analytics dashboards
