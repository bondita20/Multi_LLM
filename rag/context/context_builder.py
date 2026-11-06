def build_context(
    retrieved_documents: list[dict]
) -> str:
    """
    Build a clean context string from retrieved documents.

    The context contains:
    - Source information
    - Location information
    - Retrieved text
    """

    if not retrieved_documents:
        return ""

    context_parts = []

    for index, document in enumerate(
        retrieved_documents,
        start=1
    ):

        text = document.get("text", "").strip()
        metadata = document.get("metadata", {})

        if not text:
            continue

        source = metadata.get(
            "source",
            "Unknown source"
        )

        page = metadata.get("page")

        if page is not None:
            location = f"Page {page}"
        else:
            paragraph = metadata.get("paragraph")
            section = metadata.get("section")
            line = metadata.get("line")

            location_parts = []

            if section is not None:
                location_parts.append(
                    f"Section: {section}"
                )

            if paragraph is not None:
                location_parts.append(
                    f"Paragraph: {paragraph}"
                )

            if line is not None:
                location_parts.append(
                    f"Line: {line}"
                )

            location = ", ".join(location_parts)

        if location:
            citation = f"{source} — {location}"
        else:
            citation = source

        context_parts.append(
            f"[Source {index}: {citation}]\n"
            f"{text}"
        )

    return "\n\n".join(context_parts)