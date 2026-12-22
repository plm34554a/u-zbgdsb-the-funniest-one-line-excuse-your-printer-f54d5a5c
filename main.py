import os

LINE = (
    "Error 13.20: I stopped on page 1 of your visa form, not page 9; "
    "in March you fed me a gas-station receipt and called it 'close enough to A4.'"
)

assert 1 <= len(LINE) <= 160, len(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
