from transformers import MarianMTModel, MarianTokenizer

LANG_MODELS = {
    "Urdu": "Helsinki-NLP/opus-mt-en-ur",
    "Spanish": "Helsinki-NLP/opus-mt-en-es",
    "German": "Helsinki-NLP/opus-mt-en-de",
    "Hindi": "Helsinki-NLP/opus-mt-en-hi"
}

model_cache = {}

def load_model(lang):
    if lang not in model_cache:
        model_name = LANG_MODELS[lang]
        tokenizer = MarianTokenizer.from_pretrained(model_name)
        model = MarianMTModel.from_pretrained(model_name)
        model_cache[lang] = (tokenizer, model)
    return model_cache[lang]

def translate_text(text, lang):
    tokenizer, model = load_model(lang)
    tokens = tokenizer([text], return_tensors="pt", padding=True, truncation=True)
    output = model.generate(**tokens)
    return tokenizer.decode(output[0], skip_special_tokens=True)
