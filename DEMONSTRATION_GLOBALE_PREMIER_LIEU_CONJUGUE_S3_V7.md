Démonstration globale — Premier lieu conjugué dans (Gr_2(\mathbb R^4))

Version de consolidation 1 — 9 décembre 2026

> **Statut scientifique — Version de travail corrigée**
>
> Les identités et calculs présentés constituent la base de cette démonstration. La validation mathématique indépendante de l’ensemble de l’argument reste en attente, notamment la transversalité des deux branches au second pôle et la caractérisation globale du premier lieu conjugué.

1. Objet et conventions

On considère la grassmannienne réelle (Gr_2(\mathbb R^4)), munie de sa métrique canonique, avec la normalisation pour laquelle une géodésique associée à une matrice tangentielle de valeurs singulières (a,b) possède les deux angles géodésiques (at,bt).

On fixe un plan de référence (P_0) et son orthogonal (P_0^\perp).

L'objectif est de caractériser l'ensemble des premiers points conjugués obtenus en faisant varier toutes les géodésiques issues de (P_0).

2. Calcul de l'instant conjugué

Soit (A\in M_2(\mathbb R)) une représentation de la vitesse initiale. On note ses valeurs singulières :

\[

a\geq b\geq0.

\]

Le calcul de l'opérateur de Jacobi donne le spectre :

\[

\operatorname{Spec}(\mathcal J_A)=
{0,0,(a-b)^2,(a+b)^2}.

\]

Pour (a+b>0), la plus grande valeur propre est ((a+b)^2). La première annulation positive d'un champ de Jacobi non nul intervient donc à :

\[

\boxed{t_c=\frac{\pi}{a+b}}.

\]

À cet instant, les deux angles géodésiques sont :

\[

at_c=\frac{\pi a}{a+b},
\qquad
bt_c=\frac{\pi b}{a+b}.

\]

En ramenant les angles principaux dans ([0,\pi/2]), on obtient :

\[

\boxed{\alpha_1=\alpha_2=\alpha
=\frac{\pi b}{a+b}}.

\]

Tout premier point conjugué est donc isocline par rapport à (P_0).

Les cas limites seront traités séparément :

- (b=0) donne (\alpha=0) et le plan (P_0).
- (a=b>0) donne (\alpha=\pi/2) et le plan (P_0^\perp).

3. Représentation de toutes les orientations

Une décomposition en valeurs singulières s'écrit :

\[

A=U
\begin{pmatrix}a&0\\0&b\end{pmatrix}
V^T,
\qquad U,V\in O(2).

\]

Dans la décomposition orthogonale
(\mathbb R^4=P_0\oplus P_0^\perp), la géodésique correspondante est représentée, lorsque la carte graphique est définie, par :

\[

X(t)=U
\begin{pmatrix}
\tan(at)&0\\
0&\tan(bt)
\end{pmatrix}
V^T.

\]

Pour (0<b<a), à l'instant (t_c), posons :

\[

\alpha=\frac{\pi b}{a+b},
\qquad \rho=\tan\alpha.

\]

Alors :

\[

\tan(at_c)=\tan(\pi-\alpha)=-\rho,

\]

\[

\tan(bt_c)=\tan\alpha=\rho.

\]

Par conséquent :

\[

X(t_c)=
\rho U
\begin{pmatrix}-1&0\\0&1\end{pmatrix}
V^T.

\]

En faisant varier (U,V\in O(2)), le produit orthogonal
(U\operatorname{diag}(-1,1)V^T) parcourt tout (O(2)).

On obtient donc exactement :

\[

\boxed{X=\rho O,\qquad O\in O(2),\quad \rho>0.}

\]

Ce résultat établit la couverture de toutes les orientations, y compris les deux composantes de (O(2)).

4. Caractérisation matricielle isocline

La condition précédente équivaut à :

\[

\boxed{X^TX=\rho^2I_2.}

\]

Réciproquement, si (X^TX=\rho^2I_2) avec (\rho>0), alors (O=X/\rho) est orthogonale.

Les deux composantes de (O(2)) sont :

- les rotations, de déterminant positif ;
- les réflexions, de déterminant négatif.

Elles donnent les deux familles :

\[

X_+(u,v)=
\begin{pmatrix}u&-v\\v&u\end{pmatrix},

\]

\[

X_-(u,v)=
\begin{pmatrix}u&v\\v&-u\end{pmatrix}.

\]

Dans les deux cas :

\[

X_\pm^TX_\pm=(u^2+v^2)I_2.

\]

Le rayon est donc (\rho=\sqrt{u^2+v^2}).

Ces deux familles épuisent la totalité des solutions non nulles de l'équation isocline.

5. Exhaustivité du premier lieu conjugué

Pour tout angle :

\[

0<\alpha<\frac{\pi}{2},

\]

on peut choisir :

\[

\frac ba=\frac{\alpha}{\pi-\alpha}.

\]

Ce rapport appartient à ((0,1)). Il existe donc une vitesse initiale donnant exactement cet angle au premier instant conjugué.

Comme (\rho=\tan\alpha), tous les rayons strictement positifs sont atteints.

La décomposition en valeurs singulières et la variation des matrices (U,V) montrent que toutes les orientations orthogonales sont également atteintes.

Réciproquement, le calcul de Jacobi impose l'égalité des deux angles principaux à tout premier point conjugué intérieur. Dans la carte graphique, cette égalité équivaut à (X^TX=\rho^2I_2).

Ainsi, dans la carte graphique :

\[

\boxed{
\mathcal C_1(P_0)\setminus\{P_0,P_0^\perp\}
=
\{X_+(u,v):(u,v)\ne(0,0)\}
\cup
\{X_-(u,v):(u,v)\ne(0,0)\}.
}

\]

6. Compactification des deux branches

Chaque branche est paramétrée par :

\[

u=\rho\cos\varphi,\qquad
v=\rho\sin\varphi.

\]

Lorsque (\rho\to0), toutes les directions angulaires convergent vers (P_0).

Lorsque (\rho\to+\infty), toutes les directions angulaires convergent vers (P_0^\perp).

Chaque branche se complète donc en ajoutant deux pôles.

Topologiquement, chaque compactification est la suspension d'un cercle :

\[

\operatorname{Susp}(S^1)\simeq S^2.

\]

On obtient deux sphères topologiques (S^2_+) et (S^2_-).

7. Régularité différentielle aux deux pôles

7.1 Premier pôle

Dans la carte graphique de (P_0), les deux espaces tangents sont :

\[

V_+={X_+(u,v):u,v\in\mathbb R},

\]

\[

V_-={X_-(u,v):u,v\in\mathbb R}.

\]

Chacun est de dimension deux.

Leur intersection est réduite à zéro et leur somme est tout (M_2(\mathbb R)) :

\[

V_+\cap V_-={0},
\qquad
V_++V_-=M_2(\mathbb R).

\]

Les deux branches sont régulières et transverses en (P_0).

7.2 Second pôle

Dans la carte opposée, on utilise (Y=X^{-1}).

Pour (r^2=u^2+v^2), on obtient :

\[

X_+^{-1}=\frac1{r^2}
\begin{pmatrix}u&v\\-v&u\end{pmatrix},

\]

\[

X_-^{-1}=\frac1{r^2}
\begin{pmatrix}u&v\\v&-u\end{pmatrix}.

\]

Ces expressions conservent les deux types de branches.

En posant des coordonnées indépendantes (s,t) dans la carte opposée, les paramétrisations locales sont :

\[

Y_+(s,t)=
\begin{pmatrix}s&t\\-t&s\end{pmatrix},

\]

\[

Y_-(s,t)=
\begin{pmatrix}s&t\\t&-s\end{pmatrix}.

\]

Leurs applications différentielles ont chacune le rang deux. La réunion des deux bases tangentes a le rang quatre.

Les deux branches sont donc régulières et transverses en (P_0^\perp).

8. Absence d'intersection hors des deux pôles

Les déterminants des deux familles sont :

\[

\det X_+(u,v)=u^2+v^2,

\]

\[

\det X_-(u,v)=-(u^2+v^2).

\]

Pour ((u,v)\ne(0,0)), ils sont de signes opposés.

Une matrice non nulle de la première famille ne peut donc appartenir à la seconde.

Le même raisonnement vaut dans la carte opposée.

Ainsi :

\[

\boxed{S^2_+\cap S^2_-={P_0,P_0^\perp}.}

\]

Les deux intersections sont transverses.

9. Théorème consolidé

Sous la normalisation métrique précisée à la section 1, le premier lieu conjugué de (P_0) dans (Gr_2(\mathbb R^4)), considéré comme l'ensemble des premiers points conjugués sur toutes les géodésiques issues de (P_0), est la réunion de deux sphères lisses :

\[

\boxed{\mathcal C_1(P_0)=S^2_+\cup S^2_-.}

\]

Elles vérifient :

\[

\boxed{S^2_+\cap S^2_-={P_0,P_0^\perp}.}

\]

Les deux intersections sont transverses.

La preuve repose sur quatre éléments :

1. le spectre de l'opérateur de Jacobi ;
2. la formule du premier instant conjugué ;
3. la caractérisation isocline (X^TX=\rho^2I_2) et la couverture de (O(2)) ;
4. les deux cartes graphiques, qui établissent la compactification, la régularité et la transversalité.

---

10. Registre des preuves et des audits

A. Résultats mathématiques établis par les arguments ci-dessus

- Réduction du premier point conjugué à des plans isoclines.
- Caractérisation matricielle (X^TX=\rho^2I_2).
- Décomposition en deux composantes correspondant à (O(2)).
- Couverture de tous les rayons et de toutes les orientations.
- Compactification de chaque branche en une sphère.
- Description de l'intersection des deux branches et de leur transversalité.

B. Contrôles exacts rapportés comme exécutés dans Termux

Les sorties fournies dans le dossier indiquent :

- Vérification de (X_\pm^TX_\pm=\rho^2I_2).
- Vérification des formules d'inversion.
- Jacobien de la branche (+) : (1/(u^2+v^2)^2).
- Jacobien de la branche (-) : (-1/(u^2+v^2)^2).
- Rang deux pour chaque branche au premier pôle.
- Rang quatre pour la réunion au premier pôle.
- Rang deux pour chaque branche au second pôle.
- Rang quatre pour la réunion au second pôle.
- Déterminants de signes opposés hors des pôles.

Le nouvel audit "AUDIT_REGULARITE_INTERSECTION_DEUX_POLES_S3.py" a affiché :

"AUDIT DIFFERENTIEL : TOUS CONTROLES PASSENT"

Le manifeste local "MANIFEST_SHA256_JACOBI_O2_S3_V2.txt" contient neuf entrées, et les neuf contrôles "sha256sum -c" ont affiché "OK".

C. Réserves et vérifications indépendantes à conserver

- Les calculs de Jacobi et la formule géodésique doivent être conservés avec leur convention de métrique explicite.
- La correspondance entre la décomposition en valeurs singulières et la carte graphique doit rester visible dans toute version publiée.
- Les audits vérifient des identités et des propriétés locales ; ils ne remplacent pas la démonstration globale.
- La présence des fichiers sur GitHub est rapportée par l'utilisateur ; elle n'est pas certifiée par le présent document.

Statut de cette consolidation : démonstration rédigée à partir des résultats et calculs consignés dans le dossier ; elle doit encore faire l'objet d'une relecture mathématique indépendante avant toute publication comme théorème définitif.
