## 2026-12-17 – Session 1
pyproject.toml : Fiche d'identité du projet. pip install -e ".[dev]" permet d'installer le projet en mode lien.
Chaque modification du code est prise en compte sans rien réinstaller.

On utilise pytest.approx pour comparer deux flottants, en précisant une tolérance.

Hors du périmètre : perturbations, GUI, optimisation des performances. On vise une V1 solide et validée.

## 2026-12-19 – Session 2
- Ce que j'ai fait :    la fonction two_body_derivative et ses 4 tests, tous verts.
- Ce que j'ai appris :  un état orbital, c'est 6 nombres (position et vitesse), et sa dérivée, c'est (vitesse, accélération) ;
                        assert_allclose ne renvoie rien, donc pas de assert devant ;
                        un test doit comparer à une valeur calculée autrement, sinon il ne prouve rien ;
                        le modèle ne contient que la gravité, d'où une accélération non nulle même pour un objet « immobile ».
- Ce qui m'a bloqué :   comment tester « pointe vers le centre » (produit vectoriel et produit scalaire), et le piège du
                        assert None.
- Prochaine étape :     coder rk4_step et le tester sur y' = −y (issue RK4).

## 2026-12-20 – Session 3
Dans RK4, il y a atol et rtol : atol est la tolérance absolue, rtol la tolérance relative :
écart <= atol + rtol * abs(valeur attendue)