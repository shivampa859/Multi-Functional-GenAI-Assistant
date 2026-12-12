
import base64
from io import BytesIO

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI

from core.config import (
    GOOGLE_API_KEY,
    GEMINI_MODEL,
    MAX_OUTPUT_TOKENS,
    validate_api_key
)

from core.prompt_manager import get_image_captioning_prompt


def get_captioning_model():
    validate_api_key()

    return ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        google_api_key=GOOGLE_API_KEY,
        max_output_tokens=MAX_OUTPUT_TOKENS
    )


def convert_image_to_base64(image):
    if image is None:
        raise ValueError("No image was provided.")

    image_buffer = BytesIO()

    image.save(image_buffer, format="JPEG")

    image_bytes = image_buffer.getvalue()

    encoded_image = base64.b64encode(image_bytes).decode("utf-8")

    return f"data:image/jpeg;base64,{encoded_image}"


def extract_caption_text(response):
    content = response.content

    if isinstance(content, str):
        return content.strip()

    if isinstance(content, list):
        text_parts = []

        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                text_parts.append(item.get("text", ""))

        return "\n".join(text_parts).strip()

    raise ValueError("Gemini returned an unsupported response format.")


def generate_image_caption(image, caption_style="Detailed"):
    if image is None:
        raise ValueError("No image was provided.")

    system_prompt, human_prompt = get_image_captioning_prompt()

    prompt = human_prompt.format(
        caption_style=caption_style
    )

    image_data = convert_image_to_base64(image)

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(
            content=[
                {
                    "type": "text",
                    "text": prompt
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": image_data
                    }
                }
            ]
        )
    ]

    model = get_captioning_model()

    response = model.invoke(messages)

    caption = extract_caption_text(response)

    if not caption:
        raise ValueError("Gemini returned an empty caption.")

    return caption


def generate_multiple_caption_styles(image):
    caption_styles = ["Short", "Detailed", "Creative"]

    captions = {}

    for style in caption_styles:
        captions[style] = generate_image_caption(
            image=image,
            caption_style=style
        )

    return captions
