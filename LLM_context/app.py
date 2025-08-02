#Local context

from agents import Agent,Runner,function_tool,RunContextWrapper
import asyncio
from connection import config
from dataclasses import dataclass

@dataclass
class Userinfo:
    name:str
    userId:int

@function_tool
async def get_user_info(wrapper:RunContextWrapper["Userinfo"])->str:
        return f"User {wrapper.context.name}is 25 years old."

async def main():
    user_info = Userinfo(name = 'JIYA' , userId = 123456)
    
    agent = Agent[Userinfo](
        name = 'User_info_agent',
        instructions = 'Use the `get_user_info` tool and always only say exactly what the tool return.',
        tools =[get_user_info]
    )
    result = await Runner.run(
        starting_agent = agent,
        input= 'What is the age of user?',
        context= user_info,
        run_config=config
    )
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
