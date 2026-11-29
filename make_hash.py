import hashlib
from pathlib import Path

# 이 프로그램 옆에 실습 폴더 준비
folder = Path(__file__).resolve().parent / "week3_files"
folder.mkdir(exist_ok=True)

original_path = folder / "original.txt"
backup_path = folder / "original_backup.txt"
hash_path = folder / "original.sha256"

# 이미 저장한 기준값은 유지
if hash_path.exists():
    print("기준값이 이미 있습니다. 기존 기준값을 유지합니다.")
    print("검증하려면 veirfy_hash.py를 실행하세요.")
else:
    # 처음 실행할 때 사용할 원본 파일 준비
    if not original_path.exists():
        with open(original_path, "wb") as f:
            f.write(b"ASC project\n")

    # 원본 파일 읽기
    with open(original_path, "rb") as f:
        original_data = f.read()

    # 나중에 원본을 복구할 수 있도록 백업
    with open(backup_path, "wb") as f:
        f.write(original_data)

    # 기준 해시값을 계산하고 텍스트 파일에 저장
    original_hash = hashlib.sha256(original_data).hexdigest()
    with open(hash_path, "w", encoding="utf-8") as f:
        f.write(original_hash + "\n")

    print("실습 폴더:", folder)
    print("기준 해시값:", original_hash)
    print("원본·백·기준값 파일 준비 완료")
