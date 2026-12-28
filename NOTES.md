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

## 2026-12-22 – Session 4
Prochaine étape : Etude de convergence: scripts/convergence_rk.py, test_rk4_convergence_order (closes #2)

## 2026-12-24 – Session 5
propagate renvoie n_steps + 1 états car il y a l'état initial + n_steps étapes.
La pente en log-log renvoie l'ordre de la méthode. On trouve 4.05 (légèrement supérieur à 4) parce qu'il y a un résidu d'erreur  plus conséquent quand h augmente.
Le poids cassé montre que l'on peut converger, mais vers la mauvaise valeur.
Prochaine étape : une orbite circulaire à 400 km avec RK4.

## 2026-12-27 – Session 6
- Ce que j'ai fait :    test_circular_orbit_radius_constant : orbite circulaire à 400 km,
                        10 tours, pas de 10 s (5554 pas).
- Ce que j'ai appris :  le rayon ne varie que de 5,6 mm, alors que j'avais prédit un écart
                        de l'ordre du kilomètre. À chaque pas, le satellite n'avance que de
                        0,65° (0,011 rad) : sa trajectoire change très peu pendant un pas,
                        donc RK4 l'approche très bien. Un pas se juge par rapport à la
                        durée du phénomène.
- Prochaine étape :     test_circular_orbit_period, puis refaire le calcul avec h = 100 s.

## 2026-12-28 – Session 7
- Ce que j'ai fait :    test_circular_orbit_period : après une période, le satellite
                        revient à 1,7 cm de son point de départ (555 pas).
                        Sur 10 tours : 26 cm (j'avais prédit plus de 17 cm).
- Ce que j'ai appris :  h = T / n_steps permet de s'arrêter exactement à T. Avec 555 pas
                        de 10 s, il manquerait 3,6 s, soit environ 28 km.
                        Pour vérifier le retour, il faut la distance entre les deux
                        points : le rayon est le même partout sur un cercle.
                        L'orbite perd un peu d'énergie, donc sa taille diminue, donc la
                        durée d'un tour diminue, donc le satellite arrive plus tôt.
                        L'écart grandit plus vite que le nombre de tours.
- Prochaine étape :     énergie et moment cinétique sur 100 tours.