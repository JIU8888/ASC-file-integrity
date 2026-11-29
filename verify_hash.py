import hashlib
from pathlib import Path

folder = Path(__file__).resolve().parent / "week3_files"
original_path = folder / "original.txt"
hash_path = folder / "original.sha256"

# 필요한 파일이 있는지 먼저 확인
if not original_path.is_file():
    print("검증 대상 파일이 없습니다:", original_path)
elif not hash_path.is_file():
    print("기준 해시값 파일이 없습니다:", hash_path)
else:
    # 현재 파일의 해시값 계산
    with open(original_path, "rb") as f:
        current_data = f.read()
    current_hash = hashlib.sha256(current_data).hexdigest()
    
    #이전에 저장한 기준 해시값 읽기
    with open(hash_path, "r", encoding="utf-8") as f:
        saved_hash = f.read().strip()

    print("저장된 기준값:", saved_hash)
    print("현재 해시값:", current_hash)

    if saved_hash == current_hash:
        print("검증 결과: 기준값과 일치")
    else:
        print("검증 결과: 변경 감지")
