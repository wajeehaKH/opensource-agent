query = rewrite_query(question)

docs = retrieve_documents(query)

docs = rerank_documents(docs)

context = build_context(docs)

answer = llm.generate(question, context)

return answer