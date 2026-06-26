# Sentiment Analysis using Python (TextBlob)

A Python project that performs sentiment analysis on customer reviews using **TextBlob**. It classifies text into **Positive, Negative, or Neutral** based on sentiment polarity and provides summary statistics.

## Features
- Load reviews from CSV file
- Analyze sentiment using TextBlob
- Classify reviews as Positive, Negative, or Neutral
- Display full dataset with sentiment results
- Show sentiment distribution summary
- Save processed results into a new CSV file

## Technologies Used
- Python 3
- Pandas
- TextBlob

## Project Structure
```
Sentiment-Analysis/
│── reviews.csv
│── sentiment_analysis.py
│── sentiment_result.csv
```

## Installation
```bash
pip install pandas textblob
python -m textblob.download_corpora
```

## Usage
```bash
python sentiment_analysis.py
```

Make sure `reviews.csv` is in the same folder as the script.

## Output
- Sentiment classification for each review
- Count of Positive, Negative, Neutral reviews
- Saved file: `sentiment_result.csv`

## Author
**Aryan Sharma**

## License
This project is open-source and free to use.
