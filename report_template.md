# Methodology Report: Amharic Memes Collection and Sentiment Analysis

**Student Name:** [Your Name]  
**Date:** January 11, 2026  
**Course:** Information Retrieval  
**Assignment:** Web Search Assignment - Amharic Memes Collection

---

## 1. Introduction

This report documents the methodology and challenges encountered during the collection and sentiment analysis of 100 Amharic memes for the Information Retrieval course assignment.

## 2. Data Collection Methods

### 2.1 Sources

The memes were collected from the following platforms:

- **[Platform 1]**: [Brief description of how you collected from this platform]
- **[Platform 2]**: [Brief description]
- **[Platform 3]**: [Brief description]

*Example: Facebook groups dedicated to Ethiopian humor, Twitter hashtags (#AmharicMemes, #EthiopianMemes), Instagram accounts focused on Ethiopian content, and Telegram channels.*

### 2.2 Collection Process

1. **Manual Collection**: Memes were manually downloaded from social media platforms to ensure quality and relevance
2. **Image Organization**: Each meme was saved with a sequential ID (1.jpg, 2.jpg, etc.) in the `memes/` folder
3. **Text Extraction**: Amharic text was extracted using:
   - Manual transcription for clear text
   - OCR (Optical Character Recognition) using Tesseract with Amharic language support for complex images
   - Online OCR tools as backup for difficult cases

### 2.3 Selection Criteria

Memes were selected based on:
- Clear Amharic text content
- Relevance to Ethiopian culture and context
- Variety in sentiment (positive, negative, neutral)
- Image quality suitable for text extraction

## 3. Text Extraction Approach

### 3.1 OCR Tools Used

- **Tesseract OCR**: Primary tool with Amharic language pack (`tesseract-ocr-amh`)
- **Image Preprocessing**: Applied grayscale conversion, thresholding, and denoising to improve OCR accuracy
- **Manual Verification**: All extracted text was manually reviewed and corrected for accuracy

### 3.2 Challenges with OCR

- [Describe specific challenges, e.g., "Stylized fonts in memes reduced OCR accuracy"]
- [Example: "Overlapping text and images required manual transcription"]
- [Example: "Some memes used non-standard Amharic characters"]

## 4. Sentiment Labeling

### 4.1 Labeling Criteria

**Positive Sentiment:**
- Memes expressing happiness, humor, celebration, or encouragement
- Content that uplifts or entertains
- Examples: [Brief example]

**Negative Sentiment:**
- Memes expressing frustration, criticism, sadness, or complaint
- Content highlighting problems or negative situations
- Examples: [Brief example]

**Neutral Sentiment:**
- Memes that are informational or observational
- Content without clear positive or negative emotion
- Examples: [Brief example]

### 4.2 Labeling Process

1. **Web Interface**: Used custom-built labeling interface for efficient workflow
2. **Consistency**: Applied consistent criteria across all memes
3. **Review**: Double-checked ambiguous cases for accuracy

## 5. Dataset Statistics

- **Total Memes Collected**: 100
- **Sentiment Distribution**:
  - Positive: [X] ([X]%)
  - Negative: [X] ([X]%)
  - Neutral: [X] ([X]%)

## 6. Challenges Encountered

### 6.1 Information Retrieval Challenges

1. **Platform Limitations**: [Describe challenges in finding and accessing memes]
2. **Language Barriers**: [Challenges specific to Amharic content]
3. **Quality Control**: [Ensuring meme quality and text clarity]

### 6.2 Technical Challenges

1. **OCR Accuracy**: [Specific issues with text extraction]
2. **Data Organization**: [Challenges in organizing and managing 100 memes]
3. **Sentiment Ambiguity**: [Cases where sentiment was difficult to determine]

### 6.3 Solutions Implemented

- [How you addressed each challenge]
- [Tools and techniques used]
- [Workarounds for technical limitations]

## 7. Tools and Technologies

- **Programming Language**: Python 3.x
- **OCR**: Tesseract OCR with Amharic support
- **Data Management**: Custom Python scripts for CSV management and validation
- **Labeling Interface**: Web-based interface (HTML/CSS/JavaScript)
- **Libraries**: pandas, Pillow, pytesseract, opencv-python

## 8. Conclusion

This assignment provided valuable experience in:
- Information retrieval from social media platforms
- Working with non-Latin scripts (Amharic)
- Sentiment analysis and data labeling
- Dataset creation and validation

The final dataset of 100 Amharic memes with sentiment labels is ready for further analysis and can be used for training sentiment analysis models or studying Ethiopian social media culture.

---

**Submission Files:**
- `amharic_memes.csv` - Dataset with 100 labeled memes
- `memes/` - Folder containing all meme images
- This methodology report
