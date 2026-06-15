from dotenv import load_dotenv
from openai import OpenAI


def main():
    load_dotenv()

    client = OpenAI()
    response = client.responses.create(
        model="gpt-4.1-mini",
        input="Give me one practical Python AI app idea in two sentences.",
    )

    print(response.output_text)


if __name__ == "__main__":
    main()
