from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
from prompts import system_prompt

model_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"


# Load tokenizer and model in float16
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(
    model_id,
    torch_dtype="auto",  # FP16 on GPU
    device_map="auto"
)

# Create a text generation pipeline
pipe = pipeline("text-generation", model=model, tokenizer=tokenizer)

user_question = "Best stocks in march month ?"
# Run a simple test
prompt = system_prompt.format(user_question = user_question) 
output = pipe(prompt, max_new_tokens=100, do_sample=True, temperature=0.1)

generated = output[0]["generated_text"]

if prompt in generated:
    response = generated.split("<|assistant|>\n", 1)[1]
else:
    response = generated  # fallback

print("🧠 Assistant:", response.strip())