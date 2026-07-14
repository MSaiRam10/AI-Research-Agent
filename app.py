import os
import asyncio
from agents import Agent, Runner, WebSearchTool
from dotenv import load_dotenv

load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")

research_agent = Agent(
    name="Research Agent",
    instructions="Thoroughly research the given topic and provide a comprehensive and structured summary.",
    model="gpt-4o-mini",
    tools=[WebSearchTool()],
)

summarizer_agent = Agent(
    name="Summarizer Agent",
    instructions="Summarize the given text in a clear and concise manner.",
    model="gpt-4o-mini",
)

report_writer_agent = Agent(
    name="Report Writer Agent",
    instructions="Write a comprehensive report based on the given research findings.",
    model="gpt-4o-mini",
)

async def main() -> None:
    while True:
        query = input("Enter your research query (or 'exit' to quit): ")
        if query.lower() == "exit":
            break
        research_result = await Runner.run(research_agent, query)
        print(research_result.final_output)

        summary_result = await Runner.run(summarizer_agent, research_result.final_output)

        report_result = await Runner.run(report_writer_agent, summary_result.final_output)
        print(report_result.final_output)

        with open(f"{query}.md", "w") as f:
            f.write(report_result.final_output)
        print(f"Report saved as {query}.md")

if __name__ == "__main__":
    asyncio.run(main())