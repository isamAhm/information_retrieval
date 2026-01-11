// Amharic Memes Labeling Interface
// Manages meme loading, labeling, and CSV export

class MemeLabelingApp {
    constructor() {
        this.memes = [];
        this.currentIndex = 0;
        this.labels = {};
        
        this.initializeElements();
        this.attachEventListeners();
        this.updateUI();
    }
    
    initializeElements() {
        // Display elements
        this.memeImage = document.getElementById('memeImage');
        this.noMeme = document.getElementById('noMeme');
        this.currentIdSpan = document.getElementById('currentId');
        this.memeTextInput = document.getElementById('memeText');
        
        // Progress elements
        this.progressFill = document.getElementById('progressFill');
        this.progressPercentage = document.getElementById('progressPercentage');
        this.labeledCount = document.getElementById('labeledCount');
        this.totalCount = document.getElementById('totalCount');
        
        // Statistics elements
        this.positiveCount = document.getElementById('positiveCount');
        this.neutralCount = document.getElementById('neutralCount');
        this.negativeCount = document.getElementById('negativeCount');
        
        // Buttons
        this.sentimentButtons = document.querySelectorAll('.sentiment-btn');
        this.prevBtn = document.getElementById('prevBtn');
        this.skipBtn = document.getElementById('skipBtn');
        this.loadBtn = document.getElementById('loadBtn');
        this.importBtn = document.getElementById('importBtn');
        this.exportBtn = document.getElementById('exportBtn');
        
        // File inputs
        this.imageInput = document.getElementById('imageInput');
        this.csvInput = document.getElementById('csvInput');
    }
    
    attachEventListeners() {
        // Sentiment buttons
        this.sentimentButtons.forEach(btn => {
            btn.addEventListener('click', () => {
                const sentiment = btn.dataset.sentiment;
                this.labelCurrentMeme(sentiment);
            });
        });
        
        // Navigation buttons
        this.prevBtn.addEventListener('click', () => this.previousMeme());
        this.skipBtn.addEventListener('click', () => this.nextMeme());
        
        // Action buttons
        this.loadBtn.addEventListener('click', () => this.imageInput.click());
        this.importBtn.addEventListener('click', () => this.csvInput.click());
        this.exportBtn.addEventListener('click', () => this.exportToCSV());
        
        // File inputs
        this.imageInput.addEventListener('change', (e) => this.loadImages(e));
        this.csvInput.addEventListener('change', (e) => this.importCSV(e));
        
        // Text input
        this.memeTextInput.addEventListener('input', () => {
            if (this.memes[this.currentIndex]) {
                const id = this.memes[this.currentIndex].id;
                if (this.labels[id]) {
                    this.labels[id].text = this.memeTextInput.value;
                }
            }
        });
        
        // Keyboard shortcuts
        document.addEventListener('keydown', (e) => {
            if (e.key === '1') this.labelCurrentMeme('Positive');
            if (e.key === '2') this.labelCurrentMeme('Neutral');
            if (e.key === '3') this.labelCurrentMeme('Negative');
            if (e.key === 'ArrowLeft') this.previousMeme();
            if (e.key === 'ArrowRight') this.nextMeme();
        });
    }
    
    loadImages(event) {
        const files = Array.from(event.target.files);
        
        if (files.length === 0) return;
        
        this.memes = [];
        this.currentIndex = 0;
        
        // Sort files by name (numeric)
        files.sort((a, b) => {
            const numA = parseInt(a.name.match(/\d+/)?.[0] || 0);
            const numB = parseInt(b.name.match(/\d+/)?.[0] || 0);
            return numA - numB;
        });
        
        files.forEach((file, index) => {
            const reader = new FileReader();
            
            reader.onload = (e) => {
                const id = index + 1;
                this.memes.push({
                    id: id,
                    filename: file.name,
                    dataUrl: e.target.result
                });
                
                // Initialize label if exists
                if (!this.labels[id]) {
                    this.labels[id] = {
                        text: '',
                        sentiment: null
                    };
                }
                
                // Update UI when all images are loaded
                if (this.memes.length === files.length) {
                    this.updateUI();
                    this.showMeme(0);
                }
            };
            
            reader.readAsDataURL(file);
        });
    }
    
    showMeme(index) {
        if (index < 0 || index >= this.memes.length) return;
        
        this.currentIndex = index;
        const meme = this.memes[index];
        
        // Update image
        this.memeImage.src = meme.dataUrl;
        this.memeImage.classList.add('visible');
        this.noMeme.classList.add('hidden');
        
        // Update ID
        this.currentIdSpan.textContent = meme.id;
        
        // Update text input
        const label = this.labels[meme.id];
        this.memeTextInput.value = label?.text || '';
        
        // Update sentiment buttons
        this.updateSentimentButtons(label?.sentiment);
        
        // Update navigation buttons
        this.prevBtn.disabled = index === 0;
        this.skipBtn.disabled = index === this.memes.length - 1;
    }
    
    updateSentimentButtons(selectedSentiment) {
        this.sentimentButtons.forEach(btn => {
            btn.classList.remove('selected');
            if (btn.dataset.sentiment === selectedSentiment) {
                btn.classList.add('selected');
            }
        });
    }
    
    labelCurrentMeme(sentiment) {
        if (this.memes.length === 0) return;
        
        const meme = this.memes[this.currentIndex];
        const text = this.memeTextInput.value.trim();
        
        if (!text) {
            alert('Please enter the meme text before labeling!');
            this.memeTextInput.focus();
            return;
        }
        
        // Save label
        this.labels[meme.id] = {
            text: text,
            sentiment: sentiment
        };
        
        // Update UI
        this.updateSentimentButtons(sentiment);
        this.updateStatistics();
        this.updateProgress();
        
        // Auto-advance to next meme
        setTimeout(() => {
            if (this.currentIndex < this.memes.length - 1) {
                this.nextMeme();
            }
        }, 300);
    }
    
    previousMeme() {
        if (this.currentIndex > 0) {
            this.showMeme(this.currentIndex - 1);
        }
    }
    
    nextMeme() {
        if (this.currentIndex < this.memes.length - 1) {
            this.showMeme(this.currentIndex + 1);
        }
    }
    
    updateProgress() {
        const labeled = Object.values(this.labels).filter(l => l.sentiment !== null).length;
        const total = this.memes.length;
        const percentage = total > 0 ? Math.round((labeled / total) * 100) : 0;
        
        this.labeledCount.textContent = labeled;
        this.totalCount.textContent = total;
        this.progressFill.style.width = `${percentage}%`;
        this.progressPercentage.textContent = `${percentage}%`;
    }
    
    updateStatistics() {
        const stats = {
            Positive: 0,
            Neutral: 0,
            Negative: 0
        };
        
        Object.values(this.labels).forEach(label => {
            if (label.sentiment && stats.hasOwnProperty(label.sentiment)) {
                stats[label.sentiment]++;
            }
        });
        
        this.positiveCount.textContent = stats.Positive;
        this.neutralCount.textContent = stats.Neutral;
        this.negativeCount.textContent = stats.Negative;
    }
    
    updateUI() {
        this.updateProgress();
        this.updateStatistics();
        
        if (this.memes.length === 0) {
            this.noMeme.classList.remove('hidden');
            this.memeImage.classList.remove('visible');
        }
    }
    
    exportToCSV() {
        if (this.memes.length === 0) {
            alert('No memes to export!');
            return;
        }
        
        // Check if all memes are labeled
        const unlabeled = this.memes.filter(meme => {
            const label = this.labels[meme.id];
            return !label || !label.sentiment || !label.text;
        });
        
        if (unlabeled.length > 0) {
            const proceed = confirm(
                `${unlabeled.length} meme(s) are not fully labeled. ` +
                `Do you want to export anyway?`
            );
            if (!proceed) return;
        }
        
        // Generate CSV content
        let csvContent = 'id,meme_text,sentiment\n';
        
        this.memes.forEach(meme => {
            const label = this.labels[meme.id];
            if (label && label.text && label.sentiment) {
                // Escape quotes in text
                const text = label.text.replace(/"/g, '""');
                csvContent += `${meme.id},"${text}",${label.sentiment}\n`;
            }
        });
        
        // Download CSV
        const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
        const link = document.createElement('a');
        const url = URL.createObjectURL(blob);
        
        link.setAttribute('href', url);
        link.setAttribute('download', 'amharic_memes.csv');
        link.style.visibility = 'hidden';
        
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        
        alert('CSV exported successfully!');
    }
    
    importCSV(event) {
        const file = event.target.files[0];
        if (!file) return;
        
        const reader = new FileReader();
        
        reader.onload = (e) => {
            try {
                const content = e.target.result;
                const lines = content.split('\n');
                
                // Skip header
                for (let i = 1; i < lines.length; i++) {
                    const line = lines[i].trim();
                    if (!line) continue;
                    
                    // Parse CSV line (simple parser, may need improvement for complex cases)
                    const match = line.match(/^(\d+),"(.+)",(\w+)$/);
                    if (match) {
                        const id = parseInt(match[1]);
                        const text = match[2].replace(/""/g, '"');
                        const sentiment = match[3];
                        
                        this.labels[id] = { text, sentiment };
                    }
                }
                
                // Update UI
                this.updateUI();
                if (this.memes.length > 0) {
                    this.showMeme(this.currentIndex);
                }
                
                alert('CSV imported successfully!');
            } catch (error) {
                alert('Error importing CSV: ' + error.message);
            }
        };
        
        reader.readAsText(file);
    }
}

// Initialize app when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    new MemeLabelingApp();
});
