import json
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

def generate_badges(metadata):
    badges = []


    if metadata.get("framework"):
        fw = metadata["framework"]
        badges.append(f"![framework](https://img.shields.io/badge/framework-{fw}-blue)")


    dep_count = len(metadata.get("dependencies", []))
    badges.append(f"![deps](https://img.shields.io/badge/dependencies-{dep_count}-yellow)")


    file_count = len(metadata.get("files", []))
    badges.append(f"![files](https://img.shields.io/badge/files-{file_count}-green)")

    return " ".join(badges)


def generate_readme(metadata):
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.1,
        max_output_tokens=100,
    )

    badges = generate_badges(metadata)

    prompt = ChatPromptTemplate.from_template(
        """
        You are a professional documentation generator.

        Write a fully polished README.md for this project.
        Include:
        - Project name as an H1
        - Auto-generated badges
        - Short description
        - Features (based on metadata)
        - Framework used
        - Project structure (render the tree beautifully)
        - How to run
        - Dependencies section
        - Highlight important Python functions/classes
        - Add "Code Snippets" section containing 5–10 lines from project
        - Credit author lightly

        RULES:
        - Must be valid GitHub markdown
        - Do NOT mention Gemini, AI, LangChain, or automation
        - Do NOT hallucinate files that aren't in metadata
        - Use ONLY this metadata:
        {metadata_json}

        BADGES:
        {badges}

        Return ONLY the README markdown. No backticks around entire output.
        """
    )

    prompt_value = prompt.invoke({
        "metadata_json": json.dumps(metadata, separators=(",", ":")),
        "badges": badges
    })

    response = llm.invoke(prompt_value)
    return response.content.strip()
