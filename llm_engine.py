from llama_cpp import Llama

llm = Llama(
    model_path="models2/phi-3-mini.gguf",  
    n_ctx=2048,
    verbose=False
)

def ask_llm(prompt):
    print("LLM Called")
    try:
        response = llm(
            prompt,
            max_tokens=200,
            temperature=0.2,
            stop=["</s>"]
        )
        print("LLM finished")
        text = response["choices"][0]["text"].strip()
        return text if text else "Could not generate explanation from the given context."
    
    except Exception as e:
        return "LLM failed to generate explanation."
    


