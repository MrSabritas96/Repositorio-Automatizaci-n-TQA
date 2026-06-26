import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from infrastructure.models import CustomUser

def run():
    print("Setting up TQA credentials in database...")
    
    # 1. Admin
    admin = CustomUser.objects.filter(email='admin@gmail.com').first()
    if admin:
        admin.codigo_unico = 'ADM-00005'
        admin.set_password('Hospital123*')
        admin.is_active = True
        admin.save()
        print("Updated admin@gmail.com: code=ADM-00005, password=Hospital123*")
    else:
        print("Admin user not found!")

    # 2. Ingeniero
    ing = CustomUser.objects.filter(email='mchoque@gmail.com').first()
    if ing:
        ing.codigo_unico = 'ING-SIB-54321'
        ing.set_password('Hospital123*')
        ing.is_active = True
        ing.save()
        print("Updated mchoque@gmail.com: code=ING-SIB-54321, password=Hospital123*")
    else:
        print("Ingeniero user not found!")

    # 3. Jefe
    jefe = CustomUser.objects.filter(email='jmendoza@gmail.com').first()
    if jefe:
        jefe.codigo_unico = 'JEF-SIB-10023'
        jefe.set_password('Hospital123*')
        jefe.is_active = True
        jefe.save()
        print("Updated jmendoza@gmail.com: code=JEF-SIB-10023, password=Hospital123*")
    else:
        print("Jefe user not found!")

if __name__ == "__main__":
    run()
