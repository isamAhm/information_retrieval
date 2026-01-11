# Amharic Memes Collection Assignment

This project collects and analyzes 100 Amharic memes with sentiment labels (Positive, Negative, Neutral).

## Project Structure

```
assignment_2/
├── amharic_memes.csv          # Main dataset file
├── memes/                      # Folder containing meme images (1.jpg, 2.jpg, etc.)
├── scripts/                    # Python utility scripts
│   ├── ocr_extractor.py       # Extract text from meme images
│   ├── csv_manager.py         # Manage CSV data
│   └── validator.py           # Validate dataset completeness
├── labeling_interface.html    # Web interface for labeling memes
├── styles.css                 # Styling for web interface
├── app.js                     # JavaScript for web interface
├── report_template.md         # Methodology report template
└── requirements.txt           # Python dependencies
```

## Setup Instructions

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Install Tesseract OCR (for text extraction)

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr tesseract-ocr-amh
```

**macOS:**
```bash
brew install tesseract tesseract-lang
```

## Usage

### Collecting Memes

1. Download meme images from social media platforms (Facebook, Twitter, Instagram, Telegram)
2. Save images in the `memes/` folder with sequential names: `1.jpg`, `2.jpg`, `3.jpg`, etc.

### Extracting Text from Memes

```bash
python scripts/ocr_extractor.py
```

This will process all images in the `memes/` folder and extract Amharic text.

### Labeling Memes

**Option 1: Web Interface (Recommended)**
1. Open `labeling_interface.html` in your browser
2. The interface will display memes one by one
3. Assign sentiment labels (Positive, Negative, Neutral)
4. Export data to CSV when complete

**Option 2: Manual CSV Editing**
1. Open `amharic_memes.csv` in a spreadsheet application
2. Add entries manually following the format:
   ```
   id,meme_text,sentiment
   1,"የመጀመሪያው ሜም ጽሑፍ",Positive
   2,"ሁለተኛው ሜም ጽሑፍ",Negative
   ```

### Managing CSV Data

```bash
# Add a new meme entry
python scripts/csv_manager.py add --id 1 --text "ሜም ጽሑፍ" --sentiment Positive

# View statistics
python scripts/csv_manager.py stats

# Validate data
python scripts/csv_manager.py validate
```

### Validating Dataset

Before submission, run the validator:

```bash
python scripts/validator.py
```

This checks:
- ✓ Exactly 100 memes collected
- ✓ All IDs are sequential and unique
- ✓ All meme images exist
- ✓ CSV format is correct
- ✓ Sentiment labels are valid

## Submission Checklist

- [ ] 100 memes collected in `memes/` folder
- [ ] `amharic_memes.csv` completed with all entries
- [ ] All meme images named correctly (1.jpg, 2.jpg, etc.)
- [ ] Methodology report completed
- [ ] Dataset validated with `validator.py`

## Deadline

**January 11, 2026**

