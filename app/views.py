from django.shortcuts import render
from .models_data import MODELS
from .utils.benchmark import run_benchmark, DEFAULT_PROMPT
from .utils.lang import detect_language


def playground(request):
    """Main playground view."""
    results = []
    user_input = ""
    selected_model = ""
    prompt_input = ""

    if request.method == "POST":
        user_input = request.POST.get("user_input", "")
        selected_model = request.POST.get("model", "")
        prompt_input = request.POST.get("prompt_text", "").strip()

        lang = detect_language(user_input)
        result = run_benchmark(selected_model, user_input, prompt_input or None)
        result["lang"] = lang
        results.append(result)

    context = {
        "models": MODELS,
        "results": results,
        "selected_model": selected_model,
        "user_input": user_input,
        "prompt_input": prompt_input,
        "default_prompt": DEFAULT_PROMPT,
    }
    return render(request, "playground.html", context)