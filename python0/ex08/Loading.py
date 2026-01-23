

def ft_tqdm(lst: range):
    """tqdm est un générateur qui : itère sur un iterable
    (ici souvent range(...)), à chaque itération il met à
    jour une barre de progression affichée sur la même ligne
    (grâce à \r), yield l’élément courant, pour que la boucle
    appelante puisse l’utiliser."""
    lengh = len(lst)
    bar_lengh = 50  # longueur constante de la barre d'affichage
    for i, elem in enumerate(lst, 1):
        pourcentage = i / lengh
        lengh_remplissage = int(bar_lengh * pourcentage)

        bar = "=" * (lengh_remplissage - 1) + ">"
        bar += " " * (bar_lengh - lengh_remplissage)
        print(f"\r{int(pourcentage*100):3d}%|[{bar}]| {i}/{lengh}",
              end="", flush=True)
        yield elem


def main():
    return 0


if __name__ == "__main__":
    main()
