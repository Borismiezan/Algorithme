# Algorithme Analyse phrase

## Description
Cet algorithme lit une phrase caractère par caractère jusqu'au point final et calcule sa longueur, le nombre de mots et le nombre de voyelles.

## Variables
- `longueur` : Entier (Initialisé à 0)
- `nombre_mots` : Entier (Initialisé à 1, car une phrase contient au moins un mot si elle n'est pas vide)
- `nombre_voyelles` : Entier (Initialisé à 0)
- `caractere_courant` : Caractère

## Pseudocode
```text
DEBUT
    Initialiser longueur <- 0
    Initialiser nombre_mots <- 1
    Initialiser nombre_voyelles <- 0
    
    LIRE caractere_courant
    
    TANT_QUE (caractere_courant != '.') FAIRE
        // 1. Incrémenter la longueur pour chaque caractère lu
        longueur <- longueur + 1
        
        // 2. Vérifier si c'est une voyelle
        SI (caractere_courant est dans ['a', 'e', 'i', 'o', 'u', 'y', 'A', 'E', 'I', 'O', 'U', 'Y']) ALORS
            nombre_voyelles <- nombre_voyelles + 1
        FIN_SI
        
        // 3. Vérifier si c'est un espace (indique un nouveau mot)
        SI (caractere_courant == ' ') ALORS
            nombre_mots <- nombre_mots + 1
        FIN_SI
        
        // Lire le caractère suivant
        LIRE caractere_courant
    FIN_TANT_QUE
    
    // Ajouter le point final à la longueur (car la boucle s'arrête AVANT de compter le point dans certains modèles, 
    // ou si on lit APRES le traitement. Ici on suppose qu'on traite jusqu'au point).
    // Si la boucle s'arrête quand on VOIT le point, le point n'est pas compté dans la boucle ci-dessus.
    // On ajoute 1 pour le point.
    longueur <- longueur + 1

    AFFICHER "Longueur de la phrase : ", longueur
    AFFICHER "Nombre de mots : ", nombre_mots
    AFFICHER "Nombre de voyelles : ", nombre_voyelles
FIN
```

*Note : On suppose que la phrase est bien formée et ne commence ni ne finit par un espace.*
