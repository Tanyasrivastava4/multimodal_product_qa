#from transformers import AutoTokenizer, AutoModel
#import torch

# Load local model
#tokenizer = AutoTokenizer.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")
#model = AutoModel.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")

#def get_text_embedding(text):
 #   inputs = tokenizer(text, return_tensors='pt', truncation=True)
  #  with torch.no_grad():
   #     outputs = model(**inputs)
    # Mean pooling to get a single vector
   # return outputs.last_hidden_state.mean(dim=1).numpy()[0]

from sentence_transformers import SentenceTransformer

# Load model once globally
model = SentenceTransformer('all-MiniLM-L6-v2')

def get_text_embedding(text):
    """Return embedding vector for a given text."""
    return model.encode(text)
