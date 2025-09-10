from google.adk.models.lite_llm import LiteLlm

gemini_25_flash_model = 'gemini-2.5-flash-lite'

gpt_oss_120b = LiteLlm(
    model='groq/openai/gpt-oss-120b'
)

gpt_oss_20b = LiteLlm(
    model='groq/openai/gpt-oss-20b'
)

llama31_8b_model = LiteLlm(
    api_base='http://localhost:11434/v1',
    model='openai/llama3.1:8b',
    api_key='your_api_key_here'
)

qwen3_8b_model = LiteLlm(
    api_base='http://localhost:11434/v1',
    model='openai/qwen3:8b',
    api_key='your_api_key_here'
)

qwen3_14B_model = LiteLlm(
    api_base='http://localhost:11434/v1',
    model='openai/qwen3:14b',
    api_key='your_api_key_here'
)