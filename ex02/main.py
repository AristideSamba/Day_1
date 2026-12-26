from load_image import ft_load

def main():
   try:
       print(ft_load("landscape.jpg"))

   except (TypeError, ValueError, FileNotFoundError) as exc:
     print(f"Erreur attrapée: {exc}")

if __name__ == "__main__":
    main()