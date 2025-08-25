
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_core.models import UserMessage

import utils
async def main():
    openai_model_client = OpenAIChatCompletionClient(
    model="gpt-4o-2024-08-06",
    api_key=utils.API_KEY, # Optional if you have an OPENAI_API_KEY environment variable set.
    )

    result = await openai_model_client.create([UserMessage(content="What is the capital of France?", source="user")])
    print(result)
    await openai_model_client.close()

import asyncio
asyncio.run(main())