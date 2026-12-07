# Théorème de raccord entre la décomposition orthogonale 13+26 et la structure géométrique H₆

**Projet :** DODECA — géométrie métrique  
**Statut :** synthèse mathématique de résultats de calculs exacts antérieurs ; les scripts ne sont pas réexécutés dans cette rédaction.

## 1. Cadre

Soit \(E=\mathbb Q^{39}\), l'espace rationnel des coordonnées tensorielles du modèle. On considère deux sous-espaces \(E_{26}\) et \(E_{13}\), engendrés par les deux familles tensorielles étudiées dans la branche 13/26.

On considère également
\[
H_6=\ker D\cap\ker C\subset E,
\]
de dimension six, muni de la base rationnelle \((V_1,\ldots,V_6)\) et de la métrique exacte déjà étudiée dans le théorème de structure géométrique H6.

## 2. Décomposition de l'espace ambiant

Les calculs de rang rapportés pour les deux familles donnent
\[
\dim E_{26}=26,\qquad \dim E_{13}=13,
\qquad \dim(E_{26}+E_{13})=39.
\]
Comme \(\dim E=39\), il en résulte
\[
E=E_{26}\oplus E_{13}.
\]

Le calcul du Gram croisé a porté sur 338 produits croisés. Les 338 expressions ont été rapportées comme impaires en \(x\), et leurs intégrales exactes comme nulles. Sous réserve que ces expressions soient bien les produits scalaires définissant la métrique du modèle, cela établit
\[
E_{26}\perp E_{13}.
\]
On obtient alors la décomposition orthogonale
\[
\boxed{E=E_{26}\oplus^{\perp}E_{13}.}
\]

## 3. Position de H₆

Le calcul de position de la base de \(H_6\) dans les deux familles est rapporté comme donnant
\[
V_1,V_2,V_3,V_6\in E_{26},
\qquad
V_4,V_5\in E_{13}.
\]
Ces six vecteurs étant une base de \(H_6\), on obtient
\[
H_6=(H_6\cap E_{26})\oplus(H_6\cap E_{13}),
\]
avec
\[
\dim(H_6\cap E_{26})=4,
\qquad
\dim(H_6\cap E_{13})=2.
\]
Si l'orthogonalité de la décomposition ambiante est établie pour la même forme bilinéaire, cette somme est orthogonale :
\[
\boxed{
H_6=(H_6\cap E_{26})\oplus^{\perp}(H_6\cap E_{13}),
\qquad 6=4+2.
}
\]

## 4. Théorème de raccord

**Théorème.** — Dans l'espace rationnel \(E=\mathbb Q^{39}\), les familles tensorielles de dimensions 26 et 13 forment une décomposition directe. Lorsque les 338 annulations du Gram croisé sont prises relativement à la métrique du modèle, cette décomposition est orthogonale. La base calculée de \(H_6\) se répartit en quatre directions dans \(E_{26}\) et deux directions dans \(E_{13}\). Il en résulte la décomposition
\[
\boxed{
\begin{aligned}
E&=E_{26}\oplus^{\perp}E_{13},\\
\dim E_{26}&=26,\quad \dim E_{13}=13,\\
H_6&=(H_6\cap E_{26})\oplus^{\perp}(H_6\cap E_{13}),\\
\dim(H_6\cap E_{26})&=4,\quad
\dim(H_6\cap E_{13})=2.
\end{aligned}}
\]

**Démonstration.** La somme des dimensions 26 et 13 vaut 39. Le rang rapporté de la famille réunie vaut également 39 ; les deux sous-espaces sont donc en somme directe et engendrent \(E\). L'annulation exacte des 338 produits croisés établit leur orthogonalité pour la forme bilinéaire utilisée dans ce calcul. Enfin, la position rapportée de la base de \(H_6\) répartit ses six vecteurs en quatre et deux vecteurs indépendants dans les deux sous-espaces. Cette base étant complète, elle donne la décomposition annoncée de \(H_6\). \(\square\)

## 5. Relation avec le théorème H₆

Ce résultat complète le théorème de structure géométrique H6 :
- le théorème H6 décrit la métrique positive, les involutions commutantes et les secteurs orthogonaux \(2+3+1\) ;
- le présent raccord décrit la position de H6 dans la décomposition ambiante \(26+13\), avec une répartition \(4+2\).

Les deux décompositions ne doivent pas être confondues. La première est induite par les deux familles de tenseurs de l'espace ambiant ; la seconde est induite par les symétries internes de H6.

La représentation \(\mathbf 1\oplus\mathbf 2\) de \(S_3\) sur les tenseurs des intersections de H6 est un résultat complémentaire. Le présent théorème ne prétend pas établir, à lui seul, une action de \(S_3\) sur chacun des deux sous-espaces \(E_{26}\) et \(E_{13}\).

## 6. Statut et vérifications documentaires

Les nombres et résultats repris ici — rangs 13, 26 et 39, 338 annulations croisées, position \(4+2\) de la base H6 — proviennent de calculs antérieurs rapportés comme exacts. Cette rédaction n'est pas une nouvelle exécution indépendante de ces calculs.

Avant de considérer le document comme une certification autonome, il faut joindre ou référencer les sorties exactes et scripts qui établissent :
1. les rangs de chacune des deux familles et de leur réunion ;
2. l'identité de la forme bilinéaire utilisée dans les 338 produits croisés avec la métrique du modèle ;
3. les 338 intégrales nulles ;
4. les coordonnées exactes de \(V_1,\ldots,V_6\) dans les deux familles et les certificats d'appartenance correspondants.

Le nom des fichiers de calculs 13/26 doit être confirmé dans l'arborescence du dépôt avant de les citer comme références vérifiées.

## 7. Conclusion

Le raccord met en correspondance les dimensions
\[
39=26+13,\qquad 6=4+2.
\]
Il situe ainsi le sous-espace géométrique H6 à l'intérieur de la décomposition 13/26, sans confondre cette structure avec les décompositions internes de H6 ni avec l'action de \(S_3\).
