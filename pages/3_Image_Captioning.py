import streamlit as st

from modules.image_captioning.image_processor import (
    validate_image,
    load_image
)
from modules.image_captioning.caption_generator import (
    generate_image_caption,
    generate_multiple_caption_styles
)


st.title("Image Captioning")

st.write(
    "Upload an image and use Gemini to generate a description "
    "of its visual content."
)

uploaded_image = st.file_uploader(
    "Upload Image",
    type=["jpg", "jpeg", "png"]
)

caption_style = st.selectbox(
    "Select Caption Style",
    ["Short", "Detailed", "Creative"],
    index=1
)

if uploaded_image is not None:
    try:
        validate_image(uploaded_image)

        image = load_image(uploaded_image)

        st.image(
            image,
            caption="Uploaded Image",
            use_container_width=True
        )

        st.write(
            f"Image dimensions: {image.width} × {image.height}"
        )

        if st.button("Generate Caption", type="primary"):
            with st.spinner("Generating image caption..."):
                caption = generate_image_caption(
                    image=image,
                    caption_style=caption_style
                )

            st.subheader("Generated Caption")
            st.write(caption)

            st.download_button(
                label="Download Caption",
                data=caption,
                file_name="image_caption.txt",
                mime="text/plain"
            )

        if st.button("Generate All Caption Styles"):
            with st.spinner("Generating multiple captions..."):
                captions = generate_multiple_caption_styles(image)

            st.subheader("Generated Captions")

            for style, caption in captions.items():
                with st.expander(f"{style} Caption", expanded=True):
                    st.write(caption)

            report = "\n\n".join(
                f"{style} Caption:\n{caption}"
                for style, caption in captions.items()
            )

            st.download_button(
                label="Download All Captions",
                data=report,
                file_name="image_captions.txt",
                mime="text/plain"
            )

    except Exception as error:
        st.error(f"Unable to process image: {error}")
