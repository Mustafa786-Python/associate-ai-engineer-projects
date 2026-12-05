#In this summarization new text is generated while preserving the main idea
# Create the summarization pipeline
from transformers import pipeline

summarizer = pipeline(task="text-generation", model="cnicu/t5-small-booksum", max_new_tokens = 100)

original_text = """

Alhamdulillah — with the blessing and mercy of Allah, I have successfully completed the "Working with the OpenAI API" course on DataCamp. This milestone, though it may appear small in the grand scheme of a long learning journey, carries deep meaning for me. It represents not just the acquisition of technical knowledge, but the discipline of showing up consistently, the patience to work through confusion, and the gratitude of being able to learn something new. Every course completed is a reminder that progress is rarely dramatic; it is quiet, cumulative, and built one small step at a time.

When I began this course, I had a basic curiosity about how AI models actually work beyond the surface level. Like most people, I had interacted with AI tools — chatting with models, asking questions, generating content — without truly understanding what was happening behind the scenes. This course peeled back that curtain. I learned how to send requests to an OpenAI model, how to structure those requests properly, and how to interpret the responses that come back. I learned about the temperature variable — that subtle but powerful setting that controls how creative or predictable a model's output will be. I learned about max completion tokens, and how setting limits helps keep responses focused and efficient. I also learned about the different roles we can assign to an AI model — system, user, and assistant — and how those roles shape the entire interaction. These concepts, which once seemed abstract, are now concrete tools I can use.

What struck me most during this course was the realization that AI is not magic. It is a system — a complex, powerful, but ultimately understandable system. And once you understand how something works, you stop fearing it and start using it. That shift in perspective is perhaps the most valuable thing I have gained from this experience. I no longer see AI as a black box. I see it as a tool — one that, when used with intention and understanding, can amplify human capability rather than replace it.

I am grateful to Allah for granting me the ability, the focus, and the opportunity to continue learning. Not everyone has access to education, to the internet, to the time, or to the peace of mind required to sit down and study. Every course completed is a blessing, and I do not take that lightly. I am also grateful to DataCamp for making high-quality, structured content accessible to learners around the world. Platforms like this democratize education in a way that was unimaginable just a few decades ago. The fact that a student in Pakistan can learn the same concepts as someone in Silicon Valley, at their own pace and on their own schedule, is something worth acknowledging with gratitude.

This completion is also a reminder of the power of consistency. I did not complete this course in a single burst of motivation. I completed it through small, daily practice — a little bit here, a little bit there, until the pieces came together. There is a quiet magic in daily effort. It compounds. It builds. It turns ordinary days into meaningful progress. I have learned that consistency is not about intensity; it is about showing up, even when the steps are small. And over time, those small steps add up faster than expected.

Now, as I close this chapter, I am already choosing my next course. The journey does not stop here. If anything, this completion has only increased my appetite to learn more. The field of AI is vast, and there is so much more to explore — machine learning, deep learning, natural language processing, computer vision, and beyond. Each course is a stepping stone, and I am committed to continuing this path.

To anyone reading this who is on their own learning journey: keep going. The progress may feel slow. The finish line may feel distant. But every small step counts. Every lesson learned is an investment in your future self. And one day, you will look back and realize how far you have come.

Alhamdulillah for the ability to learn. Alhamdulillah for the opportunity to grow. And here's to the next milestone — with gratitude, consistency, and a clear sense of purpose.
"""

# Summarize the text
summary_text = summarizer(original_text)

# Compare the length
print(f"Original text length: {len(original_text)}")
print(f"Summary length: {len(summary_text[0]['summary_text'])}")