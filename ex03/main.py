from load_image import ft_load
from zoom import zoom

def main():
   try:
       zoom("animal.jpeg", 400)

   except Exception as exc:
     print(f"Erreur attrapée: {exc}")

if __name__ == "__main__":
    main()