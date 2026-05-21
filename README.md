# Sentiment Analysis — NLP Classification

An NLP project that classifies restaurant reviews as positive or negative sentiment using TF-IDF feature extraction and a trained classifier, with a Streamlit web application for real-time sentiment prediction.

---

## English

### About

This project trains a sentiment classifier on restaurant review data to predict whether a review expresses positive or negative sentiment. TF-IDF vectorization converts review text into numerical features. The trained model and vectorizer are served through a Streamlit app where users can paste any restaurant review and receive an instant positive/negative sentiment prediction.

### Features

- Binary sentiment classification: Positive vs. Negative
- TF-IDF vectorization (`tfidf_vectorizer.pkl`)
- Trained classifier (`sentiment_model.pkl`)
- Dataset: restaurant reviews with labeled sentiment
- Streamlit web app for real-time review sentiment prediction

### Dataset

| File | Size | Status |
|---|---|---|
| `restaurant.csv` | 8.54 MB | ✅ Included |

Restaurant reviews with binary sentiment labels (positive/negative).

### Model Architecture / Tech Stack

```
Restaurant Review Text
→ TF-IDF Vectorization (tfidf_vectorizer.pkl)
→ Classifier (sentiment_model.pkl)
→ Sentiment: Positive / Negative
```

**Tech Stack:** Python · scikit-learn · pandas · NumPy · joblib · Streamlit

### How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

Paste any restaurant review into the Streamlit app to get an instant positive/negative sentiment prediction.

### Requirements

```
numpy
pandas
scikit-learn
streamlit
joblib
```

---

## Türkçe

### Hakkında

Bu proje, bir incelemenin olumlu mu yoksa olumsuz mu duygu ifade ettiğini tahmin etmek için restoran inceleme verilerinde bir duygu sınıflandırıcısı eğitir. TF-IDF vektörleştirme, inceleme metnini sayısal özelliklere dönüştürür. Eğitilen model ve vektörleştirici, kullanıcıların herhangi bir restoran incelemesini yapıştırarak anında olumlu/olumsuz duygu tahmini alabileceği bir Streamlit uygulamasıyla sunulur.

### Özellikler

- İkili duygu sınıflandırması: Olumlu / Olumsuz
- TF-IDF vektörleştirme (`tfidf_vectorizer.pkl`)
- Eğitilmiş sınıflandırıcı (`sentiment_model.pkl`)
- Veri seti: etiketlenmiş duyguyla restoran incelemeleri
- Gerçek zamanlı inceleme duygu tahmini için Streamlit web uygulaması

### Veri Seti

| Dosya | Boyut | Durum |
|---|---|---|
| `restaurant.csv` | 8,54 MB | ✅ Dahil |

İkili duygu etiketleriyle (olumlu/olumsuz) restoran incelemeleri.

### Model Mimarisi / Teknoloji Yığını

```
Restoran İnceleme Metni
→ TF-IDF Vektörleştirme (tfidf_vectorizer.pkl)
→ Sınıflandırıcı (sentiment_model.pkl)
→ Duygu: Olumlu / Olumsuz
```

**Teknoloji Yığını:** Python · scikit-learn · pandas · NumPy · joblib · Streamlit

### Nasıl Çalıştırılır

```bash
pip install -r requirements.txt
streamlit run app.py
```

Anında olumlu/olumsuz duygu tahmini almak için Streamlit uygulamasına herhangi bir restoran incelemesini yapıştırın.

### Gereksinimler

```
numpy
pandas
scikit-learn
streamlit
joblib
```
