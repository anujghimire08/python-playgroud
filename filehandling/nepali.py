from pathlib import Path

path = Path("filehandling/nepali.txt")
path.write_text("नमस्ते Python", encoding="utf-8")


#  reading 
print(path.read_text(encoding="utf-8"))