from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


class SentimentService:

    def __init__(self):
        self.analyzer = SentimentIntensityAnalyzer()

    def analyze_text(self, text):

        score = self.analyzer.polarity_scores(text)

        compound = score["compound"]

        if compound >= 0.2:
            label = "positive"

        elif compound <= -0.2:
            label = "negative"

        else:
            label = "neutral"

        return {
            "score": compound,
            "label": label
        }