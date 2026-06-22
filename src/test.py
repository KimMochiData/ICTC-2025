# 1) 사전 준비
# pip install --upgrade openai python-dotenv
import os, openai
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()                              # .env 파일에 OPENAI_API_KEY=sk-... 를 넣어두면 편해요
openai.api_key = os.environ["OPENAI_API_KEY"]

# 2) 프롬프트 파일(system) 읽기
PROMPT_PATH = Path("prompt/prompt_PBP.md") # 위치만 맞게 조정
system_msg = PROMPT_PATH.read_text(encoding="utf-8")

# 3) 샘플 PBP( user ) — 실제 txt 일부를 붙여보세요
pbp_sample = """
Batter #4: Rojas
Flied out to left fielder

Batter #4: Choi Hyoung-woo
Home run to right field (Distance: 115m / 375ft)
"""

messages = [
    {"role": "system", "content": system_msg},
    {"role": "user",   "content": pbp_sample}
]

# 4) GPT-4o(or 3.5) 호출
response = openai.ChatCompletion.create(
    model="gpt-4o-mini",   # → 조직 요금제/가용 모델에 맞게 바꾸세요
    messages=messages,
    temperature=0.0        # 변환 작업은 deterministic가 좋습니다
)

# 5) 결과 출력
print(response.choices[0].message.content.strip())