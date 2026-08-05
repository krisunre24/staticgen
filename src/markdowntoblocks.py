def markdown_to_blocks(markdown):
    raw_blocks = markdown.split("\n\n")
    blocks = []
    for raw_block in raw_blocks:
        stripped = raw_block.strip()
        if stripped == "":
            continue
        blocks.append(stripped)
    return blocks
