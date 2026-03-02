"""
data_generator.py - Generates a kid-friendly dataset using LangChain + Groq
"""

from langchain_groq import ChatGroq
from langchain.output_parsers import CommaSeparatedListOutputParser
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
import json
import os

load_dotenv()


def generate_kids_dataset():
    """Generate a dataset of items for the kids app"""

    categories = [
        "animals", "fruits", "vehicles", "musical instruments",
        "sports", "dinosaurs", "planets", "occupations"
    ]

    llm = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0.7)
    output_parser = CommaSeparatedListOutputParser()

    item_prompt = PromptTemplate(
        template=(
            "Generate a list of 10 specific {category} that kids aged 5-10 would recognize. "
            "Return them as a comma-separated list without numbers or explanations. "
            "Be specific (e.g., 'golden retriever' not just 'dog')."
        ),
        input_variables=["category"],
        output_parser=output_parser,
    )

    description_prompt = PromptTemplate(
        template=(
            "Give a simple, kid-friendly, 2-3 sentence description of {item} that a "
            "5-10 year old would understand. Keep it educational but fun."
        ),
        input_variables=["item"],
    )

    dataset = []

    for category in categories:
        print(f"Generating items for category: {category}")
        raw_items = llm.invoke(item_prompt.format(category=category))
        items = output_parser.parse(raw_items.content)

        for item in items:
            item = item.strip()
            if not item:
                continue
            print(f"  - Getting description for: {item}")
            description = llm.invoke(description_prompt.format(item=item))
            dataset.append({
                "item": item,
                "category": category,
                "description": description.content.strip(),
            })

    with open("kids_dataset.json", "w") as f:
        json.dump(dataset, f, indent=2)

    print(f"\n✅ Dataset generated with {len(dataset)} items → kids_dataset.json")
    return dataset


if __name__ == "__main__":
    generate_kids_dataset()
