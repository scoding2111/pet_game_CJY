# paths 모듈 역할: 이미지, 저장, 기타 모듈 파일의 위치 관리

import os #windows기능을 쓸 수 있게 해주는 모듈

# __file__: 이 코드가 작성된 파일(paths.py)의 경로
# abspath(): 경로를 전체 위치가 포한된 절대 경로로 변환
MODULE_FILE = os.path.abspath(__file__)

# dirname(): 상위 폴더 경로
# pet_pack 폴더
PACKAGE_DIR = os.path.dirname(MODULE_FILE)

# dirname()을 한 번 더 사용해 상위 폴더로 이동
# 프로그램 전체가 들어있는 프로젝트 폴더
BASE_DIR = os.path.dirname(PACKAGE_DIR)

IMAGE_PATH = os.path.join(BASE_DIR,'images','pet.png')


# 저장 파일의 전체 경로
SAVE_PATH = os.path.join(BASE_DIR, 'save.json')