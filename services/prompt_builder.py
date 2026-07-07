def build_prompt(context, question, only_answer=False):
    context_text = "\n\n".join(context) if isinstance(context, list) else str(context)
    base = (
        "You are a concise, factual assistant. Use ONLY the information in the Context to answer the Question.\n\n"
        f"Context:\n{context_text}\n\nQuestion:\n{question}\n\n"
    )
    if only_answer:
        # Strict single-sentence output, only the sentence
        base += (
            'Respond with a single sentence that directly answers the question. '
            'Output ONLY that sentence with no additional text or formatting. '
            'If the answer cannot be found in the Context, reply exactly: "Information not available in provided resumes."'
        )
    else:
        base += (
            "Respond with a short, focused answer (1-4 bullet points or 1-3 sentences). Do NOT repeat full resumes or unrelated sections. "
            'If the answer cannot be found in the Context, reply: "Information not available in provided resumes." Keep the answer directly on-topic and avoid extra commentary.'
        )

    return base
