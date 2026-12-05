# 파일 역할 : 창 생성, 버튼 입력, 상태 표시
import tkinter as tk
from pet_pack.character import Pet
from pet_pack.paths import IMAGE_PATH
from pet_pack.storage import save_pet, load_pet

# 캐릭커와 펫 생성
pet = Pet()
window = tk.Tk()
window.geometry("360x490")

# PhotoImage : PNG 읽기
picture = tk.PhotoImage(master=window, file=IMAGE_PATH)
tk.Label(window, image=picture).pack(pady=10)
status = tk.Label(window,font=("",14)) #save.json에 기록된 데이터를 가져와서 표시할 label
status.pack(pady=5)


name_label = tk.Label(window, text='펫 이름 (1~12자)')
name_label.pack()
# Entry: 입력칸 
name_entry = tk.Entry(window, width=20)#/ insert: 기본값 입력
name_entry.insert(0, pet.name)
name_entry.pack(pady=3)

notice =tk.Label(window,text='이름 입력 후 이름 변경 선택')
notice.pack(pady=5)

def refresh():
    status.config(text=f'{pet.name} l 에너지 {pet.energy}')
    window.title(f'{pet.name}돌보기')

def rename():
    # get: 입력값 읽기 / rename:검사 후 이름 변경
    if pet.rename(name_entry.get()):
        name_entry.delete(0, tk.END) #입력창 전체 지우기
        name_entry.insert(0, pet.name) #정리된 이름 표시
        refresh()
        notice.config(text='이름 변경 완료: 저장 버튼으로 기록')
    else:
        notice.config(text='앞뒤 공백 제외 1~12문자 입력')

def feed():
    pet.feed()
    refresh()
    notice.config(text='밥먹기 완료')

def play():
    pet.play()
    refresh()
    notice.config(text='놀기 완료')

def save():
    try:
        save_pet(pet)
        notice.config(text='저장완료')
    except OSError:
        notice.config(text='저장 실패: 폴더 권한 확인')

def load():
    try:
        load_pet(pet)
        name_entry.delete(0, tk.END)
        name_entry.insert(0,pet.name)
        refresh()
        notice.config(text='불러오기 완료')
    except FileNotFoundError:
        notice.config(text='저장 파일 없음: 먼저 저장')
    except (OSError,ValueError):
        notice.config(text='불러오기 실패:저장 파일 확인')

def decrease_energy():
    # 에너지 1감소, 최소0
    pet.energy = max(0, pet.energy-1)
    # 화면 갱신
    refresh()
    # 1000ms(1초) 뒤 다시 실행
    window.after(1000,decrease_energy)

tk.Button(window, text='이름변경',command=rename, width=20).pack(pady=2)
tk.Button(window, text='밥주기',command=feed, width=20).pack(pady=2)
tk.Button(window, text='놀기',command=play, width=20).pack(pady=2)
tk.Button(window, text='저장',command=save, width=20).pack(pady=2)
tk.Button(window, text='불러오기',command=load, width=20).pack(pady=2)

refresh()
window.after(5000, decrease_energy)
window.mainloop()