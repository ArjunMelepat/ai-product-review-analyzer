# OpinionIQ - AI Product Reputation Analyzer

A modern web application that analyzes product reputation by scraping YouTube comments and using machine learning to classify sentiment and extract key product aspects. Built with Flask, Chart.js, and transformers.

## Features

- **YouTube-Based Analysis**: Automatically searches for product videos and extracts comments
- **Sentiment Analysis**: Uses transformer models to classify comments as positive or negative
- **Dynamic Aspect Extraction**: Adapts to different product categories (smartphones, laptops, headphones, TVs, cameras, etc.)
- **Visual Analytics**:
  - Overall reputation score (0-100%)
  - Sentiment distribution chart
  - Aspect-wise breakdown of positive/negative mentions
  - Video-wise analysis with engagement metrics
- **Smart Product Recognition**: Automatically detects product category and selects appropriate features to analyze
- **Modern Responsive UI**: Minimalist, clean design with compact mobile-friendly layout
- **One-Click Re-analysis**: Analyze another product without refreshing the page

## Tech Stack

- **Backend**: Python 3.8+, Flask
- **ML/NLP**: 
  - `transformers` (HuggingFace) for sentiment analysis
  - `youtube-api` for video discovery and comments
- **Frontend**: HTML5, CSS3, Bootstrap 5, Chart.js
- **Testing**: pytest

## Project Structure

```
.
├── app.py                      # Flask app entry point
├── analyzer.py                 # Main analysis orchestration
├── youtube_api.py              # YouTube data collection
├── comments.py                 # YouTube comment extraction
├── sentiment.py                # Sentiment classification
├── aspects.py                  # Aspect extraction (product-aware)
├── summary.py                  # Summary generation
├── chunker.py                  # Text chunking utilities
├── config.py                   # Configuration
├── templates/
│   ├── index.html              # Landing page
│   └── result.html             # Results page
├── static/
│   └── style.css               # Custom stylesheet (minimalist UI)
├── model/                      # Pre-trained models storage
├── requirements.txt            # Python dependencies
└── test_*.py                   # Unit tests
```

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd "Ai Product Review"
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # Windows
   # or: source venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Set up your YouTube API credentials:

1. Get a Google API key from [Google Cloud Console](https://console.cloud.google.com/)
2. Add it to `config.py` or as an environment variable:
   ```python
   YOUTUBE_API_KEY = "your_api_key_here"
   ```

## Running the App

**Development server:**
```bash
python app.py
```

Open your browser and navigate to:
```
http://127.0.0.1:5000/
```

**With debug mode:**
```bash
export FLASK_ENV=development  # macOS/Linux
set FLASK_ENV=development     # Windows
python app.py
```

## Usage

1. Visit the homepage
2. Enter a product name (e.g., "iPhone 15", "MacBook Pro", "Sony WH-1000XM5")
3. Click "Analyze product"
4. View comprehensive analytics:
   - Overall reputation score
   - Positive vs negative sentiment breakdown
   - Key aspects analysis (features vary by product type)
   - Video-wise breakdown

## How It Works

### Analysis Pipeline

1. **Video Discovery**: Searches YouTube for product reviews
2. **Comment Collection**: Extracts comments from the top videos
3. **Sentiment Classification**: Uses transformer models to classify each comment as positive/negative
4. **Aspect Extraction**: Identifies product features mentioned (product-aware keyword matching)
5. **Aggregation**: Compiles overall reputation score, aspect scores, and summaries
6. **Visualization**: Renders interactive charts and insights

### Product-Aware Aspect Mapping

The analyzer automatically selects relevant aspects based on product type:

- **Smartphones**: Camera, Battery, Display, Performance, Price
- **Laptops**: Battery, Performance, Display, Keyboard, Price
- **Headphones**: Sound, Comfort, Battery, Connectivity
- **TVs**: Picture, Sound, Smart TV, Price
- **Cameras**: Image Quality, Lens, Battery
- **Other Products**: Quality, Price, Features, Support (fallback)

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Homepage with product search form |
| `/analyze` | POST | Analyze a product (form: `product` name) |

## Testing

Run the test suite:
```bash
pytest -q
```

Run specific tests:
```bash
pytest test_app.py -v
```

## Limitations

- Requires valid YouTube API credentials
- Analysis limited to publicly available videos and comments
- Model performance depends on comment language (optimized for English)
- Rate-limited by YouTube API quotas
- Large products with many videos may take longer to analyze

## Future Enhancements

- [ ] Multi-language support
- [ ] Alternative data sources (Twitter, Reddit, product review sites)
- [ ] User-defined aspect extraction
- [ ] Trend analysis over time
- [ ] Export reports (PDF, CSV)
- [ ] Advanced filtering (date range, language, video channel)
- [ ] Real-time streaming analysis

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Push and open a pull request

## License

MIT License - feel free to use and modify.

## Support

For issues or questions:
- Check existing GitHub issues
- Review the project documentation
- Contact the development team

---

**Built with ❤️ using Flask, transformers, and Chart.js**
