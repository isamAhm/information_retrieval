#!/usr/bin/env python3
"""
CSV Manager for Amharic Memes Dataset
Provides utilities to add, update, validate, and analyze meme data.
"""

import csv
import sys
from pathlib import Path
import argparse


class MemeCSVManager:
    def __init__(self, csv_file="amharic_memes.csv"):
        self.csv_file = Path(csv_file)
        self.valid_sentiments = {'Positive', 'Negative', 'Neutral'}
        self.headers = ['id', 'meme_text', 'sentiment']
    
    def read_data(self):
        """Read all data from CSV file."""
        if not self.csv_file.exists():
            return []
        
        data = []
        with open(self.csv_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                data.append(row)
        return data
    
    def write_data(self, data):
        """Write data to CSV file."""
        with open(self.csv_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=self.headers)
            writer.writeheader()
            writer.writerows(data)
    
    def add_entry(self, meme_id, text, sentiment):
        """Add a new meme entry to the CSV."""
        # Validate sentiment
        if sentiment not in self.valid_sentiments:
            print(f"Error: Invalid sentiment '{sentiment}'")
            print(f"Valid options: {', '.join(self.valid_sentiments)}")
            return False
        
        # Read existing data
        data = self.read_data()
        
        # Check if ID already exists
        existing_ids = {int(row['id']) for row in data if row['id'].isdigit()}
        if int(meme_id) in existing_ids:
            print(f"Error: ID {meme_id} already exists")
            return False
        
        # Add new entry
        new_entry = {
            'id': str(meme_id),
            'meme_text': text,
            'sentiment': sentiment
        }
        
        data.append(new_entry)
        
        # Sort by ID
        data.sort(key=lambda x: int(x['id']) if x['id'].isdigit() else 0)
        
        # Write back to file
        self.write_data(data)
        
        print(f"✓ Added meme ID {meme_id} with sentiment: {sentiment}")
        return True
    
    def update_entry(self, meme_id, text=None, sentiment=None):
        """Update an existing meme entry."""
        data = self.read_data()
        
        # Find the entry
        found = False
        for row in data:
            if row['id'] == str(meme_id):
                found = True
                if text is not None:
                    row['meme_text'] = text
                if sentiment is not None:
                    if sentiment not in self.valid_sentiments:
                        print(f"Error: Invalid sentiment '{sentiment}'")
                        return False
                    row['sentiment'] = sentiment
                break
        
        if not found:
            print(f"Error: ID {meme_id} not found")
            return False
        
        # Write back to file
        self.write_data(data)
        print(f"✓ Updated meme ID {meme_id}")
        return True
    
    def delete_entry(self, meme_id):
        """Delete a meme entry."""
        data = self.read_data()
        
        # Filter out the entry
        new_data = [row for row in data if row['id'] != str(meme_id)]
        
        if len(new_data) == len(data):
            print(f"Error: ID {meme_id} not found")
            return False
        
        # Write back to file
        self.write_data(new_data)
        print(f"✓ Deleted meme ID {meme_id}")
        return True
    
    def get_statistics(self):
        """Get statistics about the dataset."""
        data = self.read_data()
        
        if not data:
            print("No data found in CSV file")
            return
        
        total = len(data)
        sentiment_counts = {
            'Positive': 0,
            'Negative': 0,
            'Neutral': 0
        }
        
        for row in data:
            sentiment = row.get('sentiment', '')
            if sentiment in sentiment_counts:
                sentiment_counts[sentiment] += 1
        
        print("=" * 60)
        print("Dataset Statistics")
        print("=" * 60)
        print(f"Total memes: {total}/100")
        print(f"Progress: {total}%")
        print()
        print("Sentiment Distribution:")
        print(f"  Positive: {sentiment_counts['Positive']} ({sentiment_counts['Positive']/total*100:.1f}%)")
        print(f"  Negative: {sentiment_counts['Negative']} ({sentiment_counts['Negative']/total*100:.1f}%)")
        print(f"  Neutral:  {sentiment_counts['Neutral']} ({sentiment_counts['Neutral']/total*100:.1f}%)")
        print("=" * 60)
        
        if total < 100:
            print(f"\n⚠ Warning: You need {100 - total} more memes to reach 100")
        elif total == 100:
            print("\n✓ Goal achieved! You have collected 100 memes")
        else:
            print(f"\n⚠ Warning: You have {total - 100} extra memes (should be exactly 100)")
    
    def validate(self):
        """Validate the CSV data."""
        data = self.read_data()
        
        errors = []
        warnings = []
        
        # Check total count
        if len(data) < 100:
            warnings.append(f"Only {len(data)} memes collected (need 100)")
        elif len(data) > 100:
            warnings.append(f"Too many memes: {len(data)} (should be exactly 100)")
        
        # Check for duplicate IDs
        ids = [row['id'] for row in data]
        if len(ids) != len(set(ids)):
            errors.append("Duplicate IDs found")
        
        # Check for sequential IDs
        numeric_ids = []
        for row in data:
            try:
                numeric_ids.append(int(row['id']))
            except ValueError:
                errors.append(f"Non-numeric ID found: {row['id']}")
        
        if numeric_ids:
            expected_ids = set(range(1, len(data) + 1))
            actual_ids = set(numeric_ids)
            missing = expected_ids - actual_ids
            if missing:
                warnings.append(f"Non-sequential IDs. Missing: {sorted(missing)}")
        
        # Check sentiments
        for row in data:
            if row['sentiment'] not in self.valid_sentiments:
                errors.append(f"Invalid sentiment for ID {row['id']}: {row['sentiment']}")
        
        # Check for empty text
        for row in data:
            if not row['meme_text'].strip():
                warnings.append(f"Empty text for ID {row['id']}")
        
        # Print results
        print("=" * 60)
        print("Validation Results")
        print("=" * 60)
        
        if not errors and not warnings:
            print("✓ All checks passed!")
        else:
            if errors:
                print("\nErrors:")
                for error in errors:
                    print(f"  ✗ {error}")
            
            if warnings:
                print("\nWarnings:")
                for warning in warnings:
                    print(f"  ⚠ {warning}")
        
        print("=" * 60)
        
        return len(errors) == 0


def main():
    parser = argparse.ArgumentParser(description='Manage Amharic memes CSV dataset')
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new meme entry')
    add_parser.add_argument('--id', type=int, required=True, help='Meme ID')
    add_parser.add_argument('--text', type=str, required=True, help='Meme text')
    add_parser.add_argument('--sentiment', type=str, required=True, 
                           choices=['Positive', 'Negative', 'Neutral'],
                           help='Sentiment label')
    
    # Update command
    update_parser = subparsers.add_parser('update', help='Update an existing meme entry')
    update_parser.add_argument('--id', type=int, required=True, help='Meme ID')
    update_parser.add_argument('--text', type=str, help='New meme text')
    update_parser.add_argument('--sentiment', type=str, 
                              choices=['Positive', 'Negative', 'Neutral'],
                              help='New sentiment label')
    
    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a meme entry')
    delete_parser.add_argument('--id', type=int, required=True, help='Meme ID')
    
    # Stats command
    subparsers.add_parser('stats', help='Show dataset statistics')
    
    # Validate command
    subparsers.add_parser('validate', help='Validate the dataset')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    manager = MemeCSVManager()
    
    if args.command == 'add':
        manager.add_entry(args.id, args.text, args.sentiment)
    elif args.command == 'update':
        manager.update_entry(args.id, args.text, args.sentiment)
    elif args.command == 'delete':
        manager.delete_entry(args.id)
    elif args.command == 'stats':
        manager.get_statistics()
    elif args.command == 'validate':
        manager.validate()


if __name__ == "__main__":
    main()
