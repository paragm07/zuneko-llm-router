from src.router.intelligent_router import IntelligentRouter


def main():
    router = IntelligentRouter()

    prompts = [
        "Explain black holes simply.",
        "Explain black holes simply."  # same prompt again
    ]

    for prompt in prompts:
        print("\n" + "=" * 50)
        print("Prompt:", prompt)

        result = router.process_request(prompt)

        print("Response:", result["response"][:100])
        print("Trace:", result["trace"])


if __name__ == "__main__":
    main()
