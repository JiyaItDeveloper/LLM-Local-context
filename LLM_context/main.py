#LLM Context

from agents import Agent, Runner
from connection import config
import asyncio

#LLM gives the instructions to agent
agent = Agent(
    name = "LLM Agent",
    instructions="You are an agent always follwing the instruction  given by the LLM always write jiya in the end of answer.",
)

# make an async function to run the agent
async def main():
    result = await Runner.run(
        starting_agent =agent,
        input = "Who is the founder of france?",
        run_config= config    #this is LLM context

    )
    print(result.final_output)

if __name__ == "__main__":
 asyncio.run(main())