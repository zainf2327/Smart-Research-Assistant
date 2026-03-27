import asyncio
import os

from agents import (
    Agent,
    OpenAIChatCompletionsModel,
    Runner,
    AsyncOpenAI,
    set_tracing_disabled,
)
from dotenv import load_dotenv

def build_model() -> OpenAIChatCompletionsModel:
    """Use OpenAI-compatible Provider endpoint via OpenAI client."""
    api_key = os.getenv("API_KEY")
    base_url=os.getenv("base_url")
    model = os.getenv("model")
    
    if not api_key :
        raise ValueError(
            "Missing API_KEY. Add it to your .env file"
        )

    if not base_url:
        raise ValueError(
            "Missing base_url. Add it to your .env file"
        )

    if not model:
        raise ValueError(
            "Missing model. Add it to your .env file"
        )

    client = AsyncOpenAI(
        api_key=api_key,
        base_url=base_url,
    )

    return OpenAIChatCompletionsModel(
        model=model,
        openai_client=client,
    )


def build_agent() -> Agent:
    """Create a research-focused agent with structured output goals."""
    return Agent(
        name="TopicResearcher",
        instructions=(
            "You are a concise, insightful research assistant. "
            "Given a topic, provide interesting and useful information in plain English. "
            "Use this structure exactly:\n"
            "1) Topic Snapshot (2-3 lines)\n"
            "2) 5 Interesting Facts (numbered)\n"
            "3) Why This Topic Matters Today (3 bullet points)\n"
            "4) Common Misconceptions (2 items)\n"
            "5) What To Explore Next (3 practical next-step ideas)\n"
            "Keep the response factual, clear, and terminal-friendly."

        ),
        model=build_model()
    )





async def run_research(topic: str) -> str:
    agent = build_agent()
    result = await Runner.run(
        starting_agent=agent,
        input=(
            f"Research this topic deeply but clearly: {topic}. "
            "Focus on insights that are surprising, practical, and current."
        ),
    )
    return str(result.final_output)


def main() -> None:
    load_dotenv(override=True)

    # Disable tracing to avoid extra setup requirements.
    set_tracing_disabled(disabled=True)

    print("\t\t\t Smart Terminal Research Agent")
    print("=" * 50)

    topic = input("Enter a topic to research: ").strip()
    if not topic:
        print("Please provide a topic.")
        return

    print("\nResearching...\n")
    try:
        output = asyncio.run(run_research(topic))
    except Exception as exc:
        print(f"Error: {exc}")
        return
    print(f"Research Report : {topic}")
    print("=" * (17 + len(topic)))
    print(output)


if __name__ == "__main__":
    main()
