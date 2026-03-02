"""
main.py - Core logic for the Similar Things App for Kids
"""
from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from dotenv import load_dotenv
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import json
import os
import random
import numpy as np

load_dotenv()


class SimilarThingsApp:
    def __init__(self, data_path="kids_dataset.json"):
        if not os.path.exists(data_path):
            raise FileNotFoundError(f"Dataset not found at {data_path}.")
        with open(data_path, "r") as f:
            self.dataset = json.load(f)

        # Build TF-IDF matrix
        texts = [f"{item['item']} {item['category']} {item['description']}" for item in self.dataset]
        self.vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2))
        self.tfidf_matrix = self.vectorizer.fit_transform(texts)

        self.llm = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0.7)
        comparison_template = """
        You are a friendly and educational assistant for kids aged 5-10.
        I need you to explain the similarities between {item1} and {item2} in a way that's fun
        and easy for kids to understand.
        Information about {item1}: {desc1}
        Information about {item2}: {desc2}
        Explain 3-4 similarities between these two things. Keep your explanation simple,
        educational, and engaging for kids. Use short sentences and simple words.
        Start with "Let's see how {item1} and {item2} are similar!" and end with a fun fact.
        """
        self.comparison_prompt = PromptTemplate(
            template=comparison_template,
            input_variables=["item1", "desc1", "item2", "desc2"],
        )
        self.comparison_chain = LLMChain(
            llm=self.llm,
            prompt=self.comparison_prompt,
            verbose=False,
        )

    def find_similar_items(self, item_name, n=5):
        item_data = next((i for i in self.dataset if i["item"].lower() == item_name.lower()), None)
        if not item_data:
            return None, []

        idx = next(i for i, d in enumerate(self.dataset) if d["item"].lower() == item_name.lower())
        query_vec = self.tfidf_matrix[idx]
        scores = cosine_similarity(query_vec, self.tfidf_matrix).flatten()

        similar_indices = np.argsort(scores)[::-1]
        similar_items = []
        for i in similar_indices:
            if self.dataset[i]["item"].lower() != item_name.lower():
                similar_items.append(self.dataset[i])
            if len(similar_items) >= n:
                break
        return item_data, similar_items

    def compare_items(self, item1, item2):
        item1_data = next((i for i in self.dataset if i["item"].lower() == item1.lower()), None)
        item2_data = next((i for i in self.dataset if i["item"].lower() == item2.lower()), None)
        if not item1_data or not item2_data:
            return "Sorry, I couldn't find one of those items in my database."
        result = self.comparison_chain.invoke({
            "item1": item1_data["item"], "desc1": item1_data["description"],
            "item2": item2_data["item"], "desc2": item2_data["description"],
        })
        return result["text"]

    def get_random_items(self, n=5):
        return random.sample(self.dataset, min(n, len(self.dataset)))

    def get_items_by_category(self, category):
        return [i for i in self.dataset if i["category"].lower() == category.lower()]

    def get_all_categories(self):
        return sorted(set(i["category"] for i in self.dataset))

    def get_all_item_names(self):
        return sorted(i["item"] for i in self.dataset)