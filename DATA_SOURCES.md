# 🏥 Sample Medical Data for Testing

Since real patient data is private (HIPAA), here are top sources to get **open-source** medical records and images for testing this RAG system.

## 1. Sample Patient Reports (TExt + Tables)
- **MTSamples**: A huge collection of transcribed medical reports. You can copy text and save as PDF.
  - [Sample General Medicine Reports](https://www.mtsamples.com/site/pages/browse.asp?type=96-General%20Medicine)
  - [Sample Radiology Reports](https://www.mtsamples.com/site/pages/browse.asp?type=6-Radiology)

## 2. Medical Images (X-Rays / CT Scans)
- **NIH Chest X-Ray Dataset (Kaggle)**: 100,000+ images. Download one and insert into your PDF.
  - [Dataset Link](https://www.kaggle.com/datasets/nih-chest-xrays/data)
- **Radiopaedia**: Great for finding specific cases (e.g., "Pneumonia X-ray").
  - [Radiopaedia Cases](https://radiopaedia.org/cases)

## 3. Ready-to-use Synthetic Data
I have included a script `generate_sample_data.py` in this project. Run it to instantly create a `mock_patient_record.pdf` that contains:
- Patient info
- Clinical notes
- A lab results table
- A generated vital signs chart

### How to generate the mock PDF:
```bash
python generate_sample_data.py
```
This is the fastest way to test the **Multimodal** capabilities (Text extraction + Image extraction) immediately.
