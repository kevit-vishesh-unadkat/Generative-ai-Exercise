import tiktoken

def analyze_tokens(text):
    # Load the tokenizer
    encoding=tiktoken.get_encoding("o200k_base")

    # convert text into token Id
    tokens=encoding.encode(text)

    # Convert token Id back into readable pieces
    token_pieces=[
        encoding.decode_single_token_bytes(token).decode(
            "utf-8",errors="replace"
        )
        for token in tokens
    ]

    print("\n========== TOKEN ANALYSIS ==========")
    print("Original text:", text)
    print("Total tokens:", len(tokens))

    print("\nToken breakdown:")

    for index, token in enumerate(token_pieces, start=1):
        print(f"{index}. {repr(token)}")

    return len(tokens)


analyze_tokens("Hello my name is vishesh unadkat and i am computer engineering student at vvp engineering college.")


