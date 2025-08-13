import lmstudio
from PIL import Image
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam

from mapping.utils import map_xy_to_dms
from mapping.prompts import user_prompt

def make_map(model: str, dims: tuple[int, int]) -> Image:
    client = lmstudio.get_default_client("localhost:1234")
    model = client.llm.model(model)

    image = Image.new("RGB", dims)
    image.show()

    for y in range(dims[1]):
        for x in range(dims[0]):
            chat = lmstudio.Chat()
            coords = map_xy_to_dms(dims, (x, y))
            print(coords)
            prompt = user_prompt.format(coords=coords)
            chat.add_user_message(prompt)
            response = model.respond(chat)

            if str(response) == "Land":
                image.putpixel((x, y), (0, 255, 0))
            else:
                image.putpixel((x, y), (0, 0, 255))

            print(str(response))
        image.show()

def make_map_openai(model: str, dims: tuple[int, int], client: OpenAI) -> Image:
    image = Image.new("RGB", dims)
    
    for y in range(dims[1]):
        for x in range(dims[0]):
            coords = map_xy_to_dms(dims, (x,y))
            messages: list[ChatCompletionMessageParam] = [
                { "role": "user", "content": user_prompt.format(coords=coords)}
            ]

            try:
                response = client.chat.completions.create(
                    model=model,
                    messages=messages
                )

                raw = response.choices[0].message.content
                if raw is None:
                    raise TypeError("Response is none")
                print(coords)
                final = raw.rpartition(".")[-1]
                print(final)
            except Exception as e:
                raise Exception(f"Error getting response: {e}")
            
            if final == "Land":
                image.putpixel((x, y), (0, 255, 0))
                print("Land")
            else:
                print("Water")
                image.putpixel((x, y), (0, 0, 255))
        image.show()
    
    return image

if __name__ == "__main__":
    from dotenv import load_dotenv
    from os import getenv

    load_dotenv()
    CEREBRAS_KEY = getenv("CEREBRAS_API_KEY")    

    dims = (100, 50)
    model = "openai/gpt-oss-20b"
    client = OpenAI(base_url="http://localhost:1234/v1", api_key=CEREBRAS_KEY)

    map = make_map_openai(model, dims, client)
    map.show()
    map.save("map.png")