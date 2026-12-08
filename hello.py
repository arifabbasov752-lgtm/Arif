import json
import os

DATABASE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "patients.json"
)


# DATABASE

def load_patients():
    if not os.path.exists(DATABASE):
        save_patients([])
        return []

    with open(DATABASE, "r", encoding="utf-8") as file:
        content = file.read().strip()

    if not content:
        save_patients([])
        return []

    try:
        patients = json.loads(content)

        if not isinstance(patients, list):
            print("JSON formatı yanlışdır!")
            raise SystemExit

        return patients

    except json.JSONDecodeError:
        print("JSON faylında xəta var!")
        print("patients.json faylını yoxlayın!")
        raise SystemExit


def save_patients(patients):
    with open(DATABASE, "w", encoding="utf-8") as file:
        json.dump(patients, file, indent=4, ensure_ascii=False)


# TELEFON YOXLANISI

def get_phone():
    while True:
        telefon = input("Telefon: ")

        if telefon.isascii() and telefon.isdigit():
            return telefon

        print("Telefon yalnız rəqəm olmalıdır!")


# YAS YOXLANISI

def get_age():
    while True:
        yas = input("Yaş: ")

        if yas.isascii() and yas.isdigit():
            return int(yas)

        print("Yaş yalnız rəqəm olmalıdır!")


# QEYDIYYAT

def register():
    patients = load_patients()

    print("\n--- QEYDIYYAT ---")

    username = input("Username: ").strip().lower()

    if username == "" or username == "admin":
        print("Bu username qəbul edilmir!")
        return

    for patient in patients:
        if patient["username"].lower() == username:
            print("Bu istifadəçi adı artıq mövcuddur!")
            return

    ad = input("Ad: ")
    soyad = input("Soyad: ")
    password = input("Şifrə: ")

    if not password.strip():
        print("Şifrə boş ola bilməz!")
        return

    telefon = get_phone()
    yas = get_age()
    xestelik = input("Xəstəlik: ")

    patient = {
        "username": username,
        "ad": ad,
        "soyad": soyad,
        "password": password,
        "telefon": telefon,
        "yas": yas,
        "xestelik": xestelik,
        "status": "Müalicə olunmayıb"
    }

    patients.append(patient)
    save_patients(patients)

    print("Qeydiyyat uğurla tamamlandı!")


# PROFIL GOSTER

def show_profile(patient):
    print("\n--- PROFIL ---")
    print("Username:", patient["username"])
    print("Ad:", patient["ad"])
    print("Soyad:", patient["soyad"])
    print("Telefon:", patient["telefon"])
    print("Yaş:", patient["yas"])
    print("Xəstəlik:", patient["xestelik"])
    print("Status:", patient["status"])


# MELUMATLARI DEYIS

def update_profile(patient, patients):
    print("\n--- MELUMATLARI DEYIS ---")

    patient["ad"] = input("Yeni ad: ")
    patient["soyad"] = input("Yeni soyad: ")
    patient["telefon"] = get_phone()
    patient["yas"] = get_age()

    yeni_xestelik = input("Xəstəlik: ")

    if yeni_xestelik != patient["xestelik"]:
        patient["status"] = "Müalicə olunmayıb"

    patient["xestelik"] = yeni_xestelik

    save_patients(patients)

    print("Məlumatlar uğurla yeniləndi!")


# SIFRENI DEYIS

def change_password(patient, patients):
    old_password = input("Köhnə şifrə: ")

    if old_password != patient["password"]:
        print("Köhnə şifrə yanlışdır!")
        return

    new_password = input("Yeni şifrə: ")

    if not new_password.strip():
        print("Şifrə boş ola bilməz!")
        return

    confirm_password = input("Yeni şifrəni təkrar daxil edin: ")

    if new_password != confirm_password:
        print("Şifrələr eyni deyil!")
        return

    patient["password"] = new_password

    save_patients(patients)

    print("Şifrə uğurla dəyişdirildi!")


# HESABI SIL

def delete_account(patient, patients):
    password = input("Şifrənizi daxil edin: ")

    if password != patient["password"]:
        print("Şifrə yanlışdır!")
        return False

    confirm = input("Hesabı silmək istəyirsiniz? (beli/xeyr): ")

    if confirm.lower() != "beli":
        print("Əməliyyat ləğv edildi!")
        return False

    patients.remove(patient)

    save_patients(patients)

    print("Hesab uğurla silindi!")

    return True


# XESTE PANELI

def patient_panel(patient, patients):

    while True:
        print("\n===== XESTE PANELI =====")
        print("1. Profilə bax")
        print("2. Məlumatları dəyiş")
        print("3. Şifrəni dəyiş")
        print("4. Hesabı sil")
        print("0. Çıxış")

        choice = input("Seçim edin: ")

        if choice == "1":
            show_profile(patient)

        elif choice == "2":
            update_profile(patient, patients)

        elif choice == "3":
            change_password(patient, patients)

        elif choice == "4":
            if delete_account(patient, patients):
                break

        elif choice == "0":
            print("Hesabdan çıxıldı!")
            break

        else:
            print("Yanlış seçim!")


# BUTUN XESTELERI GOSTER

def show_all_patients(patients):

    if not patients:
        print("Xəstə tapılmadı!")
        return

    print("\n--- BUTUN XESTELER ---")

    for patient in patients:
        show_profile(patient)
        print("------------------------")

    print("Xəstələrin ümumi sayı:", len(patients))


# XESTENI TAP

def find_patient(patients, username):

    for patient in patients:
        if patient["username"].lower() == username.lower():
            return patient

    return None


# ADMIN XESTENI SIL

def admin_delete_patient(patients):

    username = input("Xəstənin username-i: ").strip()

    patient = find_patient(patients, username)

    if patient is None:
        print("Xəstə tapılmadı!")
        return

    show_profile(patient)

    confirm = input("Xəstəni silmək istəyirsiniz? (beli/xeyr): ")

    if confirm.lower() == "beli":
        patients.remove(patient)
        save_patients(patients)

        print("Xəstə uğurla silindi!")

    else:
        print("Əməliyyat ləğv edildi!")


# ADMIN XESTENI YENILE

def admin_update_patient(patients):

    username = input("Xəstənin username-i: ").strip()

    patient = find_patient(patients, username)

    if patient is None:
        print("Xəstə tapılmadı!")
        return

    update_profile(patient, patients)


# MUALICE STATUSUNU DEYIS

def mark_as_treated(patients):

    username = input("Xəstənin username-i: ").strip()

    patient = find_patient(patients, username)

    if patient is None:
        print("Xəstə tapılmadı!")
        return

    patient["status"] = "Müalicə olunub"

    save_patients(patients)

    print("Xəstə müalicə olunmuş olaraq qeyd edildi!")


# ADMIN PANELI

def admin_panel():

    patients = load_patients()

    while True:
        print("\n===== ADMIN PANELI =====")
        print("1. Bütün xəstələri göstər")
        print("2. Xəstəni sil")
        print("3. Xəstəni yenilə")
        print("4. Müalicə olundu olaraq qeyd et")
        print("0. Çıxış")

        choice = input("Seçim edin: ")

        if choice == "1":
            show_all_patients(patients)

        elif choice == "2":
            admin_delete_patient(patients)

        elif choice == "3":
            admin_update_patient(patients)

        elif choice == "4":
            mark_as_treated(patients)

        elif choice == "0":
            print("Admin panelindən çıxıldı!")
            break

        else:
            print("Yanlış seçim!")


# DAXIL OL

def login():

    print("\n--- DAXIL OL ---")

    username = input("Username: ").strip().lower()
    password = input("Password: ")

    if username == "admin" and password == "admin":
        print("Admin panelinə xoş gəlmisiniz!")
        admin_panel()
        return

    patients = load_patients()

    patient = find_patient(patients, username)

    if patient is not None and patient["password"] == password:
        print("Xoş gəlmisiniz,", patient["ad"])

        patient_panel(patient, patients)

    else:
        print("Username və ya şifrə yanlışdır!")


# ESAS MENYU

def main():

    load_patients()

    while True:
        print("\n===== XESTEXANA SISTEMI =====")
        print("1. Daxil ol")
        print("2. Qeydiyyat")
        print("0. Çıxış")

        choice = input("Seçim edin: ")

        if choice == "1":
            login()

        elif choice == "2":
            register()

        elif choice == "0":
            print("Proqram bağlandı!")
            break

        else:
            print("Yanlış seçim!")


if __name__ == "__main__":
    main() 