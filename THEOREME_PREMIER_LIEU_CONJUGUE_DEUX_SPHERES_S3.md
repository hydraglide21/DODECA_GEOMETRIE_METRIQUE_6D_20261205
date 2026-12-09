# Premier lieu conjugué de P0 dans Gr_2(R^4)
## Décomposition en deux sphères se coupant transversalement

### 1. Cadre et convention

On travaille dans la grassmannienne réelle Gr_2(R^4), munie de sa métrique canonique.
On fixe un plan P0 et son orthogonal P0_perp.

Les calculs de courbure utilisent la convention
R(B,X,Z) = B X^T Z - X B^T Z + Z X^T B - Z B^T X.

Pour une vitesse tangentielle dont les valeurs singulières sont a >= b >= 0,
le spectre de l'opérateur de Jacobi est :
{0, 0, (a-b)^2, (a+b)^2}.

Lorsque a+b > 0, le premier temps conjugué positif est
t_conj = pi/(a+b).

### 2. Caractérisation du premier lieu conjugué

À ce premier temps, les deux angles principaux du plan atteint, mesurés
dans [0, pi/2], sont égaux à :

theta = pi*b/(a+b).

Quand a et b parcourent a >= b >= 0, avec a+b > 0,
theta parcourt [0, pi/2].

Le premier lieu conjugué est donc le lieu des plans isoclines à P0 :
les deux angles principaux avec P0 sont égaux.

Cette caractérisation inclut les deux cas limites :
- theta = 0 : le plan P0 ;
- theta = pi/2 : le plan P0_perp.

### 3. Carte de graphe au voisinage de P0

Tout plan transverse à P0_perp est le graphe d'une application
X : P0 -> P0_perp, représentée par une matrice réelle 2 x 2.

Ses deux angles principaux sont égaux si et seulement si
X^T X = rho^2 I, pour un rho >= 0.

Pour rho > 0, cela équivaut à X = rho O avec O dans O(2).

Le groupe O(2) possède deux composantes, distinguées par le signe
du déterminant. Elles donnent les deux familles :

X_+(u,v) = [[u,-v],[v,u]]
X_-(u,v) = [[u,v],[v,-u]]

Dans les deux cas :
X_+^T X_+ = (u^2+v^2) I
X_-^T X_- = (u^2+v^2) I.

Les deux familles ne se rencontrent dans cette carte qu'en u=v=0,
qui représente P0.

### 4. Compactification de chaque branche

Pour chaque signe, les paramètres (u,v) décrivent un plan réel.
En coordonnées polaires, ce plan est décrit par un rayon rho >= 0
et un angle phi dans le cercle S^1.

À rho=0, tous les angles phi représentent le même plan P0.

Quand rho tend vers l'infini, les graphes tendent vers P0_perp.
La carte opposée est donnée par Y=X^{-1}. Les inverses calculés sont :

X_+^{-1} = 1/(u^2+v^2) [[u,v],[-v,u]]
X_-^{-1} = 1/(u^2+v^2) [[u,v],[v,-u]]

Ils appartiennent respectivement aux mêmes types + et -.

Ainsi, pour chaque branche, le cercle des angles se contracte en un
point à chaque extrémité rho=0 et rho=infty. La compactification
est homéomorphe à la suspension de S^1, donc à S^2.

Chaque branche fermée est donc une sphère S^2.

### 5. Transversalité aux deux pôles

À P0, les espaces tangents aux deux branches sont les deux plans
linéaires de M_2(R) :

Branche + : span{ [[1,0],[0,1]], [[0,-1],[1,0]] }

Branche - : span{ [[1,0],[0,-1]], [[0,1],[1,0]] }

Leurs quatre matrices de base sont linéairement indépendantes.
Le rang combiné vaut 4 : les deux plans tangents sont complémentaires.

À P0_perp, la carte Y=X^{-1} donne les mêmes types de matrices,
à un facteur scalaire non nul près. Les espaces tangents y sont
donc également complémentaires.

Les deux sphères se coupent transversalement aux deux pôles
P0 et P0_perp, et ne se rencontrent nulle part ailleurs.

### 6. Conclusion

Sous la caractérisation du premier lieu conjugué établie à la section 2,
sa structure globale est :

Conj_1(P0) = S^2_+ union S^2_-

Les deux sphères se coupent exactement en P0 et P0_perp,
et leur intersection est transverse en chacun de ces deux points.

Il s'agit du premier lieu conjugué, et non de l'ensemble de tous
les points conjugués à tous les temps.

### 7. État des vérifications numériques et symboliques exactes

Les contrôles exécutés dans Termux et rapportés dans la conversation
ont donné :

- X_+^T X_+ = rho^2 I : vrai ;
- X_-^T X_- = rho^2 I : vrai ;
- rang de la base tangentielle combinée : 4 ;
- transversalité en P0 : vraie ;
- X_+^{-1} conserve le type + : vrai ;
- X_-^{-1} conserve le type - : vrai ;
- statut du script AUDIT_INTERSECTION_LOCALE_LIEU_CONJUGUE.py :
  TOUS LES CONTROLES PASSENT.

Ces contrôles vérifient les identités matricielles et la structure locale
aux deux pôles. La caractérisation du premier lieu conjugué et sa
compactification reposent en outre sur les arguments géométriques
des sections 2 à 5.

Ce document ne prétend pas constituer une certification indépendante
des scripts ni une vérification automatique de chaque étape théorique.
