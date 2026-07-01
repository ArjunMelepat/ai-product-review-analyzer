from transformers import pipeline

print("Loading Summarizer...")

summarizer = pipeline(
    "summarization",
    model="facebook/bart-large-cnn"
)


def generate_summary(text):

    if len(text) < 100:
        return "Not enough information to summarize."

    text = text[:3000]

    summary = summarizer(
        text,
        max_length=120,
        min_length=40,
        do_sample=False
    )

    return summary[0]["summary_text"]