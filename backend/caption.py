from transformers import BlipProcessor
from transformers import BlipForConditionalGeneration
from PIL import Image


processor = BlipProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)


def generate_caption(image_path):

    image = Image.open(image_path)

    inputs = processor(
        images=image,
        return_tensors="pt"
    )

    output = model.generate(**inputs)

    caption = processor.decode(
        output[0],
        skip_special_tokens=True
    )

    return caption


if __name__ == "__main__":

    result = generate_caption(
        "uploads/test.jpg"
    )

    print(result)              