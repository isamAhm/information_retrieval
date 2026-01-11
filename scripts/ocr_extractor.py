#!/usr/bin/env python3
"""
OCR Text Extractor for Amharic Memes
Extracts text from meme images using Tesseract OCR with Amharic language support.
"""

import os
import sys
from pathlib import Path
try:
    from PIL import Image
    import pytesseract
    import cv2
    import numpy as np
except ImportError as e:
    print(f"Error: Missing required library. Please install dependencies:")
    print(f"  pip install -r requirements.txt")
    print(f"\nDetails: {e}")
    sys.exit(1)


class AmharicOCRExtractor:
    def __init__(self, memes_folder="memes", output_file="extracted_text.txt"):
        self.memes_folder = Path(memes_folder)
        self.output_file = Path(output_file)
        self.supported_formats = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp'}
        
    def preprocess_image(self, image_path):
        """
        Preprocess image to improve OCR accuracy.
        """
        # Read image
        img = cv2.imread(str(image_path))
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Apply thresholding to get binary image
        _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Denoise
        denoised = cv2.fastNlMeansDenoising(binary, None, 10, 7, 21)
        
        return denoised
    
    def extract_text(self, image_path, preprocess=True):
        """
        Extract Amharic text from an image using Tesseract OCR.
        """
        try:
            if preprocess:
                # Preprocess the image
                processed_img = self.preprocess_image(image_path)
                # Convert numpy array back to PIL Image
                pil_img = Image.fromarray(processed_img)
            else:
                pil_img = Image.open(image_path)
            
            # Configure Tesseract for Amharic
            custom_config = r'--oem 3 --psm 6 -l amh'
            
            # Extract text
            text = pytesseract.image_to_string(pil_img, config=custom_config)
            
            return text.strip()
        
        except Exception as e:
            print(f"Error processing {image_path}: {e}")
            return ""
    
    def process_all_memes(self):
        """
        Process all meme images in the memes folder and extract text.
        """
        if not self.memes_folder.exists():
            print(f"Error: Memes folder '{self.memes_folder}' not found.")
            return
        
        # Get all image files
        image_files = []
        for ext in self.supported_formats:
            image_files.extend(self.memes_folder.glob(f'*{ext}'))
        
        if not image_files:
            print(f"No image files found in '{self.memes_folder}'")
            return
        
        # Sort files by ID (numeric part of filename)
        def get_id(filepath):
            try:
                return int(filepath.stem)
            except ValueError:
                return float('inf')
        
        image_files.sort(key=get_id)
        
        print(f"Found {len(image_files)} images to process...")
        print("-" * 60)
        
        results = []
        
        for img_path in image_files:
            print(f"Processing: {img_path.name}...", end=" ")
            
            text = self.extract_text(img_path)
            
            if text:
                print(f"✓ Extracted {len(text)} characters")
                results.append({
                    'id': img_path.stem,
                    'filename': img_path.name,
                    'text': text
                })
            else:
                print("✗ No text found")
                results.append({
                    'id': img_path.stem,
                    'filename': img_path.name,
                    'text': '[NO TEXT DETECTED]'
                })
        
        # Save results to file
        self.save_results(results)
        
        print("-" * 60)
        print(f"Processing complete! Results saved to '{self.output_file}'")
        print(f"\nTotal images processed: {len(results)}")
        print(f"Images with text: {sum(1 for r in results if r['text'] != '[NO TEXT DETECTED]')}")
    
    def save_results(self, results):
        """
        Save extracted text to a file.
        """
        with open(self.output_file, 'w', encoding='utf-8') as f:
            f.write("Extracted Text from Amharic Memes\n")
            f.write("=" * 60 + "\n\n")
            
            for result in results:
                f.write(f"ID: {result['id']}\n")
                f.write(f"File: {result['filename']}\n")
                f.write(f"Text:\n{result['text']}\n")
                f.write("-" * 60 + "\n\n")


def main():
    """
    Main function to run the OCR extractor.
    """
    print("=" * 60)
    print("Amharic Meme OCR Text Extractor")
    print("=" * 60)
    print()
    
    # Check if Tesseract is installed
    try:
        pytesseract.get_tesseract_version()
    except Exception:
        print("Error: Tesseract OCR is not installed or not in PATH.")
        print("\nPlease install Tesseract OCR:")
        print("  Ubuntu/Debian: sudo apt-get install tesseract-ocr tesseract-ocr-amh")
        print("  macOS: brew install tesseract tesseract-lang")
        sys.exit(1)
    
    # Create extractor instance
    extractor = AmharicOCRExtractor()
    
    # Process all memes
    extractor.process_all_memes()


if __name__ == "__main__":
    main()
