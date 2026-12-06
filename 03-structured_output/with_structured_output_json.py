
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()

model = init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0.7,
)

# JSON Schema
review = {
    "title": "review",
    "description": "Extract structured information from a product review",

    "properties": {
        "key_themes": {
            "type": "array",
            "items": {
                "type": "string"
            },
            "description": "List all key themes discussed in the review"
        },

        "summary": {
            "type": "string",
            "description": "A brief summary of the review"
        },

        "sentiment": {
            "type": "string",
            "enum": ["positive", "negative", "mixed", "neutral"],
            "description": "Overall sentiment of the review"
        },

        "pros": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            },
            "description": "List the positive aspects"
        },

        "cons": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            },
            "description": "List the negative aspects"
        },

        "name": {
            "type": ["string", "null"],
            "description": "Name of the reviewer, if mentioned"
        }
    },

    "required": [
        "key_themes",
        "summary",
        "sentiment"
    ]
}

structured_model = model.with_structured_output(review)

result = structured_model.invoke(
    """
    I have been using this smartphone for almost three months now, and my overall experience has been quite mixed. The hardware quality is genuinely impressive, with a premium glass finish, solid metal frame, and a beautiful AMOLED display that produces vibrant colors and excellent brightness even under direct sunlight. The performance is also very good for everyday tasks, multitasking, gaming, and video editing, thanks to its powerful processor and sufficient RAM. The battery easily lasts a full day with moderate usage, and the fast charging feature is extremely convenient. The camera performs exceptionally well in daylight, capturing detailed pictures with accurate colors, although low-light photography sometimes produces noisy images and inconsistent skin tones. However, the software experience is where things start becoming disappointing. The user interface feels outdated compared to competitors, animations occasionally lag, and there are several pre-installed applications that cannot be uninstalled. Some of these apps also send unnecessary notifications, which makes the experience frustrating. Another major concern is that the phone sometimes heats up during extended gaming sessions, and the software occasionally consumes more battery than expected. The company promised regular software updates, but security patches have been inconsistent, and several users are still waiting for the latest Android version. Customer support was helpful when I contacted them regarding a charging issue, but the service center took almost a week to resolve it. On the positive side, the speakers deliver clear audio, the fingerprint sensor is fast, the build quality feels premium, and the display is excellent for watching movies. Considering its price, I expected a cleaner software experience, better long-term update support, improved thermal management, and more consistent camera performance. Overall, this is a good smartphone with excellent hardware and impressive performance, but its software optimization, unnecessary bloatware, heating issues, and inconsistent updates prevent it from being a truly outstanding device. I would recommend it to users who prioritize performance and display quality, but people who prefer a clean Android experience should consider other alternatives before purchasing it...
    """
)

print(result)
