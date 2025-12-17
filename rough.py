from utils.itinerary_helper import build_itinerary_prompt, validate_inputs
from utils.llm_client import GeminiClient

destination = "Solapur"
budget = "Medium"
travellers = 2
days = 7

valid, msg = validate_inputs(destination, budget, travellers, days)
print("Valid:", valid, "Msg:", msg)

if valid:
    prompt = build_itinerary_prompt(destination, budget, travellers, days)
    client = GeminiClient()
    result = client.ask(prompt)
    print(result)

else:
    print("Validation failed")