# Théorème de structure géométrique de l'espace H6

## Décomposition métrique, intersections rationnelles et représentation de S3

**Date :** 7 décembre 2026  
**Statut :** rédaction de synthèse des résultats exacts déjà obtenus.  
**Projet :** DODECA — géométrie métrique de H6.

## Résumé

On considère un espace de coordonnées tensorielles rationnelles de dimension 39, soumis à deux familles de contraintes linéaires exactes. Leur intersection définit un espace rationnel H6 de dimension six. La métrique induite sur H6 est définie positive. Deux involutions commutantes préservent cet espace et conduisent à une décomposition orthogonale de dimensions 2, 3 et 1.

L'action des permutations des trois variables spatiales conduit à trois espaces géométriques de dimension six. Les calculs associés identifient des intersections deux à deux de dimension un et une intersection triple nulle. Les tenseurs associés aux trois intersections engendrent un espace de dimension trois portant la représentation de permutation de S3, décomposable en la somme de la représentation triviale et de la représentation standard.

Les coefficients, bases et identités considérés sont rationnels.

---

## I. Construction de l'espace H6

Soit
\[
E=\mathbb Q^{39}.
\]
Soient D et C les matrices rationnelles représentant les deux familles de contraintes du modèle. On définit
\[
H_6=\ker D\cap\ker C.
\]

Les calculs exacts donnent
\[
\operatorname{rang}(D)=22,\qquad \dim\ker D=17.
\]
Si N est une matrice dont les colonnes forment une base de \(\ker D\), les calculs donnent
\[
\operatorname{rang}(CN)=11.
\]
Le théorème du rang entraîne
\[
\boxed{\dim_{\mathbb Q}H_6=17-11=6.}
\]

Une base rationnelle exacte est
\[
\mathcal B=(V_1,V_2,V_3,V_4,V_5,V_6).
\]

**Proposition 1.** L'espace H6 défini par les contraintes est de dimension exactement six et possède une base rationnelle exacte.

## II. Structure métrique

Soit G la matrice de la forme bilinéaire symétrique sur E, et B la matrice dont les colonnes sont les six vecteurs de la base précédente. La matrice de la forme bilinéaire restreinte à H6 est
\[
G_6=B^TGB.
\]

Le déterminant exact calculé est
\[
\det(G_6)=
\frac{22214730649008011437594122906884368241699}
{2781212175425139473273314553099203725626572800000000}>0.
\]

La décomposition en blocs orthogonaux fournit des mineurs principaux strictement positifs. Pour le bloc de dimension deux, le déterminant vaut
\[
\frac{8}{99225}>0.
\]
Pour le bloc de dimension trois, les trois mineurs principaux successifs sont strictement positifs. Par le critère de Sylvester appliqué aux blocs, la forme induite est définie positive.

**Proposition 2.** La métrique induite sur H6 est définie positive. Ainsi, H6 muni de cette métrique est un espace euclidien rationnel de dimension six.

## III. Action des involutions

Dans la base B, on considère
\[
R_6=\operatorname{diag}(-1,-1,-1,1,1,-1)
\]
et
\[
P_6=
\begin{pmatrix}
0&0&1&0&0&0\\
0&1&0&0&0&0\\
1&0&0&0&0&0\\
0&0&0&1&0&0\\
0&0&0&0&1&0\\
0&0&0&0&0&1
\end{pmatrix}.
\]

Les identités exactes sont
\[
R_6^2=P_6^2=I_6,\qquad R_6P_6=P_6R_6.
\]
Les calculs d'invariance établissent que ces deux transformations préservent H6. Elles engendrent donc un groupe isomorphe à \(C_2\times C_2\).

Les espaces propres simultanés donnent
\[
H_6=H_{++}\oplus H_{-+}\oplus H_{--},
\]
avec
\[
H_{++}=\operatorname{Vect}(V_4,V_5),
\]
\[
H_{-+}=\operatorname{Vect}(V_1+V_3,V_2,V_6),
\]
et
\[
H_{--}=\operatorname{Vect}(V_1-V_3).
\]
Le secteur \(H_{+-}\) est nul. Les dimensions sont respectivement 2, 3 et 1. Les trois secteurs sont mutuellement orthogonaux pour la métrique induite.

**Proposition 3.** La décomposition précédente est une décomposition orthogonale complète de H6.

Pour la seule involution R6,
\[
H_6=H_6^-\oplus H_6^+,
\]
où
\[
H_6^-=H_{-+}\oplus H_{--},\qquad H_6^+=H_{++},
\]
et donc \(\dim H_6^-=4\), \(\dim H_6^+=2\).

## IV. Les trois espaces permutés

On considère l'action du groupe symétrique S3 sur les trois variables spatiales x, y et z. L'orbite de H6 comprend trois espaces distincts H1, H2 et H3, chacun de dimension six.

Les calculs d'intersection donnent
\[
\dim(H_1\cap H_2)=
\dim(H_1\cap H_3)=
\dim(H_2\cap H_3)=1.
\]
Les trois droites d'intersection sont distinctes. En conséquence,
\[
\boxed{H_1\cap H_2\cap H_3=\{0\}.}
\]

**Proposition 4.** Les trois espaces permutés ont des intersections deux à deux de dimension un et une intersection triple nulle.

## V. Tenseurs des intersections

On définit le polynôme rationnel
\[
F(a,b)=
\frac52(a^4+b^4)
-\frac{65}{72}(a^2+b^2)
+\frac{2285}{15552}.
\]
Il vérifie \(F(a,b)=F(b,a)\).

Les trois tenseurs associés aux intersections sont
\[
M_{12}=
\begin{pmatrix}
0&F(x,y)&0\\
F(x,y)&0&0\\
0&0&0
\end{pmatrix},
\quad
M_{13}=
\begin{pmatrix}
0&0&F(x,z)\\
0&0&0\\
F(x,z)&0&0
\end{pmatrix},
\]
et
\[
M_{23}=
\begin{pmatrix}
0&0&0\\
0&0&F(y,z)\\
0&F(y,z)&0
\end{pmatrix}.
\]

Les calculs rationnels exacts établissent que ces trois matrices sont non nulles et linéairement indépendantes. Ainsi,
\[
W=\operatorname{Vect}_{\mathbb Q}(M_{12},M_{13},M_{23}),
\qquad \boxed{\dim W=3.}
\]

**Proposition 5.** Les trois tenseurs d'intersection sont indépendants et sont construits à partir d'un même polynôme rationnel F.

## VI. Représentation de S3

Les permutations agissent sur les tenseurs par
\[
\sigma(M_{ij})=M_{\sigma(i)\sigma(j)}.
\]
L'espace W est donc stable sous S3.

Posons
\[
S=M_{12}+M_{13}+M_{23},
\]
\[
U=M_{12}-M_{13},
\qquad
V=M_{12}+M_{13}-2M_{23}.
\]

Les trois vecteurs S, U et V sont indépendants. Le vecteur S est invariant sous toute permutation. Le plan
\[
E_2=\operatorname{Vect}_{\mathbb Q}(U,V)
\]
est stable sous S3 et porte la représentation standard de dimension deux.

On obtient donc
\[
W=\mathbb QS\oplus E_2,
\qquad
\boxed{W\simeq\mathbf 1\oplus\mathbf 2.}
\]

**Proposition 6.** La représentation de permutation de S3 sur l'espace des trois tenseurs d'intersection se décompose en une représentation triviale de dimension un et une représentation standard de dimension deux.

## VII. Théorème principal

**Théorème — Structure géométrique rationnelle de H6.**

Soit \(E=\mathbb Q^{39}\) l'espace des coordonnées tensorielles, et soit
\[
H_6=\ker D\cap\ker C
\]
l'espace défini par les contraintes rationnelles du modèle.

Les calculs exacts établissent les propriétés suivantes :

1. H6 est de dimension six et possède une base rationnelle exacte.
2. La métrique induite sur H6 est définie positive.
3. Deux involutions commutantes préservent H6 et donnent une décomposition orthogonale de dimensions 2, 3 et 1.
4. L'action des permutations spatiales fournit trois espaces distincts H1, H2 et H3, chacun de dimension six, tels que les intersections deux à deux sont de dimension un et l'intersection triple est nulle.
5. Les trois intersections sont représentées par des tenseurs polynomiaux indépendants construits à partir du polynôme F.
6. Leur espace engendré W, de dimension trois, est stable sous S3 et réalise la représentation \(W\simeq\mathbf 1\oplus\mathbf 2\).

Ces propriétés établissent une structure géométrique rationnelle de dimension six, munie d'une métrique définie positive, dotée de symétries internes et reliée à une représentation naturelle du groupe S3.

## VIII. Portée et limites

Les conclusions sont des propriétés algébriques et géométriques du système défini par les contraintes et les tenseurs considérés.

Il convient de distinguer :
- **Résultats exacts :** rangs, dimensions, vecteurs rationnels, identités matricielles, déterminants, mineurs, intersections et indépendance linéaire.
- **Conséquences démontrées :** positivité de la métrique, décompositions en secteurs, stabilité sous les actions considérées et décomposition de la représentation de S3.
- **Interprétations à développer :** signification mécanique des secteurs, généralisation à d'autres familles de tenseurs et relation éventuelle avec les constructions de dimensions 13 et 26.

Aucune généralisation au-delà des hypothèses du modèle n'est affirmée ici.

## IX. Fichiers de référence

Les fichiers présents dans le dépôt et associés aux parties métrique et involutive comprennent notamment :

- `BASE_INTERSECTION_6_20261205_100444.txt` — base rationnelle de H6.
- `TENSEURS_39_V1.json` — tenseurs de l'espace ambiant.
- `METRIQUE_H6_001.txt` — calculs de métrique.
- `GRAM_RESTREINT_H6_001.txt` — matrice de Gram restreinte.
- `BLOCS_GRAM_H6_001.txt` — blocs de Gram.
- `GRAM_SECTEURS_H6_001.txt` — décomposition en secteurs.
- `INVARIANCE_H6_REFLEXION_ECHANGE_003.txt` — invariance sous les involutions.
- `SPECTRE_BLOC_H_MOINS_PLUS_001.txt` — spectre du bloc de dimension trois.
- `RELATION_POLYNOMIALE_E6_001.txt` — relation polynomiale complémentaire.

Les résultats relatifs aux intersections et à l'action de S3 sont repris des calculs dédiés de la branche géométrique. Les références précises des fichiers correspondants seront ajoutées au manifeste documentaire après leur repérage dans l'arborescence du dépôt.

---

**Conclusion.** H6 n'est pas seulement une intersection de noyaux de dimension six : il possède une géométrie métrique positive, une structure de symétrie interne et une organisation de ses intersections qui porte naturellement la représentation \(1+2\) du groupe S3.
