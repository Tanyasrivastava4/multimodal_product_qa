#import streamlit as st
#from src.search import hybrid_search
#from PIL import Image

#st.set_page_config(page_title="Multimodal Product Search", layout="wide")
#st.title("🛍️ Multimodal Product Q&A")

#st.write("Search products by text or image!")

# Text query
#text_query = st.text_input("Enter your search query:")

# Image query
#uploaded_file = st.file_uploader("Or upload an image:", type=["jpg", "png", "jpeg"])

#results = []

#if st.button("Search"):
 #   if text_query:
  #      results = hybrid_search(query=text_query)
   # elif uploaded_file:
    #    image = Image.open(uploaded_file).convert("RGB")
     #   results = hybrid_search(image=image)
   # else:
    #    st.warning("Please enter a text query or upload an image.")

# Display results
#if results:
 #   for product in results:
  #      st.image(product["image_path"], width=150)
   #     st.write(f"**Name:** {product['name']}")
    #    st.write(f"**Price:** ${product['price']}")
     #   st.write("---")
import streamlit as st
from src.search import hybrid_search

st.title("🛍️ Multimodal Product Q&A")

text_query = st.text_input("Enter your search query:")
uploaded_file = st.file_uploader("Or upload an image:", type=["jpg", "png", "jpeg"])

if st.button("Search"):
    if text_query:
        results = hybrid_search(text_query)
        for r in results:
            st.write(r.payload)
    elif uploaded_file:
        st.warning("Image search not implemented yet.")
    else:
        st.warning("Please enter a query or upload an image.")

