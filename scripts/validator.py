#!/usr/bin/env python3
"""
Dataset Validator for Amharic Memes Assignment
Validates that the dataset meets all assignment requirements.
"""

import csv
import sys
from pathlib import Path


class DatasetValidator:
    def __init__(self, csv_file="amharic_memes.csv", memes_folder="memes"):
        self.csv_file = Path(csv_file)
        self.memes_folder = Path(memes_folder)
        self.valid_sentiments = {'Positive', 'Negative', 'Neutral'}
        self.required_count = 100
        self.errors = []
        self.warnings = []
    
    def validate_csv_exists(self):
        """Check if CSV file exists."""
        if not self.csv_file.exists():
            self.errors.append(f"CSV file '{self.csv_file}' not found")
            return False
        return True
    
    def validate_memes_folder(self):
        """Check if memes folder exists."""
        if not self.memes_folder.exists():
            self.errors.append(f"Memes folder '{self.memes_folder}' not found")
            return False
        return True
    
    def read_csv_data(self):
        """Read and return CSV data."""
        try:
            with open(self.csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                data = list(reader)
            return data
        except Exception as e:
            self.errors.append(f"Error reading CSV: {e}")
            return None
    
    def validate_csv_structure(self, data):
        """Validate CSV structure and headers."""
        if not data:
            self.errors.append("CSV file is empty")
            return False
        
        # Check headers
        required_headers = {'id', 'meme_text', 'sentiment'}
        actual_headers = set(data[0].keys())
        
        if required_headers != actual_headers:
            missing = required_headers - actual_headers
            extra = actual_headers - required_headers
            if missing:
                self.errors.append(f"Missing CSV headers: {missing}")
            if extra:
                self.warnings.append(f"Extra CSV headers: {extra}")
            return False
        
        return True
    
    def validate_meme_count(self, data):
        """Validate that exactly 100 memes are collected."""
        count = len(data)
        
        if count < self.required_count:
            self.errors.append(f"Only {count} memes collected (required: {self.required_count})")
            return False
        elif count > self.required_count:
            self.errors.append(f"Too many memes: {count} (required: exactly {self.required_count})")
            return False
        
        return True
    
    def validate_ids(self, data):
        """Validate that IDs are sequential and unique."""
        ids = []
        
        for i, row in enumerate(data, 1):
            id_value = row.get('id', '').strip()
            
            # Check if ID is numeric
            try:
                numeric_id = int(id_value)
                ids.append(numeric_id)
            except ValueError:
                self.errors.append(f"Row {i}: Non-numeric ID '{id_value}'")
        
        if not ids:
            return False
        
        # Check for duplicates
        if len(ids) != len(set(ids)):
            duplicates = [id_val for id_val in set(ids) if ids.count(id_val) > 1]
            self.errors.append(f"Duplicate IDs found: {duplicates}")
        
        # Check if sequential (1, 2, 3, ..., n)
        expected_ids = set(range(1, len(data) + 1))
        actual_ids = set(ids)
        
        missing = expected_ids - actual_ids
        extra = actual_ids - expected_ids
        
        if missing:
            self.warnings.append(f"Missing IDs: {sorted(missing)}")
        if extra:
            self.warnings.append(f"Extra IDs (not in sequence): {sorted(extra)}")
        
        return len(self.errors) == 0
    
    def validate_sentiments(self, data):
        """Validate sentiment labels."""
        invalid_sentiments = []
        
        for row in data:
            sentiment = row.get('sentiment', '').strip()
            if sentiment not in self.valid_sentiments:
                invalid_sentiments.append((row.get('id'), sentiment))
        
        if invalid_sentiments:
            for meme_id, sentiment in invalid_sentiments:
                self.errors.append(f"ID {meme_id}: Invalid sentiment '{sentiment}'")
            return False
        
        return True
    
    def validate_meme_text(self, data):
        """Validate that meme text is not empty."""
        empty_text = []
        
        for row in data:
            text = row.get('meme_text', '').strip()
            if not text:
                empty_text.append(row.get('id'))
        
        if empty_text:
            for meme_id in empty_text:
                self.warnings.append(f"ID {meme_id}: Empty meme text")
        
        return True
    
    def validate_image_files(self, data):
        """Validate that all meme images exist."""
        missing_images = []
        supported_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp']
        
        for row in data:
            meme_id = row.get('id', '').strip()
            
            # Check for image with any supported extension
            found = False
            for ext in supported_extensions:
                image_path = self.memes_folder / f"{meme_id}{ext}"
                if image_path.exists():
                    found = True
                    break
            
            if not found:
                missing_images.append(meme_id)
        
        if missing_images:
            for meme_id in missing_images:
                self.errors.append(f"Image file not found for ID {meme_id}")
            return False
        
        return True
    
    def validate_sentiment_distribution(self, data):
        """Check sentiment distribution and provide statistics."""
        sentiment_counts = {'Positive': 0, 'Negative': 0, 'Neutral': 0}
        
        for row in data:
            sentiment = row.get('sentiment', '').strip()
            if sentiment in sentiment_counts:
                sentiment_counts[sentiment] += 1
        
        total = len(data)
        
        print("\nSentiment Distribution:")
        print(f"  Positive: {sentiment_counts['Positive']} ({sentiment_counts['Positive']/total*100:.1f}%)")
        print(f"  Negative: {sentiment_counts['Negative']} ({sentiment_counts['Negative']/total*100:.1f}%)")
        print(f"  Neutral:  {sentiment_counts['Neutral']} ({sentiment_counts['Neutral']/total*100:.1f}%)")
        
        # Check for balanced distribution
        if any(count == 0 for count in sentiment_counts.values()):
            self.warnings.append("Unbalanced sentiment distribution (some categories have 0 entries)")
        
        return True
    
    def run_validation(self):
        """Run all validation checks."""
        print("=" * 70)
        print("Amharic Memes Dataset Validator")
        print("=" * 70)
        print()
        
        # Check if files exist
        if not self.validate_csv_exists():
            self.print_results()
            return False
        
        if not self.validate_memes_folder():
            self.print_results()
            return False
        
        # Read CSV data
        data = self.read_csv_data()
        if data is None:
            self.print_results()
            return False
        
        # Run all validation checks
        print(f"Running validation checks on {len(data)} entries...\n")
        
        checks = [
            ("CSV Structure", lambda: self.validate_csv_structure(data)),
            ("Meme Count", lambda: self.validate_meme_count(data)),
            ("ID Validation", lambda: self.validate_ids(data)),
            ("Sentiment Labels", lambda: self.validate_sentiments(data)),
            ("Meme Text", lambda: self.validate_meme_text(data)),
            ("Image Files", lambda: self.validate_image_files(data)),
            ("Sentiment Distribution", lambda: self.validate_sentiment_distribution(data)),
        ]
        
        for check_name, check_func in checks:
            result = check_func()
            status = "✓" if result else "✗"
            print(f"{status} {check_name}")
        
        # Print results
        self.print_results()
        
        return len(self.errors) == 0
    
    def print_results(self):
        """Print validation results."""
        print("\n" + "=" * 70)
        print("Validation Results")
        print("=" * 70)
        
        if not self.errors and not self.warnings:
            print("\n✓ All validation checks passed!")
            print("\nYour dataset is ready for submission!")
        else:
            if self.errors:
                print(f"\n❌ Found {len(self.errors)} error(s):")
                for i, error in enumerate(self.errors, 1):
                    print(f"  {i}. {error}")
            
            if self.warnings:
                print(f"\n⚠ Found {len(self.warnings)} warning(s):")
                for i, warning in enumerate(self.warnings, 1):
                    print(f"  {i}. {warning}")
            
            if self.errors:
                print("\n❌ Please fix the errors before submission.")
            else:
                print("\n✓ No critical errors, but please review the warnings.")
        
        print("=" * 70)


def main():
    """Main function."""
    validator = DatasetValidator()
    success = validator.run_validation()
    
    # Exit with appropriate code
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
